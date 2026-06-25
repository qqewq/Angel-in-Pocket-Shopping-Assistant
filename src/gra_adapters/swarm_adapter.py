import random

class SwarmAdapter:
    def __init__(self, config):
        self.config = config

    def optimize(self, items):
        return sorted(items, key=lambda x: x.get("price", float('inf')))
