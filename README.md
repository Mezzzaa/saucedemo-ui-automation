# SauceDemo UI Automation Suite

[![UI Test Suite](https://github.com/Mezzzaa/saucedemo-ui-automation/actions/workflows/ci.yml/badge.svg)](https://github.com/Mezzzaa/saucedemo-ui-automation/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12%2B-blue?logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-Pytest-2EAD33?logo=playwright&logoColor=white)
![Ruff](https://img.shields.io/badge/Lint%20%26%20Format-Ruff-D7FF64?logo=ruff&logoColor=black)

A clean, maintainable UI test automation framework for [SauceDemo](https://www.saucedemo.com) built with **Python**, **Pytest**, **Playwright**, and **`uv`**.

Designed as a production-style portfolio project demonstrating **Page Object Model (POM)** separation, deterministic locator strategies, Pytest parametrization & custom fixtures, explicit defect tracking (`xfail`), failure forensics, and cross-browser CI/CD.

---

## Engineering Highlights

* **Strict Page Object Model (`pages/`):** Page Objects expose locators, navigation, and actions only—all assertions (`expect(...)`, `assert ...`) live cleanly inside `tests/`.
* **Resilient Locator Strategy:** Configured globally via `playwright.selectors.set_test_id_attribute("data-test")` in `conftest.py`, combined with scoped role locators and Playwright web-first auto-waiting (zero `time.sleep()` calls).
* **Centralized Test Data & Fixtures (`data/`, `conftest.py`):** Immutable `@dataclass(frozen=True)` models for user personas, catalog products, and checkout inputs, paired with a reusable `logged_in_page` fixture to keep non-auth tests concise.
* **Known Defect Tracking (`tests/test_known_defects.py`):** Real defects in SauceDemo's `problem_user` persona are documented and verified using `@pytest.mark.known_bug` + `@pytest.mark.xfail(..., strict=True)` so CI stays green while alerting immediately (`XPASS`) if an underlying bug is fixed.
* **CI/CD & Failure Forensics (`.github/workflows/ci.yml`):** Every push and PR runs Ruff linting/formatting checks followed by a parallel **Chromium + Firefox** test matrix, uploading self-contained HTML reports (`reports/report-<browser>.html`) and Playwright failure traces/screenshots (`test-results/`).

---

## Project Structure

```text
.
├── .github/workflows/
│   └── ci.yml                  # Lint & cross-browser Playwright CI pipeline
├── data/
│   ├── checkout.py             # CheckoutInfo dataclass & defaults
│   ├── products.py             # Product catalog constants & tax rate (8%)
│   └── users.py                # UserCredentials & SauceDemo test personas
├── pages/
│   ├── base_page.py            # Shared header, cart badge, menu & currency parser
│   ├── cart_page.py            # Shopping cart locators & actions
│   ├── checkout_page.py        # Checkout step 1, step 2 & completion actions
│   ├── inventory_page.py       # Catalog sorting, item cards & product detail helpers
│   └── login_page.py           # Login form locators & actions
├── tests/
│   ├── test_auth.py            # Smoke login checks, validation, locked_out_user, logout & route guard
│   ├── test_checkout.py        # E2E checkout math, form validation, cart removal & cancel
│   ├── test_inventory.py       # All 4 sort orders, cart badge sync & item detail sync
│   └── test_known_defects.py   # Strict xfail tests tracking known problem_user bugs
├── .env.example                # Template for SAUCE_PASSWORD and optional BASE_URL
├── conftest.py                 # Selector config, base_url, POM & logged_in_page fixtures
├── pyproject.toml              # uv dependencies, Pytest options/markers & Ruff config
└── uv.lock                     # Cross-platform lockfile for reproducible CI runs
```

---

## Test Coverage Matrix

**23 test cases** per browser (**20 passing**, **3 expected failures (`xfail`)**):

| Suite | Marker | Cases | Coverage |
| :--- | :--- | :---: | :--- |
| [tests/test_auth.py](tests/test_auth.py) | `smoke`, `regression` | 8 | Login page health check, `standard_user` sign-in (smoke), logout + session revocation, `locked_out_user`, parametrized invalid/missing credentials, unauthenticated `/inventory.html` guard |
| [tests/test_inventory.py](tests/test_inventory.py) | `regression` | 6 | Parametrized sorting (`az`, `za`, `lohi`, `hilo`), cart badge & button state sync, item-detail-to-inventory state sync |
| [tests/test_checkout.py](tests/test_checkout.py) | `regression` | 6 | Multi-item E2E checkout (subtotal, 8% tax, grand total), parametrized field validation, cart item removal, checkout cancel |
| [tests/test_known_defects.py](tests/test_known_defects.py) | `known_bug` | 3 | Strict `xfail` checks for `problem_user` duplicate 404 images, broken `hilo` sort, and overwritten last-name input |

---

## Quick Start

```bash
# 1. Install Python dependencies (automatically provisions .venv)
uv sync

# 2. Install Playwright Chromium browser (add firefox if testing cross-browser)
uv run python -m playwright install chromium

# 3. Copy the env template, then set SAUCE_PASSWORD (shown on the SauceDemo login page)
cp .env.example .env

# 4. Run the fast smoke suite
uv run python -m pytest -m smoke
```

---

## Running Tests (CLI Cheatsheet)

Headless execution, parallel test execution (`-n auto` via `pytest-xdist`), failure screenshots (`--screenshot=only-on-failure`), trace retention (`--tracing=retain-on-failure`), and standalone HTML report generation (`reports/report.html`) are configured by default in `pyproject.toml`.

> **Tip:** Commands use `uv run python -m ...` so they work identically across Linux, macOS, and Windows (avoiding Windows Smart App Control `os error 4551` on `.venv\Scripts\*.exe` wrappers).

```bash
# 1. Standard suite & marker runs (headless & parallel — fastest for CI & full checks)
uv run python -m pytest                                   # Full suite + generates reports/report.html
uv run python -m pytest -m smoke                          # Critical smoke tests only
uv run python -m pytest -m regression                     # Full regression suite (excludes known_bug)
uv run python -m pytest -m known_bug                      # Known problem_user defect checks
uv run python -m pytest -k "test_complete_multi_item_checkout"  # Run a single test by name

# 2. Live browser & slow motion (use -n 0 to run sequentially when watching tests)
uv run python -m pytest -m smoke -n 0 --headed                 # Watch smoke tests in a visible browser
uv run python -m pytest -m smoke -n 0 --headed --slowmo=500    # Pause 500ms between each action
uv run python -m pytest -n 0 --headed                          # Watch the full suite in a visible browser
uv run python -m pytest -n 0 --headed --slowmo=300             # Watch the full suite in slow motion

# 3. Recording traces, videos & screenshots (artifacts saved under test-results/)
uv run python -m pytest -m smoke --tracing=on             # Record timeline trace (DOM, network, console)
uv run python -m pytest -m smoke --video=on               # Record .webm video for every test
uv run python -m pytest --video=retain-on-failure         # Keep video only when a test fails

# Open any recorded trace in Playwright's interactive Trace Viewer:
uv run python -m playwright show-trace test-results/<test-folder>/trace.zip

# 4. Cross-browser & code quality checks
uv run python -m playwright install firefox               # One-time Firefox install
uv run python -m pytest --browser chromium --browser firefox
uv run ruff check .                                       # Linter check
uv run ruff format --check .                              # Formatting check
```

---

## Viewing CI Reports & Artifacts

On every GitHub Actions run in the **Actions** tab, two artifacts are uploaded per browser (`chromium` and `firefox`):
1. **`pytest-report-<browser>`** — Download and open `report-<browser>.html` locally in any browser for the full test summary.
2. **`playwright-artifacts-<browser>`** — Contains failure screenshots and `trace.zip` files (when generated), inspectable via `uv run python -m playwright show-trace`.
