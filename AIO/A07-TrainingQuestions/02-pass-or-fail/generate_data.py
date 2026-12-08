"""Teacher-only: regenerate the made-up data for Problem 2 (pass or fail).

hours ~ Uniform(0, 10), course ~ {A, B, C, D}
logit = 1.0 * (hours - 5) + offset[course],  offset = A:+3.0, B:+1.0, C:-1.0, D:-3.0
passed ~ Bernoulli(sigmoid(logit))

Writes train.json (400 rows, has passed), val_input.json (150 rows, no passed)
and val_answer.json (150 rows, passed only) next to this script.
"""
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
rng = np.random.default_rng(2027)
N = 550

hours = np.round(rng.uniform(0, 10, N), 2)
course = rng.choice(list("ABCD"), N)
offset = {"A": 3.0, "B": 1.0, "C": -1.0, "D": -3.0}
logit = 1.0 * (hours - 5) + np.array([offset[c] for c in course])
passed = (rng.random(N) < 1 / (1 + np.exp(-logit))).astype(int)

hours, course, passed = hours.tolist(), course.tolist(), passed.tolist()


def dump(name, obj):
    (HERE / name).write_text(json.dumps(obj, separators=(",", ":")))


dump("train.json", {"hours": hours[:400], "course": course[:400], "passed": passed[:400]})
dump("val_input.json", {"hours": hours[400:], "course": course[400:]})
dump("val_answer.json", {"passed": passed[400:]})
