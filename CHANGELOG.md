# CHANGELOG

## v1.0.0 (2026-12-28)

- BREAKING: Drops support for Python 3.10 ([upgrade guide](UPGRADE_GUIDE.md#upgrading-from-0x-to-10))
- Fixes rewriting cassettes that contain a binary request body or other `!!binary |` text when no response is converted
- Fixes crashes on null response bodies, null interactions, and binary responses that are not gzip-compressed JSON
- Excludes tests from built wheels
- Migrates license metadata to an SPDX expression
- Updates mypy and the Codecov GitHub Action

## v0.3.0 (2025-11-18)

- Drops support for Python 3.8 and 3.9
- Bumps deps

## v0.2.0 (2024-06-23)

- Adds `--version` CLI command

## v0.1.1 (2024-03-14)

- Fixes a bad reference for the CLI entrypoint

## v0.1.0 (2024-03-14)

- Initial release
- Provide a directory and the tool will convert all binary responses in those cassettes to human-readable JSON
