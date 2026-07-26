# Swag Labs — автоматизация E2E-сценариев

## 1. Подход

Архитектура: Page Object Model + компоненты.  
Каждая страница — класс, наследующий `BasePage`; компоненты — переиспользуемые UI-блоки (`Header`, `Sidebar`, `ProductCard`).  
Слой данных (`models/`) отделяет сущности от логики страниц.  
Главный сценарий (`main.py`) выполняет полный цикл оформления заказа: логин → добавление товаров → корзина → оформление → PDF → XLSX-отчёт.

## 2. Инструменты

| Инструмент | Назначение |
|---|---|
| **Playwright** | Автоожидание, протокол CDP, `expect_download`, изоляция браузерных контекстов |
| **pydantic-settings** | Типизированная конфигурация из `.env`, валидация, ограничение `Literal` для имён браузеров |
| **pandas + openpyxl** | Генерация XLSX-отчётов со структурированным форматированием |

## 3. Архитектура

```
src/
├── config/          # Настройки (pydantic) + маршруты URL
├── models/          # Dataclass-ы User, Product + product_service
├── pages/           # Page-объекты (Login, Products, Cart, Checkout)
├── components/      # Переиспользуемые UI-блоки (Header, Sidebar, ProductCard)
├── utils/           # Логгер, XLSX-репортёр, парсер цен
└── main.py          # Запуск E2E-сценария
```

Все страницы наследуют `BasePage`, который оборачивает Playwright `Page` и предоставляет методы `click`, `type`, `wait_for_element`, `get_text` и т.д. со встроенным логированием и обработкой таймаутов.

## 4. Проблемы и решения

| Проблема | Решение |
|---|---|
| Нестабильные таймауты навигации в headless-режиме | Стратегия ожидания `domcontentloaded`, увеличенный таймаут по умолчанию |
| Отсутствие системных зависимостей Chromium в CI | Готовый Docker-образ `mcr.microsoft.com/playwright` со всеми библиотеками |
| Дублирование парсинга строк вида `$29.99` | Утилита `parse_price()` с регулярным выражением |
| Множество page-объектов для оформления (3 файла) | Единый `CheckoutPage` с цепочкой `start_checkout` → `fill_form` → `continue_checkout` → `finish_checkout` |
| Глобальный логгер без контекста класса | `logging.getLogger(self.__class__.__name__)` в `BasePage` |

---

## Запуск

```bash
# Локально
cd src
pip install -r requirements.txt
playwright install chromium
python3 main.py

# Docker
docker compose up --build
```
