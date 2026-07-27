# Swag Labs — автоматизация E2E-сценариев

E2E-тест оформления заказа на [saucedemo.com](https://www.saucedemo.com): логин → добавление товаров → корзина → оформление → валидация чека → PDF + XLSX-отчёт.

## 1. Подход

Архитектура: Page Object Model + компоненты.  
Каждая страница — класс, наследующий `BasePage`; компоненты — переиспользуемые UI-блоки (`Header`, `Sidebar`, `ProductCard`).  
Слой данных (`models/`) отделяет сущности от логики страниц.  
`CheckoutScenario` (`tests/test_checkout.py`) оркестрирует весь сценарий.  
`BrowserFactory` (`core/browser.py`) управляет жизненным циклом браузера через context manager.

## 2. Инструменты

| Инструмент | Назначение |
|---|---|
| **Playwright** | Автоожидание, `expect`-матчеры, изоляция браузерных контекстов |
| **pydantic-settings** | Типизированная конфигурация из `.env`, валидация, `Literal` для имён браузеров |
| **reportlab** | Генерация PDF-отчёта с таблицами, цветовой индикацией валидации |
| **pandas + openpyxl** | Генерация XLSX-отчёта (2 листа: сводка + товары) с форматированием валюты |

## 3. Архитектура

```
src/
├── config/          # Settings (pydantic) + Routes (константы URL)
├── core/            # BrowserFactory — запуск/остановка Playwright
├── models/          # Dataclass-ы: User, Product, Order, Users (6 тестовых пользователей)
├── pages/           # Page-объекты (Login, Products, Cart, Checkout) + BasePage
├── components/      # Переиспользуемые UI-блоки (Header, Sidebar, ProductCard)
├── services/        # OrderValidator + parse_price()
├── exporters/       # PdfExporter (reportlab) + XlsxExporter (pandas)
├── tests/           # CheckoutScenario — testable-класс E2E-сценария
├── utils/           # Настройка логгера
├── main.py          # Точка входа
├── .env             # Конфигурация (игнорируется git)
└── .env.example     # Шаблон переменных окружения
```

Все страницы наследуют `BasePage`, который оборачивает Playwright `Page` и предоставляет методы `click`, `type`, `wait_for_element`, `get_text` и т.д. со встроенным логированием и повторными попытками при таймаутах.

## 4. Проблемы и решения

| Проблема | Решение |
|---|---|
| Нестабильные таймауты навигации в headless-режиме | Стратегия ожидания `domcontentloaded`, увеличенный таймаут по умолчанию, retry-механизм в `BasePage.open()` |
| Отсутствие системных зависимостей Chromium в CI | Установка `playwright install --with-deps chromium` в Dockerfile |
| Дублирование парсинга строк вида `$29.99` | `parse_price()` в `services/price_parser.py` |
| Множество page-объектов для оформления (3 файла) | Единый `CheckoutPage` с цепочкой `start_checkout` → `fill_form` → `continue_checkout` → `finish_checkout` |
| Глобальный логгер без контекста класса | `logging.getLogger(self.__class__.__name__)` в `BasePage` |
| Длинный текст Description налезает на соседние колонки в PDF | Параграфы через `Paragraph` (reportlab) с авто-переносом строк |

## 5. Переменные окружения (`.env`)

| Переменная | По умолчанию | Описание |
|---|---|---|
| `HEADLESS` | `False` | Режим браузера |
| `BROWSER` | `chromium` | Движок: `chromium`, `firefox`, `webkit` |
| `LOG_LEVEL` | `INFO` | Уровень логирования |
| `BASE_URL` | `https://www.saucedemo.com` | URL приложения |
| `SLOW_MO` | `0` | Задержка между действиями (мс) |
| `VIEWPORT_WIDTH` | `1280` | Ширина окна браузера |
| `VIEWPORT_HEIGHT` | `720` | Высота окна браузера |
| `RETRY_TIMES` | `2` | Количество повторов при таймауте навигации |

---

## Запуск

```bash
# Локально
cd src
cp .env.example .env     # опционально
pip install -r ../requirements.txt
playwright install chromium
python3 main.py

# Docker
docker compose up --build
```

Результаты: `output/order.pdf` + `output/result.xlsx`

---

## Промпты

Промпты, использованные при разработке проекта, находятся в `docs/prompts/` (14 файлов, от архитектуры до итогового описания).
