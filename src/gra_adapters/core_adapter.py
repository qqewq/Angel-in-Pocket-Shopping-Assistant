class CoreAdapter:
    def __init__(self, config):
        self.config = config

    def build_state(self, data):
        return {"state": data, "level": 0}
