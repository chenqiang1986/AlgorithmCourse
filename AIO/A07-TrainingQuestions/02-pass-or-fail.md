# Problem 2: Predict Pass or Fail from Hours and Course (20 points)
*AIO / A07-TrainingQuestions*

A school wants to predict whether a student passes a course exam from two facts: how many hours the student studied and which course it is. Train a classifier on the provided data and submit a `predict` function that the grader runs on hidden test data.

## Data

`train.json` holds 400 rows as a dictionary of three lists:

```json
{"hours": [3.27, 8.91, ...], "course": ["C", "A", ...], "passed": [0, 1, ...]}
```

| Key | Meaning |
|---|---|
| `hours` | Hours studied, a real number between $0$ and $10$ |
| `course` | Course code, one letter: `A`, `B`, `C` or `D` |
| `passed` | Target: `1` passed, `0` failed |

The hidden test file has the same format **without** `passed`.

## What to submit

A zip named `TestID_LastName_FirstName.zip` containing:

1. `submission.py` with a function `predict(test_path)` that reads the JSON at `test_path` and returns one `0`/`1` prediction per row, in order.
2. **Every** file `predict` loads (`model.joblib`, and any encoder checkpoint).
3. `LastName_FirstName_SchoolName.md`: one or two sentences describing your model.

## Scoring

Accuracy on the hidden test set:

$$
\text{points} = 20 \times \operatorname{clip}\!\left(\frac{\text{accuracy} - 0.6}{0.85 - 0.6},\ 0,\ 1\right)
$$

Accuracy $\le 0.6$ (about what "predict everyone fails" gets) scores 0. Accuracy $\ge 0.85$ scores full marks. A submission that crashes scores 0.

## Exam strategy

The same two rules as [Problem 1](./01-curve-fitting.md#exam-strategy): **make the minimum version runnable first**, and **check stability by changing `SEED` by hand** instead of building a test split or K-fold.

What is new here: **even the minimum version needs feature engineering.** `LogisticRegression` only accepts numbers, so `fit` crashes on the letter `"C"`. The minimum version is therefore "one-hot encode `course`, pass `hours` through, `LogisticRegression`". Dropping `course` would run, but it throws away useful information:

| Features | SEED 0 | SEED 1 | SEED 2 | SEED 3 |
|---|---|---|---|---|
| `hours` only | 0.75 | 0.73 | 0.73 | 0.84 |
| `hours` + one-hot `course` | 0.81 | 0.81 | 0.85 | 0.88 |

(Validation accuracy, one column per seed.)

## Two solutions

Both give the same model and the same score; they differ in how the one-hot encoder is stored.

**Recommended: Solution 1.** Once you can look up an API with `dir` and `help`, `ColumnTransformer` is the simpler route: no hand-written functions to copy into `submission.py`, and only one checkpoint to download, so there is no `onehot.joblib` to forget. The skill to practice is the **lookup**, not memorizing the syntax. Solution 2 is the backup if the lookup fails in the exam, and it shows what the pipeline does for you.

**Solution 1, `ColumnTransformer` (recommended).** The encoder lives **inside** the model:

```python
preprocess = make_column_transformer(
    (OneHotEncoder(handle_unknown="ignore"), ["course"]),
    remainder="passthrough",
)
model = make_pipeline(preprocess, LogisticRegression())
model.fit(x_train, y_train)   # a DataFrame: columns are picked by name
```

One file, `model.joblib`, holds everything. `submission.py` loads it and calls `model.predict(df[["hours", "course"]])`.

> **Critical:** `ColumnTransformer` is not in the cheatsheet. You must be able to find it yourself: `dir(sklearn)` → `compose`, `dir(sklearn.compose)` → `make_column_transformer`, `help(make_column_transformer)` → copy the **Examples** section.

**Solution 2, manual feature engineering (the [A01](../A01-TrainingQuestionFormat/03-feature-engineering-scaler-and-onehot.md) way, backup).** Write `apply_onehot(x, column_names, training)` and `feature_eng(x, training)` yourself, then copy the same functions into `submission.py`.

> **Critical:**
> 1. **Fit on training data only** (`training=True`): fit the encoder, dump `onehot.joblib`.
> 2. **Validation and test data: load the checkpoint, then transform** (`training=False`). Never fit on them.
> 3. **Every feature engineering step writes its own `.joblib` file. Download each one**, upload each into `Inference.ipynb`, and put each in the zip. Here that is `onehot.joblib` **and** `model.joblib`.

| Solution | Files in the zip | Self-check accuracy | Points |
|---|---|---|---|
| `ColumnTransformer` | `submission.py`, `model.joblib`, `.md` | 0.873 | 20.0 / 20 |
| Manual | `submission.py`, `onehot.joblib`, `model.joblib`, `.md` | 0.873 | 20.0 / 20 |

## Practice files

All in [02-pass-or-fail/](./02-pass-or-fail/). Open the notebooks in Colab; each Training notebook has a **Get the data** cell that writes `train.json`.

- [Starter code](./02-pass-or-fail/Starter%20code/): `Training.ipynb` and `Inference.ipynb` with TODOs
- [Solution ColumnTransformer](./02-pass-or-fail/Solution%20ColumnTransformer/): pipeline with `make_column_transformer`, plus a `dir` / `help` lookup cell
- [Solution Manual](./02-pass-or-fail/Solution%20Manual/): hand-written `apply_onehot` with the `training` flag, two checkpoints
- [Self-check.ipynb](./02-pass-or-fail/Self-check.ipynb): run in a fresh session, upload your zip, get accuracy and points on 150 validation rows
- `generate_data.py` (teacher only) regenerates the made-up data: $\text{logit} = (\text{hours} - 5) + \text{offset}[\text{course}]$ with offsets $A{:}\,{+3}$, $B{:}\,{+1}$, $C{:}\,{-1}$, $D{:}\,{-3}$. Don't show this to students before they try.
