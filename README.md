https://orcid.org/my-orcid?orcid=0009-0004-1872-1153
https://doi.org/10.5281/zenodo.20845699
----------
# Angel-in-Pocket Shopping Assistant

**RU | EN**

Персональный активный ассистент покупок на основе GRA‑подхода с **платной подпиской** и **персонализированным поиском** товаров и услуг.

Personal active shopping assistant based on a GRA-style architecture with **paid subscriptions** and **personalized search** for products and services.

---

## Возможности | Features

- **GRA-интеграция** — иерархическое состояние, многовариантное прогнозирование, ранжирование по стабильности.  
  **GRA integration** — hierarchical state, multi-trajectory forecasting, stability-based ranking.

- **Персонализация** — учёт предпочтений: категории, бренды, ценовые диапазоны, история покупок.  
  **Personalization** — user preferences: categories, brands, price ranges, purchase history.

- **Поиск товаров и услуг** — через публичные API с умной фильтрацией.  
  **Product and service search** — via public APIs with smart filtering.

- **Платная подписка** — тарифы Free / Pro / Enterprise.  
  **Paid subscriptions** — Free / Pro / Enterprise plans.

- **Оплата** — Stripe, PayPal, криптовалюты (BTC/ETH) в режиме эмуляции для демо.  
  **Payments** — Stripe, PayPal, and crypto (BTC/ETH) in simulated demo mode.

- **Оптимизация цены** — роевой алгоритм для поиска лучших предложений.  
  **Price optimization** — swarm-based algorithm to find the best offers.

---

## Установка | Installation

```bash
git clone https://github.com/qqewq/Angel-in-Pocket-Shopping-Assistant.git
cd Angel-in-Pocket-Shopping-Assistant

# вариант 1: через pyproject
pip install -e .

# вариант 2: через requirements.txt
pip install -r requirements.txt
```

Убедитесь, что у вас установлен Python 3.8 или выше.  
Make sure you are using Python 3.8 or higher.

---

## Запуск демо | Running the demo

```bash
python examples/run_demo.py
```

### Сценарий демо | Demo flow

1. Создаётся или загружается пользователь `demo_user` с дефолтными предпочтениями.  
   Create or load `demo_user` with default preferences.

2. Показываются доступные тарифные планы и текущий план.  
   Show available subscription plans and current plan.

3. Предлагается апгрейд подписки и выбор метода оплаты.  
   Offer to upgrade the subscription and choose a payment method.

4. Платёж проходит в **симуляционном режиме** — реальные деньги не списываются.  
   The payment is processed in **simulation mode** — no real money is charged.

5. Ассистент собирает данные, строит состояние GRA, ищет товары и услуги и выдаёт рекомендации с учётом подписки.  
   The assistant collects data, builds the GRA state, searches products and services, and outputs recommendations based on the active plan.

---

## Конфигурация | Configuration

Все параметры находятся в `config.yaml`.  
All settings are stored in `config.yaml`.

### Основные секции | Main sections

- `data` — пути к пользовательской истории и данным.  
  `data` — user history and data paths.

- `gra` — настройки уровней и горизонта прогнозирования.  
  `gra` — hierarchy levels and prediction horizon.

- `market` — источники товаров и услуг, параметры поиска.  
  `market` — product and service sources, search parameters.

- `swarm` — гиперпараметры роевого оптимизатора.  
  `swarm` — hyperparameters for the swarm optimizer.

- `subscription` — тарифные планы Free / Pro / Enterprise.  
  `subscription` — Free / Pro / Enterprise plan definitions.

- `payment` — настройки Stripe, PayPal и криптовалют.  
  `payment` — Stripe, PayPal, and crypto settings.

Проект из коробки работает в demo mode: SDK платежей могут отсутствовать, а транзакции будут эмулироваться.  
The project runs in demo mode out of the box: payment SDKs are optional, and transactions will be simulated.

---

## Структура проекта | Project structure

```text
Angel-in-Pocket-Shopping-Assistant/
├── README.md
├── requirements.txt
├── pyproject.toml
├── config.yaml
├── src/
│   ├── __init__.py
│   ├── gra_adapters/
│   │   ├── __init__.py
│   │   ├── core_adapter.py
│   │   ├── multiverse_adapter.py
│   │   ├── rank_adapter.py
│   │   └── swarm_adapter.py
│   ├── data_collector.py
│   ├── gra_integrator.py
│   ├── price_optimizer.py
│   ├── market_api.py
│   ├── assistant.py
│   ├── user_manager.py
│   ├── subscription_manager.py
│   ├── payment_processor.py
│   └── preferences.py
├── examples/
│   └── run_demo.py
└── tests/
    └── test_gra_integrator.py
```

Код можно постепенно заменить на реальные адаптеры GRA и боевые платёжные шлюзы, просто обновляя конфигурацию и импорты.  
You can gradually replace the stubs with real GRA adapters and production payment gateways by updating configuration and imports.

---

## Подписка и платежи | Subscriptions and payments

### RU

- Тарифы задаются в `config.yaml` в секции `subscription.plans`.
- Обновление подписки в демо происходит через консольный диалог.
- Поддерживаемые методы: `stripe`, `paypal`, `btc`, `eth`.
- Если SDK или реальные ключи не заданы, `PaymentProcessor` автоматически переключается на симуляцию.

### EN

- Plans are defined in `config.yaml` under `subscription.plans`.
- Subscription upgrade happens via console prompts in the demo.
- Supported methods: `stripe`, `paypal`, `btc`, `eth`.
- If SDKs or real keys are missing, `PaymentProcessor` falls back to simulated payments automatically.

---

## Лицензия | License

MIT
