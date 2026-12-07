# A04 - Torch Node Questions
*AIO / A04-TorchNodeQuestions*

Practice problems on `nn.Module`. Practice 1: write a small computation node (`LinearTanhNode`: $Y=\tanh(XW+b)$) as an `nn.Module` with a deterministic initialization, derive its weight gradient by hand with the chain rule, then write a standalone `check_gradient` that compares your formula against `backward()`.

## Practice 2: square matrix input

[02-torch-node-questions.md](./02-torch-node-questions.md) (notebooks in `02-torch-node-questions/`, same layout as practice 1): `QuadraticFormNode` computes $Y=W^\top X W$ with a square, non-symmetric $X$. The gradient is $XWG^\top + X^\top WG$ because $W$ appears twice; the self-check rejects the symmetric-only shortcut $2XWG$.

## Practice 3: batch ReLU + softmax

[03-torch-node-questions.md](./03-torch-node-questions.md) (notebooks in `03-torch-node-questions/`, same layout): `ReluSoftmaxNode` computes $Y=\text{Softmax}(\text{ReLU}(XW+b))$ row by row, with two parameters. Backprop goes through three stages: softmax gives $D^Z = Y\odot(G - \text{rowsum}(G\odot Y))$, ReLU masks with $\mathbf{1}\{P>0\}$, and the linear part gives $dW = X^\top D^P$ and $db = \sum_i D^P_{i\cdot}$. The checker must compare **both** gradients. The self-check rejects the common wrong softmax rule $G - Y\,\text{rowsum}(G)$ and a missing ReLU mask.

## Practice 4: count the segments

[04-count-the-segments.md](./04-count-the-segments.md) (notebooks in `04-count-the-segments/`: `Starter code.ipynb`, `Self-check.ipynb` and `Solution/Solution.ipynb`): build `SegmentCountModel`, a network with hand-set weights and no training that counts the runs of 1s in a binary image. 20 points. The submission file is `problem4_submission.py`, and the self-check also checks the layer and operation restrictions.

## Practice 5: weighted moving average

[05-weighted-moving-average.md](./05-weighted-moving-average.md) (notebooks in `05-weighted-moving-average/`, same layout as practice 4): build `WeightedMovingAverageModel`, whose `Conv1d` kernel is set from weights given by the caller. 20 points. The submission file is `problem5_submission.py`.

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
