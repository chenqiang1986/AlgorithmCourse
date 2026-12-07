# Problem 5: Weighted Moving Average (20 points)
*AIO / A04-TorchNodeQuestions*

Workflow: open [05-weighted-moving-average/Starter code.ipynb](./05-weighted-moving-average/Starter%20code.ipynb) in Colab, write `problem5_submission.py`, zip and download it, then upload the zip to [05-weighted-moving-average/Self-check.ipynb](./05-weighted-moving-average/Self-check.ipynb) in a fresh session.

---

A sensor produces a sequence of readings. To smooth it, each window of $K$ consecutive readings is replaced by its weighted average. Build a neural network that does this with the weights given by the caller. **No training is allowed.**

For weights $w_0, \dots, w_{K-1}$ and a sequence $x_0, \dots, x_{L-1}$:

$$y_i = \frac{\sum_{k=0}^{K-1} w_k \, x_{i+k}}{\sum_{k=0}^{K-1} w_k}, \qquad i = 0, \dots, L-K.$$

$w_0$ multiplies the **oldest** (leftmost) reading in the window. Only full windows count, so there is no padding.

## Required class

```python
class WeightedMovingAverageModel(nn.Module):
    def __init__(self, weights):
        super().__init__()
        # Your code

    def forward(self, signals):
        # Your code
        return averages
```

- `weights`: `torch.float32` tensor `(K,)`, nonnegative, with a positive sum. The sum is not necessarily 1. Do not modify it.
- `signals`: `torch.float32` tensor `(B, L)` with $L \ge K$.
- `averages`: `torch.float32` tensor `(B, L-K+1)`.
- The same model instance must work for successive calls with different B and L.

## Example

```python
model = WeightedMovingAverageModel(torch.tensor([1.0, 2.0, 1.0]))
signals = torch.tensor([
    [4.0, 8.0, 0.0, 4.0, 12.0],
    [1.0, 1.0, 1.0, 1.0, 1.0],
])
model(signals)
# Expected: tensor([[5., 3., 5.],
#                   [1., 1., 1.]])
```

The first value is $(1 \cdot 4 + 2 \cdot 8 + 1 \cdot 0) / 4 = 5$.

## Restrictions

Only `import torch` and `import torch.nn as nn`. Allowed layers (need not use all): `nn.Conv1d`, `nn.Linear`, `nn.ReLU`, `nn.Sigmoid`, `nn.Tanh`, `nn.Flatten`, `nn.Identity`, `nn.Sequential`.

In `forward`, outside layers you may only change dtype or shape (reshape, unsqueeze, squeeze). No arithmetic, indexing, slicing, loops or branches on the signals. The constructor may compute with `weights`; parameters must stay unchanged during inference. Do not train, use an optimizer, load external files, or access network.

**Constraints:** $1 \le B \le 64$; $1 \le K \le 16$; $K \le L \le 128$; $|x_i| \le 100$; $0 \le w_k \le 10$; absolute error up to $10^{-3}$; 1 second per model instantiation, 1 second per forward call; CPU.

## Submission

Submit `problem5_submission.py`, containing the class and the permitted imports.

<details>
<summary>Solution</summary>

Each output is a dot product between the window and fixed numbers:

$$y_i = \sum_{k=0}^{K-1} \frac{w_k}{\sum_j w_j}\, x_{i+k}.$$

That is exactly what `nn.Conv1d` computes with `kernel_size=K`, no padding and no bias.

- **Divide in the constructor.** `forward` allows no arithmetic, so the normalized weights become the kernel.
- **Do not flip the weights.** `Conv1d` multiplies `weight[k]` by `x[i+k]`. (NumPy's `np.convolve` does flip.)
- **`squeeze(1)`, not `squeeze()`.** The latter also removes the batch dimension when $B = 1$.

```python
import torch
import torch.nn as nn


class WeightedMovingAverageModel(nn.Module):
    def __init__(self, weights):
        super().__init__()
        K = weights.shape[0]
        self.conv = nn.Conv1d(1, 1, kernel_size=K, bias=False)
        with torch.no_grad():
            self.conv.weight.copy_((weights / weights.sum()).reshape(1, 1, K))

    def forward(self, signals):
        x = signals.unsqueeze(1)             # (B, 1, L)
        return self.conv(x).squeeze(1)       # (B, L-K+1)
```

</details>
