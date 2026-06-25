import yaml
import asyncio
from collections import Counter
from .data_collector import DataCollector
from .gra_integrator import GRAIntegrator
from .price_optimizer import PriceMinimizer
from .market_api import MarketSearch, UserPreferences
from .user_manager import UserManager, UserPreferences as UMPrefs
from .subscription_manager import SubscriptionManager
from .payment_processor import PaymentProcessor

class AngelAssistant:
    def __init__(self, config_path: str):
        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = yaml.safe_load(f)
        self.data_collector = DataCollector(self.config)
        self.gra = GRAIntegrator(self.config)
        self.price_optimizer = PriceMinimizer(self.config)
        self.user_manager = UserManager(self.config)
        self.sub_manager = SubscriptionManager(self.config)
        self.payment_processor = PaymentProcessor(self.config)
        self.user_id = "demo_user"

    async def run(self):
        user = self.user_manager.get_user(self.user_id)
        if not user:
            prefs = UMPrefs(categories=["electronics", "books"], price_max=500)
            user = self.user_manager.create_user(self.user_id, prefs)
        prefs_obj = self.user_manager.get_preferences(self.user_id)

        current_plan = user.get("subscription", "free")
        print(f"\nВаш тариф: {current_plan}")
        print("Доступные планы:")
        for plan in self.sub_manager.get_all_plans():
            print(f"  {plan['name']}: ${plan['price']} - {', '.join(plan['features'])}")

        if current_plan == "free":
            answer = input("\nХотите улучшить подписку? (y/n): ")
            if answer.lower() == 'y':
                await self._upgrade_subscription()
                user = self.user_manager.get_user(self.user_id)
                current_plan = user.get("subscription", "free")

        user_data = self.data_collector.load_user_data()
        state = self.gra.build_state(user_data)
        trajectories, weights = self.gra.predict_futures(state)

        async with MarketSearch(self.config) as market:
            if prefs_obj and prefs_obj.categories:
                top_category = prefs_obj.categories[0]
            else:
                purchases = user_data.get('purchases', [])
                cat_counter = Counter(p.get('category') for p in purchases if p.get('category'))
                top_category = cat_counter.most_common(1)[0][0] if cat_counter else 'electronics'

            products = await market.search(top_category, category=top_category)
            if prefs_obj:
                products = [p for p in products if prefs_obj.price_min <= p.get('price', 0) <= prefs_obj.price_max]

            services = await market.search_services("general", prefs_obj)

        max_recs = 5 if current_plan == "free" else 10 if current_plan == "pro" else 20

        print(f"\n=== Рекомендации (до {max_recs} товаров) ===")
        for p in products[:max_recs]:
            print(f"  [{p['category']}] {p['title']} - ${p['price']}")

        print(f"\n=== Услуги ===")
        for s in services[:5]:
            print(f"  [{s['category']}] {s['title']} - ${s['price']}")

        print(f"\n=== Оптимизированные предложения ===")
        optimized = self.price_optimizer.optimize(products)
        for p in optimized[:3]:
            print(f"  {p['title']} - ${p['price']} (лучшая цена)")

    async def _upgrade_subscription(self):
        print("\nВыберите план:")
        plans = self.sub_manager.get_all_plans()
        for i, plan in enumerate(plans):
            print(f"{i+1}. {plan['name']} - ${plan['price']}")
        try:
            choice = int(input("Введите номер: ")) - 1
        except ValueError:
            print("Неверный ввод.")
            return
        if 0 <= choice < len(plans):
            plan = plans[choice]
            amount = plan['price']
            if amount == 0:
                print("Бесплатный план уже активен.")
                return

            print("\nВыберите способ оплаты:")
            methods = ["stripe", "paypal", "btc", "eth"]
            for i, m in enumerate(methods):
                print(f"{i+1}. {m}")
            try:
                method_choice = int(input("Введите номер: ")) - 1
            except ValueError:
                print("Неверный ввод.")
                return
            if 0 <= method_choice < len(methods):
                method = methods[method_choice]
                print(f"\nОплата ${amount} USD через {method}...")
                result = self.payment_processor.process_payment(method, amount)
                if result["success"]:
                    user = self.user_manager.get_user(self.user_id)
                    user["subscription"] = plan['name'].lower()
                    self.user_manager._save_users()
                    print(f"\nПодписка обновлена до {plan['name']}!")
                    print(f"Транзакция: {result['transaction_id']}")
                else:
                    print(f"\nОшибка оплаты: {result.get('error', 'Unknown')}")
            else:
                print("Неверный выбор метода.")
        else:
            print("Неверный выбор плана.")
