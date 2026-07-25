# Swag Labs E2E Test Automation

## 1. Approach

Page Object Model + component-based architecture.  
Each page is a class that extends `BasePage`, components are reusable UI blocks (`Header`, `Sidebar`, `ProductCard`).  
The data layer (`models/`) separates entities from page logic.  
The main scenario (`main.py`) orchestrates a full checkout flow: login → add products → cart → checkout → PDF download → XLSX report.

## 2. Tools

| Tool | Reason |
|---|---|
| **Playwright** | Auto-waiting, CDP protocol, `expect_download`, browser contexts isolation |
| **pydantic-settings** | Typed config from `.env`, validation, `Literal` constraint for browser names |
| **pytest** | Test runner, fixtures, parametrization |
| **pandas + openpyxl** | XLSX report generation with structured formatting |

## 3. Architecture

```
saucedemo_tests/
├── config/          # Settings (pydantic) + URL routes
├── models/          # User, Product dataclasses + product_service
├── pages/           # Page objects (Login, Products, Cart, Checkout)
├── components/      # Reusable UI blocks (Header, Sidebar, ProductCard)
├── utils/           # Logger, XLSX reporter, price parser
├── tests/           # Pytest fixtures + test stubs
└── main.py          # E2E scenario runner
```

All pages inherit `BasePage`, which wraps Playwright `Page` and provides `click`, `type`, `wait_for_element`, `get_text`, etc. with built-in logging and timeout handling.

## 4. Challenges & Solutions

| Challenge | Solution |
|---|---|
| Flaky navigation timeouts in headless mode | `domcontentloaded` wait strategy, increased default timeout |
| CI without system deps for Chromium | Pre-built `mcr.microsoft.com/playwright` Docker image with all libs |
| Duplicated parsing of `$29.99` strings | `parse_price()` utility with regex |
| Multiple page objects for checkout (3 files) | Unified `CheckoutPage` with `start_checkout` → `fill_form` → `continue_checkout` → `finish_checkout` |
| Global logger — no class context | `logging.getLogger(self.__class__.__name__)` in `BasePage` |

## 5. Improvements (if continued)

- **Parallel execution** — split tests by browser context, run with `pytest-xdist`
- **Allure reporting** — attach screenshots + video on failure
- **API mocking** — intercept `/inventory.html` for offline testing
- **Visual regression** — Playwright `expect(page).to_have_screenshot()`
- **CI pipeline** — GitHub Actions with matrix: `[chromium, firefox]` × `[headless, headed]`

---

## Run

```bash
# Local
cd saucedemo_tests
pip install -r requirements.txt
playwright install chromium
python3 main.py

# Docker
docker compose up --build
```
