# SauceDemo UI Automation Suite

Clean UI test automation framework for [SauceDemo](https://www.saucedemo.com) built with **Python**, **Pytest**, and **Playwright** (`uv`).

> **Status:** Milestone 2 — Page Object Model (POM) & Pytest Fixtures.

## Quick Start

```bash
uv sync
uv run playwright install chromium
uv run pytest -m smoke
```

## Running Tests (CLI Cheatsheet)

By default, Playwright runs **headless** (fastest for full runs and CI). Use the flags below when writing, debugging, or recording tests locally:

```bash
# 1. Standard headless runs (fastest)
uv run pytest                                  # Run the full test suite (headless)
uv run pytest -m smoke                         # Run only @pytest.mark.smoke tests
uv run pytest -k "test_standard_user_can_login" # Run a single test by name

# 2. Live browser & slow motion (great while building/debugging tests)
uv run pytest -m smoke --headed                # Open a visible browser window
uv run pytest -m smoke --headed --slowmo=500   # Slow down each action by 500ms so you can watch every step

# 3. Recording traces, videos & screenshots (artifacts saved under test-results/)
uv run pytest -m smoke --tracing=on            # Record full timeline trace (DOM, network, console)
uv run pytest --tracing=retain-on-failure      # Keep traces only when a test fails (best for CI/regression)
uv run pytest -m smoke --video=on              # Record .webm video for every test
uv run pytest --video=retain-on-failure --screenshot=only-on-failure  # Record video + screenshot only on failure

# Open a recorded trace in Playwright's interactive Trace Viewer:
uv run playwright show-trace test-results/<test-folder>/trace.zip

# 4. Cross-browser & code quality checks
uv run pytest --browser chromium --browser firefox  # Run across multiple browsers (install firefox first)
uv run ruff check .                                 # Lint code
uv run ruff format --check .                        # Verify code formatting
```
