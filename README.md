# aikenf GitHub Repository Catalog

[![License](https://img.shields.io/github/license/aikenf/catalog)](LICENSE)
[![Latest release](https://img.shields.io/github/v/release/aikenf/catalog)](https://github.com/aikenf/catalog/releases/latest)

A searchable catalog of the public repositories owned by [@aikenf](https://github.com/aikenf), published with GitHub Pages and refreshed monthly.

## Catalog API v1

| Endpoint | Description |
| --- | --- |
| `/api/v1/catalog.json` | Public repository metadata, statistics, versions, sources, and generation details. |
| `/api/v1/contributions.json` | Yearly and monthly contribution counts, active days, and current/longest streaks. |
| `/api/v1/status.json` | Build metadata and site statistics compatible with [`kreier/status-api`](https://github.com/kreier/status-api). |
| [`/api/v1/openapi.yaml`](api/v1/openapi.yaml) / [`openapi.json`](api/v1/openapi.json) | OpenAPI 3.1.0 specification for Catalog API v1. |

Repository version values use the latest GitHub release tag, or the repository's latest tag if no release exists. The status build version comes from the newest reachable Git tag; the Pages workflow checks out the full Git history to make that tag available.

The API schema and generator are based on the [Catalog API v1 reference](https://github.com/kreier/catalog). The generator uses Python's standard library and the GitHub REST and GraphQL APIs. Private repositories are filtered out before any catalog output is created.

## Publishing

The workflow in `.github/workflows/pages.yml` builds the site on pushes to `main`, monthly on the first day, and on manual dispatch. It publishes the `main` branch through GitHub Pages using the Actions deployment source. The workflow token only needs the repository's built-in `GITHUB_TOKEN`; no personal access token or extra secret is required.

To build locally, set `GITHUB_TOKEN` (or authenticate with `gh`) and run:

```sh
mkdir -p _site/api/v1
cp index.html _site/index.html
cp api/v1/openapi.yaml api/v1/openapi.json _site/api/v1/
python3 scripts/build_catalog.py --owner aikenf --output-dir _site --skip-status-cache --skip-accounts
```

The workflow also writes `/api/v1/status.json` before deploying the Pages artifact.

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for release history.
