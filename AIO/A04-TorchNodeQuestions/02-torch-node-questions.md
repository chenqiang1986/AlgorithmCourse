# A04 Practice Set 2: Square Matrix Input and `W^T X W`

One question, 4 points. Implement everything in a single file `submission.py`. Only `torch` is allowed.

Workflow: open [02-torch-node-questions/Starter code.ipynb](./02-torch-node-questions/Starter%20code.ipynb) in Colab, write `submission.py`, zip and download it, then upload the zip to [02-torch-node-questions/Self-check.ipynb](./02-torch-node-questions/Self-check.ipynb) in a fresh session.

---

### Problem: `QuadraticFormNode` and `check_gradient`

Implement a single computation **node** in PyTorch, together with a tool that verifies its hand-derived gradient. Everything lives in one file `submission.py`. Only `torch` is allowed.

### The node: `QuadraticFormNode`

Let the input $X$ be a **square** $n \times n$ matrix (not necessarily symmetric). The node has one weight matrix $W \in \mathbb{R}^{n \times k}$ and computes

$$Y = W^\top X W, \qquad Y \in \mathbb{R}^{k \times k},$$

that is, $Y_{ab} = \sum_{i}\sum_{j} W_{ia}\,X_{ij}\,W_{jb}$.

Write `class QuadraticFormNode(torch.nn.Module)` with:

1. `__init__(self, n, k)`: create one `torch.nn.Parameter` `self.W`, **`torch.float64`**, of shape `(n, k)`, with this exact deterministic initialization (no random numbers):
   - `self.W` equals `torch.linspace(-1, 1, n * k, dtype=torch.float64).reshape(n, k)`
2. `forward(self, x)`: return $Y = W^\top X W$. `x` is an $n \times n$ `float64` tensor.
3. `manual_grad(self, x, grad_out)`: let $G = \partial L / \partial Y$ (`grad_out`, shape $k \times k$, **not necessarily symmetric**) be the gradient flowing in from some downstream loss $L$. Return the tensor `dW` $= \partial L/\partial W$ (shape $n \times k$), computed **from the math formula** you derive. You must **not** call `.backward()`, `torch.autograd.grad` or anything from `torch.autograd` inside this method. Do not modify `self.W` or `x`.

### The checker: `check_gradient(node, x, grad_out, tol=1e-8)`

A standalone function (not a method) that does, in this order:

1. **Autograd gradient.** Clear any old gradient on the node's parameter, run `node(x)`, call `.backward(grad_out)` on the output, and keep a copy of the resulting `node.W.grad`.
2. **Your gradient.** Call `node.manual_grad(x, grad_out)` to get `dW`.
3. **Compare.** Compute the largest absolute difference between the two gradients. Return Python `True` if it is smaller than `tol`, otherwise `False`.

It must work for **any** node that has the attribute `W` and the methods `forward` / `manual_grad` (the grader will pass in a deliberately broken node and expects `False`), and calling it twice in a row must give the same answer (gradients must not accumulate across calls).

<details>
<summary>Solution</summary>

Index convention: $i,j,c \in \{1..n\}$ run over rows/columns of $X$ and rows of $W$; $a,b,d \in \{1..k\}$ run over columns of $W$ and both axes of $Y$ and $G$. Free indices $(c,d)$ name the entry $W_{cd}$ we differentiate by.

**Step 0: the goal.** $L$ depends on $W$ only through $Y$, so the chain rule over every entry of $Y$ gives

$$\frac{\partial L}{\partial W_{cd}} = \sum_{a=1}^{k}\sum_{b=1}^{k} \frac{\partial L}{\partial Y_{ab}}\,\frac{\partial Y_{ab}}{\partial W_{cd}} = \sum_{a,b} G_{ab}\,\frac{\partial Y_{ab}}{\partial W_{cd}}.$$

It remains to compute $\partial Y_{ab}/\partial W_{cd}$.

**Step 1: plug in the expression for $Y$.** $X$ does not depend on $W$, and the derivative of a sum is the sum of derivatives:

$$\frac{\partial Y_{ab}}{\partial W_{cd}} = \frac{\partial}{\partial W_{cd}} \sum_{i,j} W_{ia}\,X_{ij}\,W_{jb} = \sum_{i,j} \frac{\partial}{\partial W_{cd}}\bigl(W_{ia}\,X_{ij}\,W_{jb}\bigr).$$

**Step 2: product rule.** Each term contains $W$ **twice** ($W_{ia}$ and $W_{jb}$), and $X_{ij}$ is a constant:

$$\frac{\partial}{\partial W_{cd}}\bigl(W_{ia}X_{ij}W_{jb}\bigr) = \frac{\partial W_{ia}}{\partial W_{cd}}\,X_{ij}\,W_{jb} \;+\; W_{ia}\,X_{ij}\,\frac{\partial W_{jb}}{\partial W_{cd}}.$$

**Step 3: the delta tensor.** Different entries of $W$ are independent variables, so $\partial W_{ia}/\partial W_{cd} = 1$ if $(i,a)=(c,d)$ and $0$ otherwise:

$$\frac{\partial W_{ia}}{\partial W_{cd}} = \delta_{ic}\,\delta_{ad}, \qquad \frac{\partial W_{jb}}{\partial W_{cd}} = \delta_{jc}\,\delta_{bd}.$$

Substituting into Steps 1 and 2:

$$\frac{\partial Y_{ab}}{\partial W_{cd}} = \sum_{i,j} \delta_{ic}\,\delta_{ad}\,X_{ij}\,W_{jb} \;+\; \sum_{i,j} W_{ia}\,X_{ij}\,\delta_{jc}\,\delta_{bd}.$$

**Step 4: sum over the delta to kill an index.** A sum against a Kronecker delta just sets the summed index equal to the other one: $\sum_i \delta_{ic}\,f_i = f_c$. In the first term, the sum over $i$ kills $\delta_{ic}$ (so $i \to c$); in the second term, the sum over $j$ kills $\delta_{jc}$ (so $j \to c$). The factors $\delta_{ad}$ and $\delta_{bd}$ do not involve the summed indices, so they stay:

$$\frac{\partial Y_{ab}}{\partial W_{cd}} = \delta_{ad} \sum_{j} X_{cj}\,W_{jb} \;+\; \delta_{bd} \sum_{i} W_{ia}\,X_{ic}.$$

**Step 5: contract with $G_{ab}$ and kill the remaining indices.** Plug back into Step 0:

$$\frac{\partial L}{\partial W_{cd}} = \sum_{a,b} G_{ab}\,\delta_{ad} \sum_{j} X_{cj}W_{jb} \;+\; \sum_{a,b} G_{ab}\,\delta_{bd} \sum_{i} W_{ia}X_{ic}.$$

In the first term the sum over $a$ kills $\delta_{ad}$ ($a \to d$); in the second term the sum over $b$ kills $\delta_{bd}$ ($b \to d$):

$$\boxed{\ \frac{\partial L}{\partial W_{cd}} = \sum_{b}\sum_{j} G_{db}\,X_{cj}\,W_{jb} \;+\; \sum_{a}\sum_{i} G_{ad}\,W_{ia}\,X_{ic}\ }$$

The first term is "$W$ as the left factor" (it sent $a \to d$) and the second is "$W$ as the right factor" (it sent $b \to d$).

**Step 6: to PyTorch.** Turn each index sum into a matrix product. A summed index must sit *next to* its partner (the inner dimension), so transpose where needed.

- First term: $\sum_{j,b} X_{cj}\,W_{jb}\,G_{db}$. The sum over $j$ chains $X$ and $W$. For $b$, $G_{db} = (G^\top)_{bd}$, so $\sum_{j,b} X_{cj}W_{jb}(G^\top)_{bd} = (X\,W\,G^\top)_{cd}$.
- Second term: $\sum_{i,a} W_{ia}\,X_{ic}\,G_{ad}$. Here $X_{ic} = (X^\top)_{ci}$ and $W_{ia}$ chain on $i$, then $G_{ad}$ on $a$: $\sum_{i,a} (X^\top)_{ci}\,W_{ia}\,G_{ad} = (X^\top\,W\,G)_{cd}$.

$$\frac{\partial L}{\partial W} = X W G^\top + X^\top W G, \qquad \text{shape } (n\times n)(n\times k)(k\times k) = n\times k \ \checkmark$$

**Sanity check.** If $X$ and $G$ are both symmetric the two terms are equal and the formula collapses to the familiar $2XWG$. It is **not** valid in general: the test uses non-symmetric $X$ and $G$ on purpose, so a "$2XWG$" answer must fail.

```python
import torch

class QuadraticFormNode(torch.nn.Module):
    def __init__(self, n, k):
        super().__init__()
        self.W = torch.nn.Parameter(torch.linspace(-1, 1, n * k, dtype=torch.float64).reshape(n, k))

    def forward(self, x):
        return self.W.T @ x @ self.W                      # Y_ab = sum_ij W_ia X_ij W_jb

    def manual_grad(self, x, grad_out):
        with torch.no_grad():
            return x @ self.W @ grad_out.T + x.T @ self.W @ grad_out   # X W G^T + X^T W G


def check_gradient(node, x, grad_out, tol=1e-8):
    node.zero_grad()                                      # 1. autograd gradient (no accumulation across calls)
    node(x).backward(grad_out)
    gW = node.W.grad.clone()
    dW = node.manual_grad(x, grad_out)                    # 2. our own formula
    diff = (gW - dW).abs().max().item()                   # 3. largest absolute difference
    return bool(diff < tol)
```

</details>
