=============
Release notes
=============

.. current developments

0.3.1
=====

**Added:**

* Check the format of the news files in ``_check-news-item.yml``, so a pull request with a news file that the release cannot read fails, with a message that names the file and the line.
* Read the news files in a pre-release, without changing them, so a pre-release stops on a news file that would stop the full release.
* Add the ``--check`` option to ``update-changelog.py``, which prints the changelog section without changing any file.

**Fixed:**

* Stop the changelog update with a message that names the news file and the line when a news file has text before its first heading or a heading that is not a category, instead of a Python error.
* Keep the wrapped lines of a news item indented in ``CHANGELOG.rst``, so they stay part of the item.
* Leave out the wrapped lines of a ``* No news`` item, which were added to ``CHANGELOG.rst``.


0.3.0
=====

**Added:**

* Add ``_matrix-and-codecov.yml`` and ``_matrix-no-codecov.yml``, the new names of the matrix workflows. The names no longer say ``on-merge-to-main`` because the workflows that call them run on a release or a manual dispatch.

**Changed:**

* Call ``_matrix-and-codecov.yml`` in the ``matrix-and-codecov.yml`` template.

**Deprecated:**

* Deprecate the names ``_matrix-and-codecov-on-merge-to-main.yml`` and ``_matrix-no-codecov-on-merge-to-main.yml``. They still work and forward their inputs to the workflows with the new names. Please call the new names instead.


0.2.1
=====

**Fixed:**

* Write the latest Python version to ``GITHUB_OUTPUT`` in the matrix workflows, so they no longer use the deprecated ``set-output`` command.


0.2.0
=====

**Added:**

* Add ``.github/dependabot.yml`` so Dependabot opens one pull request a month that updates the third-party actions used by the reusable workflows.

**Changed:**

* Update the third-party actions to their latest releases: ``actions/checkout`` v7, ``actions/setup-python`` v7, ``actions/upload-artifact`` v7, ``actions/download-artifact`` v8, ``codecov/codecov-action`` v7, ``conda-incubator/setup-miniconda`` v4, ``softprops/action-gh-release`` v3, ``stefanzweifel/git-auto-commit-action`` v7 and ``peaceiris/actions-gh-pages`` v4.1.0. These run on Node 24. ``pypa/cibuildwheel`` stays at v4.3.5.

**Fixed:**

* Use the ``auto-activate`` input of ``conda-incubator/setup-miniconda`` instead of the deprecated ``auto-activate-base``, which printed a deprecation warning on every run.
* Fix the ``build-and-publish-docs-on-dispatch.yml`` template, which failed with ``Error from function 'fromJSON': empty input`` because the ``docs`` job read the output of a job it did not depend on. The template now passes ``python_version: 0`` and ``_release-docs.yml`` finds the latest Python version itself.

**Security:**

* Pin every third-party action to the commit of its release, with the version in a comment, so a moved tag cannot change the code the workflows run.


0.1.0
=====

**Added:**

* Add tests-on-pr workflow file that doesn't upload to codecov for private repos
* Add _build-release-github-no-pypi-no-docs.yml.
* A workflow to build C extension wheels with cibuildwheel. Projects that set ``build_c_ext_with_cibw: true`` need a ``[tool.cibuildwheel]`` table in ``pyproject.toml``.
* ``build_c_ext_with_cibw`` input (default ``false``) to switch C extension builds to the cibuildwheel workflow.
* Check that a full release tag points at the latest commit of the release branch, and fail early with instructions to fix the tag if it does not.
* Add merge-to-main workflow that doesn't upload to codecov
* Allow to specify packages to be installed via pip.
* Add an optional ``install_project`` input to ``_release-docs.yml``. It defaults to ``true`` and can be set to ``false`` to build documentation without installing the repository as a Python package.
* Add news item check GH workflow to communcicate the changes made in each PR, while this repository is not released as a package.
* Add ``CHANGELOG.rst`` and the ``release-on-tag.yml`` workflow, so release-scripts is released with version tags such as ``0.1.0`` by its own reusable workflows.
* Author _release-on-github-on-tag-push.yml to release on GitHub with tag push.
* Add optional run: commands for extra CLI commands in matrix and test-on-pr-no-codecov-no-headless CI.
* Add pyproject.toml for scikit-package Level 5 pre-commit hooks.
* Add an optional ``deploy_docs`` input to ``_build-wheel-release-upload.yml``. It defaults to ``true`` and can be set to ``false`` to release on GitHub and PyPI without building and deploying Sphinx documentation.
* Ensure ``pip`` is installed in the matrix tests.
* Add an optional ``submodules`` input to the testing, build, release, and documentation workflows. Accept ``"false"`` (the default), ``"true"``, or ``"recursive"`` and forward the setting to checkout steps before package installation or building, including nested build and documentation calls.
* Add run: option under test-on-pr.yml to allow running custom CLI commands like extra pip install.
* add _build-release-github-private-pure.yml reusable workflow for private pure Python repos
* The cibuildwheel workflow builds wheels for the Python versions listed in the ``pyproject.toml`` classifiers.

**Changed:**

* Replace deprecated ``checkout@v4`` with ``checkout@v6``.
* Rename all mentions of `doc` to `docs`.
* Update CI template names to match file names.
* Comment out matrix testing on merge to main.
* combine all release modalities into one template with commented-out alternatives
* Make release branch an optional input for releases.
* Change user input from github_admin_username to maintainer_github_username in build-wheel-release-upload.yml to ensure we follow the scikit-package convention for the roles of "owner" and "maintainer".
* Run the news check on ``pull_request`` instead of ``pull_request_target``, which GitHub now blocks by default in public repositories. The check needs only a read-only token and fails with an error message that says how to add a news file, instead of commenting on the pull request.
* Modify Billingegroup/release-scripts to scikit-package-scripts in URLs as the repository has been migrated.
* Changed pre-commit workflow from docformatter to ruff

**Fixed:**

* Fix name in package template and get python version dynamically. Changed from _publish-docs-on-release.yml to _release-docs.yml.
* fix check-news-item.yml trigger: replace broken expression with template var
* Pass the ``release_branch`` input of ``_build-wheel-release-upload.yml`` on to ``_release-github.yml``, so ``CHANGELOG.rst`` is committed and the tag is re-created on the given branch instead of always on ``main``.
* Use symbolic reference to checkout when tag is relocated in the release workflow.
* Ensure ``pip`` is installed for environment setup by ``conda-incubator/setup-miniconda@v3``.
* ensure `pip` is installed
* Call the nested workflows in ``_build-release-github-private-pure.yml`` by relative path, and use the version placeholder for every call in the docs-on dispatch template, so no workflow is fixed to the ``v0`` branch when the caller chose another ref.
* Install tests.txt instead of test.txt for tests-on-PR and matrix CI.
* Fixed single run of `_release-docs` workflow
* fix check-news-item.yml template: hardcode main to avoid KeyError in post_gen hook

**Security:**

* Declare the ``GITHUB_TOKEN`` permissions each caller workflow template needs, so workflows no longer depend on the repository or organization default and get no more access than they use.
* Download the news-check and changelog helper scripts at the commit of the reusable workflow that runs them, instead of from the ``main`` or ``v0`` branch, so a caller that pins a workflow to a commit or tag also pins the scripts it runs.
