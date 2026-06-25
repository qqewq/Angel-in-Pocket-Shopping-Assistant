from .gra_adapters import SwarmAdapter

class PriceMinimizer:
    def __init__(self, config):
        self.config = config
        self.swarm = SwarmAdapter(config)

    def optimize(self, items):
        return self.swarm.optimize(items)
