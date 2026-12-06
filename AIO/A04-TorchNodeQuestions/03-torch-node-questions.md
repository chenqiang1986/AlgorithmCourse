# A04 Practice Set 3: Batch ReLU + Softmax Node

One question, 4 points. Implement everything in a single file `submission.py`. Only `torch` is allowed.

Workflow: open [03-torch-node-questions/Starter code.ipynb](./03-torch-node-questions/Starter%20code.ipynb) in Colab, write `submission.py`, zip and download it, then upload the zip to [03-torch-node-questions/Self-check.ipynb](./03-torch-node-questions/Self-check.ipynb) in a fresh session.

---

### Problem: `ReluSoftmaxNode` and `check_gradient`

Implement a single computation **node** in PyTorch, together with a tool that verifies its hand-derived gradient. Everything lives in one file `submission.py`. Only `torch` is allowed.

### The node: `ReluSoftmaxNode`

Let the input $X$ be an $n \times d$ matrix (a batch of $n$ row vectors). The node has a weight matrix $W \in \mathbb{R}^{d \times k}$ and a bias vector $b \in \mathbb{R}^{k}$, and computes

$$P = XW + b, \qquad Z = \text{ReLU}(P), \qquad Y = \text{Softmax}(Z,\ \text{dim}=1), \qquad P, Z, Y \in \mathbb{R}^{n \times k},$$

that is, $P_{ia} = \sum_j X_{ij}W_{ja} + b_a$ (the bias is broadcast to every row), $Z_{ia} = \max(P_{ia}, 0)$, and each row of $Z$ goes through softmax independently: $Y_{ia} = \dfrac{e^{Z_{ia}}}{\sum_{c} e^{Z_{ic}}}$.

Write `class ReluSoftmaxNode(torch.nn.Module)` with:

1. `__init__(self, in_features, k)`: create two `torch.nn.Parameter`s `self.W` and `self.b`, **both `torch.float64`**, with this exact deterministic initialization (no random numbers):
   - `self.W` has shape `(in_features, k)` and equals `torch.linspace(-1, 1, in_features * k, dtype=torch.float64).reshape(in_features, k)`
   - `self.b` has shape `(k,)` and equals `torch.linspace(-0.5, 0.5, k, dtype=torch.float64)`
2. `forward(self, x)`: return $Y$ as defined above. `x` is an $n \times d$ `float64` tensor.
3. `manual_grad(self, x, grad_out)`: let $G = \partial L / \partial Y$ (`grad_out`, shape $n \times k$) be the gradient flowing in from some downstream loss $L$. Return the tuple `(dW, db)` $= (\partial L/\partial W,\ \partial L/\partial b)$, of shapes $d \times k$ and $(k,)$, computed **from the math formula** you derive with the chain rule. You must **not** call `.backward()`, `torch.autograd.grad` or anything from `torch.autograd` inside this method. Do not modify `self.W`, `self.b` or `x`. (Use the PyTorch convention $\text{ReLU}'(0) = 0$.)

### The checker: `check_gradient(node, x, grad_out, tol=1e-8)`

A standalone function (not a method) that does, in this order:

1. **Autograd gradient.** Clear any old gradients on the node's parameters, run `node(x)`, call `.backward(grad_out)` on the output, and keep copies of the resulting `node.W.grad` and `node.b.grad`.
2. **Your gradient.** Call `node.manual_grad(x, grad_out)` to get `(dW, db)`.
3. **Compare.** Compute the largest absolute difference between the two gradients of $W$ and between the two gradients of $b$. Return Python `True` if **both** are smaller than `tol`, otherwise `False`.

It must work for **any** node that has the attributes `W`, `b` and the methods `forward` / `manual_grad` (the grader will pass in deliberately broken nodes and expects `False`), and calling it twice in a row must give the same answer (gradients must not accumulate across calls).

<details>
<summary>Solution</summary>

#### Part 1: the math

Index convention: $i \in \{1..n\}$ runs over the batch rows; $j, p \in \{1..d\}$ over input features (rows of $W$); $a, c, q \in \{1..k\}$ over output columns. Free indices $(p,q)$ name the entry $W_{pq}$ (and $q$ the entry $b_q$) we differentiate by.

**Step 0: the plan.** The node is three stages, $X \xrightarrow{\ \text{linear}\ } P \xrightarrow{\ \text{ReLU}\ } Z \xrightarrow{\ \text{softmax}\ } Y$. Backpropagate one stage at a time, each time turning "gradient w.r.t. the output of a stage" into "gradient w.r.t. its input":

$$G = \frac{\partial L}{\partial Y} \;\longrightarrow\; D^Z = \frac{\partial L}{\partial Z} \;\longrightarrow\; D^P = \frac{\partial L}{\partial P} \;\longrightarrow\; \frac{\partial L}{\partial W},\ \frac{\partial L}{\partial b}.$$

All three are $n \times k$ matrices, the same shape as the tensor they belong to.

**Step 1: through softmax.** Row $i$ of $Y$ depends only on row $i$ of $Z$, so $\partial Y_{ia}/\partial Z_{i'c} = 0$ for $i' \ne i$. Within a row, write $S_i = \sum_l e^{Z_{il}}$ so $Y_{ia} = e^{Z_{ia}}/S_i$. The quotient rule, with $\partial e^{Z_{ia}}/\partial Z_{ic} = \delta_{ac}\,e^{Z_{ia}}$ and $\partial S_i/\partial Z_{ic} = e^{Z_{ic}}$, gives

$$\frac{\partial Y_{ia}}{\partial Z_{ic}} = \frac{\delta_{ac}\,e^{Z_{ia}}\,S_i - e^{Z_{ia}}\,e^{Z_{ic}}}{S_i^2} = Y_{ia}\,(\delta_{ac} - Y_{ic}).$$

Chain rule over every entry of row $i$ of $Y$, then sum over $a$ to kill the delta ($a \to c$):

$$D^Z_{ic} = \sum_{a} G_{ia}\,Y_{ia}\,(\delta_{ac} - Y_{ic}) = G_{ic}\,Y_{ic} - Y_{ic}\sum_a G_{ia}Y_{ia} = Y_{ic}\,\bigl(G_{ic} - s_i\bigr), \qquad s_i = \sum_a G_{ia}\,Y_{ia}.$$

**Trap.** $G_{ic} - Y_{ic}\sum_a G_{ia}$ looks similar but is wrong: the factor $Y_{ia}$ inside the sum and the leading $Y_{ic}$ are both needed. The self-check rejects it.

**Step 2: through ReLU.** ReLU acts entry by entry, so $\partial Z_{ia}/\partial P_{ic} = \delta_{ac}\,\mathbf{1}\{P_{ia} > 0\}$ (and $0$ across different rows). Summing over $a$ kills the delta:

$$D^P_{ic} = D^Z_{ic}\,\mathbf{1}\{P_{ic} > 0\}.$$

The mask is taken on the **pre-activation** $P$ (equivalently $Z > 0$); entries that ReLU clipped to $0$ pass no gradient back.

**Step 3: through the linear part.** $P_{ia} = \sum_j X_{ij}W_{ja} + b_a$, so with the delta tensor ($\partial W_{ja}/\partial W_{pq} = \delta_{jp}\delta_{aq}$, $\partial b_a/\partial b_q = \delta_{aq}$):

$$\frac{\partial P_{ia}}{\partial W_{pq}} = X_{ip}\,\delta_{aq}, \qquad \frac{\partial P_{ia}}{\partial b_q} = \delta_{aq}.$$

Chain rule over every entry of $P$, then sum over $a$ ($a \to q$):

$$\frac{\partial L}{\partial W_{pq}} = \sum_{i,a} D^P_{ia}\,X_{ip}\,\delta_{aq} = \sum_i X_{ip}\,D^P_{iq}, \qquad \frac{\partial L}{\partial b_q} = \sum_{i,a} D^P_{ia}\,\delta_{aq} = \sum_i D^P_{iq}.$$

The bias gradient sums over the batch because the same $b$ was added to all $n$ rows.

**Step 4: from index form to matrix form.** Rewrite each result as whole-matrix operations. With $\mathbf{1}$ a column of ones and $\odot$ the entrywise product:

- $s_i = \sum_a G_{ia}Y_{ia}$ is a row sum of $G \odot Y$: $\ s = (G \odot Y)\,\mathbf{1} \in \mathbb{R}^{n}$. Subtracting $s_i$ from every entry of row $i$ is subtracting $s\,\mathbf{1}^\top$.
- $\sum_i X_{ip}D^P_{iq} = \sum_i (X^\top)_{pi}D^P_{iq} = (X^\top D^P)_{pq}$: the summed index $i$ is the inner dimension once $X$ is transposed.
- $\sum_i D^P_{iq}$ is a column sum: $\ (D^P)^\top \mathbf{1}$.

The whole backward pass, in matrix form:

$$\boxed{\begin{aligned}
s &= (G \odot Y)\,\mathbf{1} && n \\
D^Z &= Y \odot \bigl(G - s\,\mathbf{1}^\top\bigr) && n \times k \\
D^P &= D^Z \odot \mathbf{1}\{P > 0\} && n \times k \\
\tfrac{\partial L}{\partial W} &= X^\top D^P && (d\times n)(n\times k) = d \times k \\
\tfrac{\partial L}{\partial b} &= (D^P)^\top \mathbf{1} && k
\end{aligned}}$$

**Sanity check.** If every row of $G$ is constant ($G_{ia} = g_i$), then $s_i = g_i\sum_a Y_{ia} = g_i$ and $D^Z = 0$: the loss is $\sum_i g_i \sum_a Y_{ia} = \sum_i g_i$, which does not depend on the parameters at all, so both gradients must be zero.

#### Part 2: from math to code

Each line of the boxed result becomes one line of PyTorch. `manual_grad` is given only `x` and `grad_out` (that is, $G$), so it first recomputes the forward quantities it needs.

| Math | Code | Note |
|---|---|---|
| $P = XW + b$ | `P = x @ self.W + self.b` | `b` of shape `(k,)` broadcasts to every row |
| $Y = \text{Softmax}(\text{ReLU}(P))$ | `Y = torch.softmax(torch.relu(P), dim=1)` | `dim=1`: one softmax per row |
| $s = (G \odot Y)\,\mathbf{1}$ | `s = (grad_out * Y).sum(dim=1, keepdim=True)` | `keepdim=True` keeps shape `(n, 1)` |
| $D^Z = Y \odot (G - s\,\mathbf{1}^\top)$ | `DZ = Y * (grad_out - s)` | `(n, 1)` broadcasts across the `k` columns: that is the $s\,\mathbf{1}^\top$ |
| $D^P = D^Z \odot \mathbf{1}\{P > 0\}$ | `DP = DZ * (P > 0)` | the boolean mask becomes 0/1 and keeps `float64` |
| $\partial L/\partial W = X^\top D^P$ | `x.T @ DP` | shape `(d, k)` |
| $\partial L/\partial b = (D^P)^\top \mathbf{1}$ | `DP.sum(dim=0)` | sum over the batch, shape `(k,)` |

Wrap the body in `torch.no_grad()`: it is plain arithmetic on parameters, and we do not want PyTorch to build a graph for it. Neither `.backward()` nor `torch.autograd` appears anywhere in it.

```python
import torch

class ReluSoftmaxNode(torch.nn.Module):
    def __init__(self, in_features, k):
        super().__init__()
        self.W = torch.nn.Parameter(torch.linspace(-1, 1, in_features * k, dtype=torch.float64).reshape(in_features, k))
        self.b = torch.nn.Parameter(torch.linspace(-0.5, 0.5, k, dtype=torch.float64))

    def forward(self, x):
        return torch.softmax(torch.relu(x @ self.W + self.b), dim=1)   # Y = Softmax(ReLU(XW + b))

    def manual_grad(self, x, grad_out):
        with torch.no_grad():
            P = x @ self.W + self.b                                    # pre-activation
            Y = torch.softmax(torch.relu(P), dim=1)
            s = (grad_out * Y).sum(dim=1, keepdim=True)                # s_i = sum_a G_ia Y_ia
            DZ = Y * (grad_out - s)                                    # through softmax
            DP = DZ * (P > 0)                                          # through ReLU
            return x.T @ DP, DP.sum(dim=0)                             # dW = X^T DP, db = sum over batch


def check_gradient(node, x, grad_out, tol=1e-8):
    node.zero_grad()                                      # 1. autograd gradient (no accumulation across calls)
    node(x).backward(grad_out)
    gW, gb = node.W.grad.clone(), node.b.grad.clone()
    dW, db = node.manual_grad(x, grad_out)                # 2. our own formula
    diff_W = (gW - dW).abs().max().item()                 # 3. largest absolute differences
    diff_b = (gb - db).abs().max().item()
    return bool(diff_W < tol and diff_b < tol)
```

</details>
