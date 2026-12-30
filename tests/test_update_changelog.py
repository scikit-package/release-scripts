from pathlib import Path

import pytest

changelog = """\
=============
Release notes
=============

.. current developments

0.1.0
=====

**Added:**

* Add the first feature.
"""

template = """\
**Added:**

* <news item>

**Fixed:**

* <news item>
"""


@pytest.mark.parametrize(
    "news, expected_news_items",
    [
        # Read the news items of one news file.
        # C1: one item under one heading and the placeholder of the
        #   template under another, expect the item under its category.
        pytest.param(
            "**Added:**\n\n* Add a feature.\n\n"
            "**Fixed:**\n\n* <news item>\n",
            {"Added": ["* Add a feature."]},
            id="one-item",
        ),
        # C2: an item with a wrapped line that is not indented, expect
        #   the wrapped line to be indented, so that it stays part of the
        #   item.
        pytest.param(
            "**Fixed:**\n\n* Fix a problem that needs\nmore than one line.\n",
            {"Fixed": ["* Fix a problem that needs", "  more than one line."]},
            id="wrapped-line-not-indented",
        ),
        # C3: an item with a wrapped line that is indented, expect the
        #   same lines.
        pytest.param(
            "**Fixed:**\n\n* Fix a problem that needs\n"
            "  more than one line.\n",
            {"Fixed": ["* Fix a problem that needs", "  more than one line."]},
            id="wrapped-line-indented",
        ),
        # C4: an item inside another item, expect it to keep its
        #   indentation.
        pytest.param(
            "**Changed:**\n\n* Update two actions:\n\n"
            "  * The first action.\n  * The second action.\n",
            {
                "Changed": [
                    "* Update two actions:",
                    "  * The first action.",
                    "  * The second action.",
                ]
            },
            id="item-inside-item",
        ),
        # C5: an item that says there is no news, with a wrapped line,
        #   expect no news items.
        pytest.param(
            "**Added:**\n\n* No news added: fix a typo\nin a comment.\n",
            {},
            id="no-news",
        ),
        # C6: a file with headings and placeholders only, expect no news
        #   items.
        pytest.param(template, {}, id="placeholders-only"),
    ],
)
def test_extract_news_items(
    news, expected_news_items, tmp_path, update_changelog
):
    news_file = tmp_path / "my-news.rst"
    news_file.write_text(news, encoding="utf-8")
    actual_news_items = update_changelog.extract_news_items(news_file)
    assert actual_news_items == expected_news_items


@pytest.mark.parametrize(
    "news, expected_error",
    [
        # Read a news file that does not follow news/TEMPLATE.rst.
        # C1: text before the first heading, here a first heading with a
        #   typo, expect an error that gives the file, the line and the
        #   text.
        pytest.param(
            "ci**Added:**\n\n* Add a feature.\n",
            "my-news.rst, line 1: 'ci**Added:**' comes before the first "
            "heading of the news file.",
            id="text-before-first-heading",
        ),
        # C2: a heading that is not one of the categories, expect an
        #   error that gives the file, the line and the heading.
        pytest.param(
            "**Added:**\n\n* Add a feature.\n\n"
            "**Fixes:**\n\n* Fix a problem.\n",
            "my-news.rst, line 5: '**Fixes:**' is not a heading of a news "
            "file.",
            id="unknown-heading",
        ),
    ],
)
def test_extract_news_items_bad(
    news, expected_error, tmp_path, update_changelog
):
    news_file = tmp_path / "my-news.rst"
    news_file.write_text(news, encoding="utf-8")
    with pytest.raises(ValueError) as excinfo:
        update_changelog.extract_news_items(news_file)
    actual_error = str(excinfo.value)
    # The error says what is wrong, then what to do.
    assert expected_error in actual_error
    assert "Please copy the headings from news/TEMPLATE.rst" in actual_error


@pytest.fixture
def repository(tmp_path, monkeypatch):
    """Make a repository with a changelog and two news files, and move
    into it."""
    (tmp_path / "CHANGELOG.rst").write_text(changelog, encoding="utf-8")
    news_dir = tmp_path / "news"
    news_dir.mkdir()
    (news_dir / "TEMPLATE.rst").write_text(template, encoding="utf-8")
    (news_dir / "b-fix.rst").write_text(
        "**Fixed:**\n\n* Fix a problem that needs\nmore than one line.\n",
        encoding="utf-8",
    )
    (news_dir / "a-feature.rst").write_text(
        "**Added:**\n\n* Add a second feature.\n", encoding="utf-8"
    )
    monkeypatch.chdir(tmp_path)
    return tmp_path


expected_section = """\

0.2.0
=====

**Added:**

* Add a second feature.

**Fixed:**

* Fix a problem that needs
  more than one line.

"""


@pytest.mark.parametrize(
    "arguments, expected_changelog, expected_news_files",
    [
        # Run update-changelog.py in a repository with two news files.
        # C1: a tag, expect the news items in a section for the tag
        #   above the earlier release, and only the template left in the
        #   news directory.
        pytest.param(
            ["0.2.0"],
            changelog.replace(
                ".. current developments\n",
                ".. current developments\n" + expected_section,
            ),
            ["TEMPLATE.rst"],
            id="tag",
        ),
        # C2: a tag and --check, expect no change to the changelog or the
        #   news directory.
        pytest.param(
            ["0.2.0", "--check"],
            changelog,
            ["TEMPLATE.rst", "a-feature.rst", "b-fix.rst"],
            id="tag-and-check",
        ),
        # C3: --check without a tag, expect no change to the changelog or
        #   the news directory.
        pytest.param(
            ["--check"],
            changelog,
            ["TEMPLATE.rst", "a-feature.rst", "b-fix.rst"],
            id="check-without-tag",
        ),
    ],
)
def test_main(
    arguments,
    expected_changelog,
    expected_news_files,
    repository,
    update_changelog,
):
    update_changelog.main(arguments)
    actual_changelog = (repository / "CHANGELOG.rst").read_text(
        encoding="utf-8"
    )
    assert actual_changelog == expected_changelog
    actual_news_files = sorted(
        path.name for path in (repository / "news").iterdir()
    )
    assert actual_news_files == expected_news_files


@pytest.mark.parametrize(
    "arguments, expected_error",
    [
        # Run update-changelog.py in a way that cannot work.
        # C1: no tag and no --check, expect a message that says how to
        #   run the script.
        pytest.param(
            [],
            "No tag was given. Please run "
            "'python update-changelog.py <tag>', or "
            "'python update-changelog.py --check' to only read the news "
            "files.",
            id="no-tag",
        ),
    ],
)
def test_main_bad(arguments, expected_error, repository, update_changelog):
    with pytest.raises(SystemExit) as excinfo:
        update_changelog.main(arguments)
    actual_error = str(excinfo.value)
    assert actual_error == expected_error


def test_main_bad_news_file(repository, update_changelog):
    # C1: a news file with a typo in its first heading, expect a message
    #   that names the file, and no change to the changelog or the news
    #   directory.
    (repository / "news" / "c-typo.rst").write_text(
        "ci**Added:**\n\n* Add a feature.\n", encoding="utf-8"
    )
    with pytest.raises(SystemExit) as excinfo:
        update_changelog.main(["0.2.0"])
    actual_error = str(excinfo.value)
    expected_error = (
        f"The news files could not be read. {Path('news') / 'c-typo.rst'}, "
        "line 1:"
    )
    assert actual_error.startswith(expected_error)
    actual_changelog = (repository / "CHANGELOG.rst").read_text(
        encoding="utf-8"
    )
    assert actual_changelog == changelog
    actual_news_files = sorted(
        path.name for path in (repository / "news").iterdir()
    )
    expected_news_files = [
        "TEMPLATE.rst",
        "a-feature.rst",
        "b-fix.rst",
        "c-typo.rst",
    ]
    assert actual_news_files == expected_news_files
