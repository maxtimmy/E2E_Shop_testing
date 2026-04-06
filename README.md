This project demonstrates how to test a real production-like system:
- isolated environments
- reproducible tests
- no dependency on external services

# 🧪 Full-stack QA Testing Framework

Covers:
- API testing
- UI testing (Playwright)
- Contract testing (schemathesis)
- Email testing (MailHog)
- Mocked integrations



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

