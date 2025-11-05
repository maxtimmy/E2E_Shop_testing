# E2E Shop Quality
Комплексный набор автотестов для интернет‑магазина: API + UI + контракты + письма + платежные вебхуки + i18n + визуальные снапшоты.

## Что внутри
- API: httpx + pytest, моки через pytest-httpx/respx, валидация jsonschema и OpenAPI (schemathesis).
- UI: Playwright (Python), Page Object'ы, скриншоты, базовые a11y-проверки.
- Письма: проверка контента через MailHog API.
- Платежи/Доставка: простые моки и вебхуки (FastAPI), docker-compose для локального контура.
- CI: GitHub Actions — прогон API и UI, выгрузка отчётов и артефактов.

## Быстрый старт (локально)
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install
docker compose -f docker-compose.test.yml up --build -d
pytest --html=reports/report.html
```

## Структура
- `api/` — API-тесты, клиенты, схемы, фабрики.
- `ui/` — e2e‑тесты в браузере, Page Objects, снапшоты.
- `integrations/` — MailHog utils и моки платежей/доставки.
- `contracts/` — OpenAPI и property-based тесты (schemathesis).

## Переменные окружения
- `BASE_URL` (по умолчанию `http://localhost:8080`) — базовый URL магазина.
- `PAYMENTS_WEBHOOK_URL`, `SHIPPING_URL` — адреса моков (из compose).
- `MAILHOG_API` (по умолчанию `http://localhost:8025/api`).

