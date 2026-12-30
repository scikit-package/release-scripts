**Added:**

* Check the format of the news files in ``_check-news-item.yml``, so a pull request with a news file that the release cannot read fails, with a message that names the file and the line.
* Read the news files in a pre-release, without changing them, so a pre-release stops on a news file that would stop the full release.
* Add the ``--check`` option to ``update-changelog.py``, which prints the changelog section without changing any file.

**Changed:**

* <news item>

**Deprecated:**

* <news item>

**Removed:**

* <news item>

**Fixed:**

* Stop the changelog update with a message that names the news file and the line when a news file has text before its first heading or a heading that is not a category, instead of a Python error.
* Keep the wrapped lines of a news item indented in ``CHANGELOG.rst``, so they stay part of the item.
* Leave out the wrapped lines of a ``* No news`` item, which were added to ``CHANGELOG.rst``.

**Security:**

* <news item>
