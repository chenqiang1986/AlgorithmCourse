# A04 Practice Set: Torch Node and Gradient Check

One question, 4 points. Implement everything in a single file `submission.py`. Only `torch` is allowed.

Workflow: open [01-torch-node-questions/Starter code.ipynb](./01-torch-node-questions/Starter%20code.ipynb) in Colab, write `submission.py`, zip and download it, then upload the zip to [01-torch-node-questions/Self-check.ipynb](./01-torch-node-questions/Self-check.ipynb) in a fresh session.

---

### Problem: `LinearTanhNode` and `check_gradient`

### The node: `LinearTanhNode`

Let the input $X$ be an $n \times d_{in}$ matrix (a batch of $n$ row vectors). The node has a weight matrix $W \in \mathbb{R}^{d_{in} \times d_{out}}$ and a bias vector $b \in \mathbb{R}^{d_{out}}$, and computes

$$Z = XW + \mathbf{1}b^\top, \qquad Y = \tanh(Z), \qquad Z, Y \in \mathbb{R}^{n \times d_{out}},$$

that is, $Z_{ik} = \sum_{j} X_{ij}W_{jk} + b_k$ and $Y_{ik} = \tanh(Z_{ik})$, applied elementwise, where

$$\tanh(z) = \frac{e^{z} - e^{-z}}{e^{z} + e^{-z}}.$$

Write `class LinearTanhNode(torch.nn.Module)` with:

1. `__init__(self, in_features, out_features)`: create two `torch.nn.Parameter`s, **both `torch.float64`**, with this exact deterministic initialization (no random numbers):
   - `self.W` has shape `(in_features, out_features)` and equals `torch.linspace(-1, 1, in_features * out_features, dtype=torch.float64).reshape(in_features, out_features)`
   - `self.b` has shape `(out_features,)` and equals `torch.linspace(-0.5, 0.5, out_features, dtype=torch.float64)`
2. `forward(self, x)`: return $Y$ as defined above. `x` is an $n \times d_{in}$ `float64` tensor.
3. `manual_grad(self, x, grad_out)`: let $G = \partial L / \partial Y$ (`grad_out`, shape $n \times d_{out}$) be the gradient flowing in from some downstream loss $L$. Return the tuple `(dW, db)` $= (\partial L/\partial W,\ \partial L/\partial b)$, computed **from the math formula** you derive with the chain rule. You must **not** call `.backward()`, `torch.autograd.grad` or anything from `torch.autograd` inside this method. Do not modify `self.W`, `self.b` or `x`.

### The checker: `check_gradient(node, x, grad_out, tol=1e-8)`

A standalone function (not a method) that does, in this order:

1. **Autograd gradient.** Clear any old gradients on the node's parameters, run `node(x)`, call `.backward(grad_out)` on the output, and keep copies of the resulting `node.W.grad` and `node.b.grad`.
2. **Your gradient.** Call `node.manual_grad(x, grad_out)` to get `(dW, db)`.
3. **Compare.** Compute the largest absolute difference between the two gradients of $W$ and between the two gradients of $b$. Return Python `True` if **both** are smaller than `tol`, otherwise `False`.

It must work for **any** node that has attributes `W`, `b` and the methods `forward` / `manual_grad` (the grader will pass in a deliberately broken node and expects `False`), and calling it twice in a row must give the same answer (gradients must not accumulate across calls).

<details>
<summary>Solution</summary>

**Step 1: chain rule with full indices.** Let $G_{ik} = \partial L/\partial Y_{ik}$. Since $Y_{ik} = \tanh(Z_{ik})$ and $\tanh'(z) = 1 - \tanh^2(z)$,

$$\frac{\partial L}{\partial Z_{ik}} = G_{ik}\,\bigl(1 - Y_{ik}^2\bigr) =: D_{ik}.$$

Each weight $W_{jk}$ touches column $k$ of $Z$ in every row $i$ through $Z_{ik} = \sum_j X_{ij}W_{jk} + b_k$, so $\partial Z_{ik}/\partial W_{jk} = X_{ij}$ and $\partial Z_{ik}/\partial b_k = 1$. Summing over the batch index $i$:

$$\frac{\partial L}{\partial W_{jk}} = \sum_{i=1}^{n} X_{ij}\,D_{ik}, \qquad \frac{\partial L}{\partial b_k} = \sum_{i=1}^{n} D_{ik}.$$

**Step 2: to PyTorch.** $\partial L/\partial W_{jk}$ sums over $i$ the product $X_{ij}D_{ik}$, which is exactly the matrix product $X^\top D$ (shape $d_{in}\times d_{out}$). The bias gradient sums $D$ over the rows: `D.sum(dim=0)`. Recompute $Y$ inside `manual_grad` from `x` (do not rely on a cached forward).

```python
import torch

class LinearTanhNode(torch.nn.Module):
    def __init__(self, in_features, out_features):
        super().__init__()
        self.W = torch.nn.Parameter(torch.linspace(-1, 1, in_features * out_features, dtype=torch.float64).reshape(in_features, out_features))
        self.b = torch.nn.Parameter(torch.linspace(-0.5, 0.5, out_features, dtype=torch.float64))

    def forward(self, x):
        return torch.tanh(x @ self.W + self.b)            # Y_ik = tanh(sum_j X_ij W_jk + b_k)

    def manual_grad(self, x, grad_out):
        with torch.no_grad():
            Y = torch.tanh(x @ self.W + self.b)           # recompute Y from x
            D = grad_out * (1 - Y ** 2)                   # D_ik = G_ik (1 - Y_ik^2)
            dW = x.T @ D                                  # dW_jk = sum_i X_ij D_ik
            db = D.sum(dim=0)                             # db_k  = sum_i D_ik
        return dW, db

def check_gradient(node, x, grad_out, tol=1e-8):
    node.zero_grad()                                      # 1. autograd gradient (no accumulation across calls)
    node(x).backward(grad_out)
    gW, gb = node.W.grad.clone(), node.b.grad.clone()
    dW, db = node.manual_grad(x, grad_out)                # 2. our own formula
    diff = max((gW - dW).abs().max().item(), (gb - db).abs().max().item())   # 3. largest absolute difference
    return bool(diff < tol)
```

</details>
