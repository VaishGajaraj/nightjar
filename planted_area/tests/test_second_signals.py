"""Made-up pictures and made-up changes."""

import importlib.util
from pathlib import Path

import numpy as np

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "second_signals.py"
spec = importlib.util.spec_from_file_location("second_signals", SCRIPT)
signals = importlib.util.module_from_spec(spec)
spec.loader.exec_module(signals)


def test_greenness_needs_three_clear_days_and_takes_the_middle_one():
    red, nir = np.full((4, 1, 2), 100.0), np.array([[[300, 300]], [[100, 300]], [[900, 300]], [[5000, 300]]], float)
    mask = np.array([[[4, 4]], [[5, 4]], [[4, 9]], [[8, 8]]])
    out = signals.middle_greenness(red, nir, mask)
    assert abs(out[0, 0] - 0.5) < 1e-6 and np.isnan(out[0, 1])


def made_up(rain_follows):
    return [{"radar_fields": 1, "green_fields": 1, "green_other": 1, "fao": 1,
             **{f"rain_{k}": 1 if i < rain_follows else -1 for k in ("persiann", "cmorph", "chirps")}} for i in range(10)]


def test_the_verdict_follows_the_rule_written_first():
    assert signals.score(made_up(8))["weather_reading"] == "holds"
    assert signals.score(made_up(7))["weather_reading"] == "mixed"
    assert signals.score(made_up(5))["weather_reading"] == "in doubt"


def test_the_score_can_be_saved():
    import json

    assert json.loads(json.dumps(signals.score(made_up(8))))["changes"] == 10
