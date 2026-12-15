**Added:**

* <news item>

**Changed:**

* <news item>

**Deprecated:**

* <news item>

**Removed:**

* <news item>

**Fixed:**

* Fix the ``build-and-publish-docs-on-dispatch.yml`` template, which failed with ``Error from function 'fromJSON': empty input`` because the ``docs`` job read the output of a job it did not depend on. The template now passes ``python_version: 0`` and ``_release-docs.yml`` finds the latest Python version itself.

**Security:**

* <news item>
