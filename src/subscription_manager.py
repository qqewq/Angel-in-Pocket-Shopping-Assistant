from typing import Dict, Any, List

class SubscriptionManager:
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.plans = config.get("subscription", {}).get("plans", {})

    def get_plan(self, plan_name: str) -> Dict:
        return self.plans.get(plan_name, {})

    def get_all_plans(self) -> List[Dict]:
        return [{"name": k, **v} for k, v in self.plans.items()]

    def has_feature(self, plan_name: str, feature: str) -> bool:
        plan = self.get_plan(plan_name)
        features = plan.get("features", [])
        if "all" in features:
            return True
        return feature in features

    def get_price(self, plan_name: str) -> float:
        plan = self.get_plan(plan_name)
        return plan.get("price", 0.0)
