# A04 - Torch Node Questions
*AIO / A04-TorchNodeQuestions*

A practice set with one question: write a small computation node (`LinearTanhNode`: $Y=\tanh(XW+b)$) as an `nn.Module` with a deterministic initialization, derive its weight gradient by hand with the chain rule, then write a standalone `check_gradient` that compares your formula against `backward()`.

## Practice 2: square matrix input

[02-torch-node-questions.md](./02-torch-node-questions.md) (notebooks in `02-torch-node-questions/`, same layout as practice 1): `QuadraticFormNode` computes $Y=W^\top X W$ with a square, non-symmetric $X$. The gradient is $XWG^\top + X^\top WG$ because $W$ appears twice; the self-check rejects the symmetric-only shortcut $2XWG$.

## Files (practice 1)

- [01-torch-node-questions.md](./01-torch-node-questions.md): the problem statement with a collapsed solution
- [01-torch-node-questions/](./01-torch-node-questions/): the notebooks to upload to Colab
  - `Starter code.ipynb`: statement, scratch area, `%%writefile submission.py` stub, zip + download cells
  - `Self-check.ipynb`: upload your zip, unzip, `import submission`, run 4 tests, print the score
  - `Solution/Solution.ipynb`: worked solution with the chain-rule derivation

## Workflow

Same as A03: experiment, write `submission.py` (self-contained), zip, run Self-check in a fresh Colab session and read every FAIL message.

## What this teaches

| Skill | Where |
|---|---|
| Deterministic initialization (`linspace`) so tests are reproducible | `__init__` |
| `nn.Parameter`, `float64`, `forward` | `__init__`, `forward` |
| Chain rule with full indices, then `X.T @ D` and `sum(dim=0)` | `manual_grad` |
| Gradient checking: autograd vs formula, `zero_grad`, `.clone()`, tolerance | `check_gradient` |
