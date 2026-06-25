class RankAdapter:
    def __init__(self, config):
        self.config = config

    def rank(self, trajectories):
        return sorted(trajectories, key=lambda x: x.get("probability", 0), reverse=True)
