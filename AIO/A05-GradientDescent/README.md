# A05 - Gradient Descent
*AIO / A05-GradientDescent*

A practice set with one question. Write a `LogisticRegressionGD` class that trains L2-regularized logistic regression with plain full-batch gradient descent. Everything is deterministic: the starting weights, learning rate, number of steps and $\lambda$ are all passed to `__init__`. So `fit` must reproduce the reference trajectory number by number.

## Practice 1: regularized logistic regression

[01-gradient-descent-questions.md](./01-gradient-descent-questions.md): implement `__init__`, `predict_proba`, `fit` and `predict`. The gradient is $\nabla_w J = \frac{1}{n}X^\top(p - y) + \lambda w$ and $\partial J/\partial b = \frac{1}{n}\sum_i (p_i - y_i)$. The bias is not regularized. `fit` resets to the starting point, records the cost **before** each update in `loss_history`, and updates $w$ and $b$ simultaneously.

## Files

- [01-gradient-descent-questions.md](./01-gradient-descent-questions.md): the problem statement, with a collapsed solution and common mistakes
- [01-gradient-descent-questions/](./01-gradient-descent-questions/): the notebooks to upload to Colab
  - `Starter code.ipynb`: the statement, a scratch area, the `%%writefile submission.py` stub, and the zip + download cells
  - `Self-check.ipynb`: upload your zip, unzip it, `import submission`, run 5 tests and print the score
  - `Solution/Solution.ipynb`: the worked solution, with the gradient derivation and a check against the Sample

## Workflow

The same as A03 and A04:

1. Experiment in the Starter notebook.
2. Write `submission.py`. It must be self-contained and use `numpy` only.
3. Zip it and download the zip.
4. Run Self-check in a fresh Colab session and read every FAIL message.

## What this teaches

| Skill | Where |
|---|---|
| Deterministic setup (starting weights passed in) so the tests are reproducible | `__init__` |
| Copying input arrays so the caller's `w_init` is never changed | `__init__`, `fit` |
| Deriving $\partial \ell / \partial z = p - y$ with the chain rule, then the matrix form $X^\top r / n$ | `fit` |
| L2 regularization on $w$ only, not on $b$ | `fit` |
| The gradient-descent loop: reset, record the cost, simultaneous update | `fit` |
| Probabilities vs. labels, and the $p \ge 0.5$ threshold | `predict_proba`, `predict` |
