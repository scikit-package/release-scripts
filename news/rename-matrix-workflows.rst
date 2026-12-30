**Added:**

* Add ``_matrix-and-codecov.yml`` and ``_matrix-no-codecov.yml``, the new names of the matrix workflows. The names no longer say ``on-merge-to-main`` because the workflows that call them run on a release or a manual dispatch.

**Changed:**

* Call ``_matrix-and-codecov.yml`` in the ``matrix-and-codecov.yml`` template.

**Deprecated:**

* Deprecate the names ``_matrix-and-codecov-on-merge-to-main.yml`` and ``_matrix-no-codecov-on-merge-to-main.yml``. They still work and forward their inputs to the workflows with the new names. Please call the new names instead.

**Removed:**

* <news item>

**Fixed:**

* <news item>

**Security:**

* <news item>
