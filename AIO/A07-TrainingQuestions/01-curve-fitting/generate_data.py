"""Teacher-only: regenerate the made-up data for Problem 1 (curve fitting).

y = x + 0.4 x^2 + sin(2 x) + noise,  x ~ Uniform(-3, 3),  noise ~ N(0, 0.3^2)

Writes train.json (300 rows, has y), val_input.json (100 rows, x only)
and val_answer.json (100 rows, y only) next to this script.
"""
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
rng = np.random.default_rng(2026)

x = rng.uniform(-3, 3, 400)
y = x + 0.4 * x**2 + np.sin(2 * x) + rng.normal(0, 0.3, 400)
x, y = np.round(x, 4).tolist(), np.round(y, 4).tolist()


def dump(name, obj):
    (HERE / name).write_text(json.dumps(obj, separators=(",", ":")))


dump("train.json", {"x": x[:300], "y": y[:300]})
dump("val_input.json", {"x": x[300:]})
dump("val_answer.json", {"y": y[300:]})
