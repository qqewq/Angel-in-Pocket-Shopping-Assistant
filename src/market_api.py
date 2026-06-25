import random
import aiohttp
from typing import List, Dict, Optional

class UserPreferences:
    def __init__(self, categories=None, brands=None, price_min=0, price_max=10000, preferred_services=None):
        self.categories = categories or []
        self.brands = brands or []
        self.price_min = price_min
        self.price_max = price_max
        self.preferred_services = preferred_services or []

class MarketSearch:
    def __init__(self, config):
        self.config = config
        self.max_items = config.get("market", {}).get("max_items", 20)

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()

    async def search(self, query: str, category: str = None) -> List[Dict]:
        # Демо-генерация товаров
        products = []
        for i in range(1, self.max_items + 1):
            cat = category or random.choice(["electronics", "books", "clothing", "home"])
            products.append({
                "id": i,
                "title": f"Product {i} in {cat}",
                "price": round(random.uniform(5, 1000), 2),
                "category": cat,
                "description": f"Description of product {i}"
            })
        return products

    async def search_services(self, query: str, preferences: Optional[UserPreferences] = None) -> List[Dict]:
        services = [
            {"id": i, "title": f"Service {i}", "price": round(random.uniform(10, 200), 2),
             "category": random.choice(["cleaning", "repair", "delivery", "consulting"]),
             "description": f"Description of service {i}"}
            for i in range(1, 10)
        ]
        if preferences:
            if preferences.categories:
                services = [s for s in services if s["category"] in preferences.categories]
            services = [s for s in services if preferences.price_min <= s["price"] <= preferences.price_max]
        return services[:self.max_items]
