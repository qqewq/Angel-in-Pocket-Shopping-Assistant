from .gra_adapters import CoreAdapter, MultiverseAdapter, RankAdapter

class GRAIntegrator:
    def __init__(self, config):
        self.config = config
        self.core = CoreAdapter(config)
        self.multiverse = MultiverseAdapter(config)
        self.ranker = RankAdapter(config)

    def build_state(self, data):
        return self.core.build_state(data)

    def predict_futures(self, state):
        horizon = self.config.get("gra", {}).get("prediction_horizon", 7)
        trajectories = self.multiverse.predict(state, horizon=horizon)
        ranked = self.ranker.rank(trajectories)
        weights = [t.get("probability", 0) for t in ranked]
        return ranked, weights
