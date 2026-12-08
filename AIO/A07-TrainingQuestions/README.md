# A07 - Training Questions
*AIO / A07-TrainingQuestions*

Practice trained-model problems in the USAAIO format ([A01](../A01-TrainingQuestionFormat/README.md)): train in `Training.ipynb`, write `predict(test_path)` in `submission.py`, zip, and self-check. Each problem has a minimum solution first, then an improved one.

## Files

- [01-curve-fitting.md](./01-curve-fitting.md): Problem 1, Predict y from a Single Value x (20 points), with the exam strategy section
- [01-curve-fitting/](./01-curve-fitting/): starter code, `Solution Minimum` (linear regression), `Solution Polynomial` (`PolynomialFeatures` pipeline), `Self-check.ipynb` and made-up data
- [02-pass-or-fail.md](./02-pass-or-fail.md): Problem 2, Predict Pass or Fail from Hours and Course (20 points), logistic regression with a numeric and a letter column
- [02-pass-or-fail/](./02-pass-or-fail/): starter code, `Solution ColumnTransformer` (encoder inside the pipeline), `Solution Manual` (A01-style `training` flag, `onehot.joblib` + `model.joblib`), `Self-check.ipynb` and made-up data
