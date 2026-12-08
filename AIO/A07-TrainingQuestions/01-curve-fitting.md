# Problem 1: Predict y from a Single Value x (20 points)
*AIO / A07-TrainingQuestions*

A sensor reports one number $x$ and we want to predict a measured quantity $y$. The relationship is unknown and the readings are noisy. Train a regression model on the provided data and submit a `predict` function that the grader runs on hidden test data.

## Data

`train.json` holds 300 rows as a dictionary of two lists:

```json
{"x": [-1.2345, 2.0817, ...], "y": [0.4410, 5.9022, ...]}
```

| Key | Meaning |
|---|---|
| `x` | The input, a real number between $-3$ and $3$ |
| `y` | The target, a real number (noisy) |

The hidden test file has the same format **without** `y`.

## What to submit

A zip named `TestID_LastName_FirstName.zip` containing:

1. `submission.py` with a function `predict(test_path)` that reads the JSON at `test_path` and returns one prediction per row, in order.
2. Every file `predict` loads, e.g. `model.joblib`.
3. `LastName_FirstName_SchoolName.md`: one or two sentences describing your model.

## Scoring

Mean squared error (MSE) on the hidden test set:

$$
\text{points} = 20 \times \operatorname{clip}\!\left(\frac{4.0 - \text{MSE}}{4.0 - 0.1},\ 0,\ 1\right)
$$

MSE $\ge 4.0$ (about what predicting one constant for every row gets) scores 0. MSE $\le 0.1$ scores full marks. A submission that crashes scores 0.

## Exam strategy

1. **Time is very tight: make the minimum version first, and make it runnable, so you get some points at least.** ML grading is right or wrong at the level of "does `predict` run and return numbers". A plain `LinearRegression` on raw `x` is ten lines and is worth about 13 of the 20 points here. A clever model that crashes is worth 0. **A bad result is better than nothing.** Submit the minimum version, then improve it.
2. **Time is very tight: do not bother to split off a test set, or to wrap things systematically into K-fold.** The simplest stability check is to manually change the seed of the train/validation split (`SEED = 0`, then `1`, `2`, `3`), rerun, and eyeball the validation metric. If it barely moves, trust it. If it jumps around, the difference between two plans may be just luck.

What that eyeballing looks like on this data (validation MSE, one column per seed):

| Model | SEED 0 | SEED 1 | SEED 2 | SEED 3 |
|---|---|---|---|---|
| Linear (minimum) | 1.44 | 1.96 | 1.85 | 1.74 |
| Polynomial degree 3 | 0.47 | 0.42 | 0.48 | 0.41 |
| Polynomial degree 7 | 0.10 | 0.12 | 0.11 | 0.09 |

One seed alone would say "linear gets 1.44"; four seeds say "somewhere between 1.4 and 2.0". Degree 7 beats degree 3 on **every** seed, so that choice is safe.

## Two solutions

**Solution 1, Minimum.** No feature engineering at all: DataFrame → NumPy → `LinearRegression`. Refit on all 300 rows, dump `model.joblib`.

**Solution 2, Polynomial pipeline.** Change **one line**, the model:

```python
model = make_pipeline(
    PolynomialFeatures(degree=7, include_bias=False),
    StandardScaler(),
    LinearRegression(),
)
```

Everything else, including `submission.py`, stays the same. The pipeline is a single object, so `joblib.dump(model, ...)` saves the polynomial expansion and the fitted scaler **together with** the regression. Inference still only loads `model.joblib` and calls `model.predict(x)`, with no separate scaler file to forget.

| Solution | Self-check MSE | Points |
|---|---|---|
| Minimum (linear) | 1.50 | 12.8 / 20 |
| Polynomial, degree 7 | 0.10 | 20.0 / 20 |

## Practice files

All in [01-curve-fitting/](./01-curve-fitting/). Open the notebooks in Colab; each Training notebook has a **Get the data** cell that writes `train.json`.

- [Starter code](./01-curve-fitting/Starter%20code/): `Training.ipynb` and `Inference.ipynb` with TODOs
- [Solution Minimum](./01-curve-fitting/Solution%20Minimum/): plain linear regression
- [Solution Polynomial](./01-curve-fitting/Solution%20Polynomial/): `PolynomialFeatures` pipeline
- [Self-check.ipynb](./01-curve-fitting/Self-check.ipynb): run in a fresh session, upload your zip, get MSE and points on 100 validation rows
- `generate_data.py` (teacher only) regenerates the made-up data: $y = x + 0.4x^2 + \sin(2x) + \varepsilon$, $\varepsilon \sim N(0, 0.3^2)$. Don't show this to students before they try.
