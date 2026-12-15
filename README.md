Please read the following guidelines for contributors:

How are the files in the repository maintained and used?

- We create PRs to `main` and then manually merge from `main` to `v0`.
- We then use reusable scripts located in the `v0` branch.
- We release by pushing a version tag such as `0.1.0` (no `v` prefix) to the latest commit of `main`, or `0.1.0-rc.0` for a pre-release. The release moves the news items into `CHANGELOG.rst`.

Where are the `.github/workflows` used?

- `_tests-on-pr.yml` is used in `scikit-package`.
- `_tests-on-pr-no-codecov-no-headless.yml` is used in `skpkg-package-system`. It does not include Codecov, builds, or headless testing.
