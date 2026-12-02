# Release Automation

pypubfigs releases are automated with GitHub Actions via `.github/workflows/release.yml`.

## Before the first automated release

Add a project-scoped PyPI API token for `pypubfigs` as the repository Actions
secret `PYPI_API_TOKEN`:

1. On PyPI, open Account settings, then API tokens, and create a token with the
   scope set to the `pypubfigs` project.
2. In the GitHub repository, add it under Settings, then Secrets and variables,
   then Actions, or run
   `gh secret set PYPI_API_TOKEN --repo JLSteenwyk/pypubfigs` and paste the
   token when prompted.

The PyPI job runs in the `pypi` environment. GitHub creates it on the first
run; add protection rules under Settings, then Environments, if releases
should need approval. Never commit a token or print it in release logs.

## Supported release triggers

1. Push a version tag (recommended): `vX.Y.Z`
2. Manually run the `Release` workflow from GitHub Actions (optional `version` input)

## Making a release

1. Update `pypubfigs/version.py` and move the `Unreleased` entries in
   `CHANGELOG.md` under a new `## X.Y.Z` header. The `Version Consistency`
   workflow checks that the two match.
2. Commit and push to `main`.
3. Tag and push: `git tag vX.Y.Z && git push origin vX.Y.Z`.

## Behavior

The workflow will:

1. Validate that `pypubfigs/version.py` matches the requested/tagged version.
2. Check that `CHANGELOG.md` and `pypubfigs/version.py` agree.
3. Build source and wheel distributions with `python -m build`.
4. Run `twine check` on built artifacts.
5. Create a GitHub Release and attach `dist/*` artifacts.
6. For version tags, publish those same validated artifacts to PyPI in a separate job.

To retry a PyPI failure, rerun the failed job or dispatch the workflow against
the existing release tag. Dispatches from a branch build the GitHub release only.

## Manual PyPI release

Use this fallback if the automated job cannot publish. PyPI versions and
filenames are immutable. Before uploading, bump `pypubfigs/version.py` and
`CHANGELOG.md` to a version that does not already exist on PyPI.

```shell
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade build twine
rm -rf dist build *.egg-info
python -m build
twine check dist/*
twine upload dist/* -r pypi
```

Do not pass `--universal`; pypubfigs supports Python 3.12+ and should publish a
`py3-none-any` wheel.
