"""Move the news items in the news directory into CHANGELOG.rst.

Run ``python update-changelog.py <tag>`` in the top folder of a
repository to add the news items under a heading for ``<tag>`` in
CHANGELOG.rst and to remove the news files.

Run ``python update-changelog.py <tag> --check`` to read the news files
and print the section that would be added, without changing any file.
The tag can be left out with ``--check``.
"""

import sys
from pathlib import Path

NEWS_DIR_PATH = Path("news")
CHANGELOG_PATH = Path("CHANGELOG.rst")
CHANGELOG_HEADER = ".. current developments"
TEMPLATE_NAME = "TEMPLATE.rst"
CATEGORIES = (
    "Added",
    "Changed",
    "Deprecated",
    "Removed",
    "Fixed",
    "Security",
)
HOW_TO_FIX = (
    "Please copy the headings from news/TEMPLATE.rst, which are "
    + ", ".join(f"**{category}:**" for category in CATEGORIES)
    + ", and write each news item below one of them as '* <news item>'."
)


def _is_heading(line):
    return line.startswith("**") and line.endswith(":**")


def extract_news_items(file_path):
    """Return the news items in a news file.

    Parameters
    ----------
    file_path : Path
        The path to the news file.

    Returns
    -------
    dict
        The lines of the news items for each category that has any, in
        the order of the file.

    Raises
    ------
    ValueError
        If the file has text before the first heading, or a heading
        that is not one of the categories.
    """
    news_items = {}
    current_category = None
    skip_item = False
    text = Path(file_path).read_text(encoding="utf-8")
    for number, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue
        if _is_heading(line):
            current_category = line.strip("*:").strip()
            skip_item = False
            if current_category not in CATEGORIES:
                raise ValueError(
                    f"{file_path}, line {number}: '{line}' is not a "
                    f"heading of a news file. {HOW_TO_FIX}"
                )
            continue
        if current_category is None:
            raise ValueError(
                f"{file_path}, line {number}: '{line}' comes before the "
                f"first heading of the news file. {HOW_TO_FIX}"
            )
        if line.startswith("* "):
            # An item that says there is no news, or that was left as it
            # is in the template, is not news.
            skip_item = line.lower().startswith("* no news") or (
                line.startswith("* <news item>")
            )
            if not skip_item:
                # Keep the indentation of an item inside another item.
                news_items.setdefault(current_category, []).append(
                    raw_line.rstrip()
                )
        elif not skip_item:
            # A wrapped line of an item. Indent it so that it stays part
            # of the item in CHANGELOG.rst.
            indented = raw_line.rstrip()
            if not raw_line.startswith("  "):
                indented = "  " + line
            news_items.setdefault(current_category, []).append(indented)
    return news_items


def collect_news_items(news_dir_path):
    """Return the news items of all news files for each category.

    Parameters
    ----------
    news_dir_path : Path
        The path to the directory with the news files.

    Returns
    -------
    dict
        The lines of the news items for each category.

    Raises
    ------
    ValueError
        If one of the news files cannot be read as a news file.
    """
    news_items = {category: [] for category in CATEGORIES}
    for file_path in sorted(Path(news_dir_path).glob("*.rst")):
        if file_path.name == TEMPLATE_NAME:
            continue
        for category, items in extract_news_items(file_path).items():
            news_items[category].extend(items)
    return news_items


def format_news(tag, news_items):
    """Return the section of CHANGELOG.rst for the tag.

    Parameters
    ----------
    tag : str
        The tag of the release, which is the heading of the section.
    news_items : dict
        The lines of the news items for each category.

    Returns
    -------
    str
        The section, with the categories in alphabetical order.
    """
    new_news_content = f"\n{tag}\n=====\n\n"
    for category_name in sorted(news_items.keys()):
        items = news_items[category_name]
        if items:
            new_news_content += f"**{category_name}:**\n\n"
            new_news_content += "".join(f"{item}\n" for item in items)
            new_news_content += "\n"
    return new_news_content


def write_merged_file(new_news_content, changelog_path):
    """Add the section below ".. current developments" in CHANGELOG.rst.

    Parameters
    ----------
    new_news_content : str
        The section to add.
    changelog_path : Path
        The path to CHANGELOG.rst.
    """
    changelog_path = Path(changelog_path)
    current_content = changelog_path.read_text(encoding="utf-8")
    insert_position = (
        current_content.find(CHANGELOG_HEADER) + len(CHANGELOG_HEADER) + 1
    )
    final_content = (
        current_content[:insert_position]
        + new_news_content
        + current_content[insert_position:]
    )
    changelog_path.write_text(final_content, encoding="utf-8")


def remove_news_rst_files(news_dir_path):
    """Remove the .rst files in the news directory except TEMPLATE.rst.

    Parameters
    ----------
    news_dir_path : Path
        The path to the directory with the news files.
    """
    for file_path in Path(news_dir_path).glob("*.rst"):
        if file_path.name != TEMPLATE_NAME:
            file_path.unlink()


def main(arguments):
    check_only = "--check" in arguments
    tags = [argument for argument in arguments if argument != "--check"]
    if not tags and not check_only:
        raise SystemExit(
            "No tag was given. Please run "
            "'python update-changelog.py <tag>', or "
            "'python update-changelog.py --check' to only read the news "
            "files."
        )
    tag = tags[0] if tags else "unreleased"

    try:
        news_items = collect_news_items(NEWS_DIR_PATH)
    except ValueError as error:
        raise SystemExit(f"The news files could not be read. {error}")
    new_news_content = format_news(tag, news_items)

    if not check_only:
        write_merged_file(new_news_content, CHANGELOG_PATH)
        remove_news_rst_files(NEWS_DIR_PATH)

    # Print for debugging
    print(new_news_content)


if __name__ == "__main__":
    main(sys.argv[1:])
