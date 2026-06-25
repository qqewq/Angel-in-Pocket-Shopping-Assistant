import pytest
from src.gra_integrator import GRAIntegrator

@pytest.fixture
def config():
    return {
        "gra": {
            "hierarchy_levels": 3,
            "prediction_horizon": 7,
            "top_n": 5
        }
    }

def test_build_state(config):
    gra = GRAIntegrator(config)
    state = gra.build_state({"test": "data"})
    assert state["level"] == 0

def test_predict_futures(config):
    gra = GRAIntegrator(config)
    state = gra.build_state({"test": "data"})
    trajectories, weights = gra.predict_futures(state)
    assert len(trajectories) == 7
    assert len(weights) == 7
    assert sum(weights) > 0
