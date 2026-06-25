import json
from typing import Dict, Any, List, Optional
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

class UserPreferences:
    def __init__(self, categories=None, brands=None, price_min=0, price_max=10000, preferred_services=None):
        self.categories = categories or []
        self.brands = brands or []
        self.price_min = price_min
        self.price_max = price_max
        self.preferred_services = preferred_services or []

    def to_dict(self):
        return {
            "categories": self.categories,
            "brands": self.brands,
            "price_min": self.price_min,
            "price_max": self.price_max,
            "preferred_services": self.preferred_services
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            categories=data.get("categories", []),
            brands=data.get("brands", []),
            price_min=data.get("price_min", 0),
            price_max=data.get("price_max", 10000),
            preferred_services=data.get("preferred_services", [])
        )

class UserManager:
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.user_data_path = Path("data/users.json")
        self.users = self._load_users()

    def _load_users(self) -> Dict:
        if self.user_data_path.exists():
            with open(self.user_data_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}

    def _save_users(self):
        self.user_data_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.user_data_path, 'w', encoding='utf-8') as f:
            json.dump(self.users, f, indent=2, ensure_ascii=False)

    def get_user(self, user_id: str) -> Optional[Dict]:
        return self.users.get(user_id)

    def create_user(self, user_id: str, preferences: UserPreferences) -> Dict:
        user = {
            "id": user_id,
            "preferences": preferences.to_dict(),
            "subscription": "free",
            "payment_methods": []
        }
        self.users[user_id] = user
        self._save_users()
        return user

    def update_preferences(self, user_id: str, preferences: UserPreferences):
        if user_id in self.users:
            self.users[user_id]["preferences"] = preferences.to_dict()
            self._save_users()

    def get_preferences(self, user_id: str) -> Optional[UserPreferences]:
        user = self.get_user(user_id)
        if user and "preferences" in user:
            return UserPreferences.from_dict(user["preferences"])
        return None
