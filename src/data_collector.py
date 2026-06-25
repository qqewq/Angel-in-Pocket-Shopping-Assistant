import csv
import os
from pathlib import Path

class DataCollector:
    def __init__(self, config):
        self.config = config
        self.path = Path(config.get("data", {}).get("user_history_path", "data/user_history.csv"))
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            with open(self.path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(["id", "category", "price", "date"])
                writer.writerow([1, "electronics", 299.99, "2026-01-01"])
                writer.writerow([2, "books", 15.50, "2026-01-05"])

    def load_user_data(self):
        data = {"purchases": []}
        if self.path.exists():
            with open(self.path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    data["purchases"].append({
                        "id": row.get("id"),
                        "category": row.get("category"),
                        "price": float(row.get("price", 0)),
                        "date": row.get("date")
                    })
        return data
