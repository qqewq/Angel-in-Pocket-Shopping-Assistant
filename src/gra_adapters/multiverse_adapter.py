class MultiverseAdapter:
    def __init__(self, config):
        self.config = config

    def predict(self, state, horizon=7):
        return [{"state": state, "probability": 1.0 / (i+1)} for i in range(horizon)]
