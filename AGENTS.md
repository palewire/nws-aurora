# Agent Guide

This repository is `nws-aurora`, a small Python package published on PyPI. It
downloads aurora forecast data (images, a global grid and a short term
forecast) from the NOAA Space Weather Prediction Center, with a `nwsaurora`
command-line tool.

## Repository Structure

- `nws_aurora/__init__.py`: The public functions that download and parse data.
- `nws_aurora/cli.py`: The Click command-line tool.
- `test.py`: Tests. They download live data from NOAA, so they can fail when
  the feed is down or changes.
- `data/`: Saved snapshots of the feeds. Do not edit or regenerate them.
- `docs/`: Sphinx documentation, built by the Documentation workflow.
- `.github/workflows/continuous-deployment.yaml`: Checks, tests, build and
  the tagged PyPI release.
- `Pipfile`, `Pipfile.lock`: Old setup files that are no longer used.
- `Makefile`: Setup and check commands.

## Setup

- Use `uv` for everything. Run `make install` to set up the project.
- Run `make check` before you commit. It runs lint, a format check and the
  `ty` type checker.
- Run `make test` for the tests. Run them on Python 3.12 and 3.13 when you
  change behavior.
- The pre-commit hooks also run on commit. Install them with `make install`.

## Rules

- This is a published package. Do not change the public function names, what
  they return, the `nwsaurora` command or its options, or how the version is
  set (it comes from git tags through `setuptools_scm`) unless the task asks.
- Never publish a release or push a tag unless Ben asks.
- Never read, print or commit `.env` files or tokens.
- Write Google-style docstrings for every function, with Args, Returns and
  Examples. Use `# doctest: +SKIP` on examples that would call the network.
- Use type hints in the short form (`list`, `X | None`).
- Prefer a per-line `# noqa: RULE  # reason` over a risky rewrite.
- The `help=` text on the Click commands and the docstring on `cmd` are what
  users see in `--help`. Do not reword them without a reason.
