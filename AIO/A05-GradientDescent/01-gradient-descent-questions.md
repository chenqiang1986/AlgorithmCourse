# A05 Practice Set 1: Logistic Regression with Gradient Descent
*AIO / A05-GradientDescent*

One question, 5 points. Put all your code in one file, `submission.py`. You may use only `numpy` (no `sklearn`, no `torch`).

Workflow: open [01-gradient-descent-questions/Starter code.ipynb](./01-gradient-descent-questions/Starter%20code.ipynb) in Colab and write `submission.py`. Zip it and download the zip. Then open [01-gradient-descent-questions/Self-check.ipynb](./01-gradient-descent-questions/Self-check.ipynb) in a fresh session and upload the zip there.

---

### Problem: `LogisticRegressionGD`

Write a class that trains a binary **logistic regression** model with **L2 regularization**. It must use plain full-batch gradient descent. Everything in this problem is deterministic. The class receives the starting weights, the learning rate and the number of steps. It runs exactly that many steps, so the self-check can compare your result to a reference number by number.

### The model

The data are a matrix $X \in \mathbb{R}^{n \times d}$ ($n$ samples, $d$ features) and a vector of labels $y \in \{0, 1\}^n$. The parameters are a weight vector $w \in \mathbb{R}^{d}$ and a scalar bias $b$. For each sample $i$:

$$z_i = \sum_{j} X_{ij}\,w_j + b, \qquad p_i = \sigma(z_i) = \frac{1}{1 + e^{-z_i}},$$

where $p_i$ is the predicted probability that $y_i = 1$.

### The cost

The cost is the mean binary cross-entropy plus an L2 penalty on $w$. The penalty strength is $\lambda \ge 0$. **The bias $b$ is not regularized.**

$$J(w, b) = -\frac{1}{n}\sum_{i=1}^{n}\Bigl[y_i \log p_i + (1 - y_i)\log(1 - p_i)\Bigr] + \frac{\lambda}{2}\sum_{j=1}^{d} w_j^2.$$

**Numerical stability.** The cost must stay finite even when some $|z_i|$ is very large, for example $z_i = \pm 1000$. The self-check tests this. Computing $p_i$ first and then taking `np.log(p)` does **not** work. For $z \gtrsim 37$, $p$ rounds to exactly `1.0`, and `np.log(1 - p)` becomes `-inf`. (Hint: $1 - \sigma(z) = \sigma(-z)$.)

### Gradient descent

Start from $(w, b) = (w^{(0)}, b^{(0)})$. Then do the following exactly $T$ times, with learning rate $\eta$:

$$w \leftarrow w - \eta\,\nabla_w J(w, b), \qquad b \leftarrow b - \eta\,\frac{\partial J}{\partial b}(w, b).$$

Compute **both** gradients from the current $(w, b)$ before you change either one. This is a *simultaneous* update. You have to derive the two gradients yourself.

### The class

Write `class LogisticRegressionGD` with these methods:

1. `__init__(self, w_init, b_init, lr, n_steps, lam)`
   - Store `self.lr` ($\eta$), `self.n_steps` ($T$) and `self.lam` ($\lambda$).
   - Store the starting point. `w_init` is a 1-D array-like of length $d$, and `b_init` is a number.
   - Set the current parameters to the starting point: `self.w` is a **`float64` NumPy array of shape `(d,)`** and `self.b` is a **Python `float`**.
   - The model must not share memory with the caller's `w_init`. Changing one must never change the other.
2. `predict_proba(self, X)`: return the vector $p = \sigma(Xw + b)$ of shape `(n,)`, using the current `self.w` and `self.b`.
3. `fit(self, X, y)`
   - First **reset** `self.w` and `self.b` to the starting point, so calling `fit` twice gives the same result.
   - Then run exactly `n_steps` gradient-descent steps on the whole dataset.
   - Store `self.loss_history`, a list of `n_steps` Python floats. Entry $t$ is $J(w, b)$ measured **before** update $t$, so `loss_history[0]` is the cost at the starting point.
   - Return `self`.
4. `predict(self, X)`: return an integer array of shape `(n,)`. It holds `1` where $p_i \ge 0.5$ and `0` otherwise.

`X` is an $n \times d$ `float64` array and `y` is a length-$n$ array of 0s and 1s. Do not modify `X`, `y` or `w_init`.

### Sample

```python
model = LogisticRegressionGD(w_init=[0.0], b_init=0.0, lr=0.5, n_steps=1, lam=0.1)
model.fit(np.array([[2.0], [-1.0]]), np.array([1, 0]))
print(model.w, model.b, model.loss_history)
print(model.predict(np.array([[3.0], [-3.0], [0.0]])))
```

### Sample Output

```text
[0.375] 0.0 [0.6931471805599453]
[1 0 1]
```

### Explanation

At the start, $w = 0$ and $b = 0$. So $z = (0, 0)$, $p = (0.5, 0.5)$, and the cost is $\log 2 \approx 0.6931$. The residuals are $p - y = (-0.5,\ 0.5)$, which give

$$\nabla_w J = \tfrac{1}{2}\bigl(2 \cdot (-0.5) + (-1)\cdot 0.5\bigr) + 0.1 \cdot 0 = -0.75, \qquad \tfrac{\partial J}{\partial b} = \tfrac{1}{2}(-0.5 + 0.5) = 0.$$

The update gives $w = 0 - 0.5 \cdot (-0.75) = 0.375$ and $b = 0$. For the input $x = 0$, $z = 0$ and $p = 0.5$, so the label is `1`.

<details>
<summary>Solution</summary>

#### Part 1: the math

**Index convention.** $i \in \{1..n\}$ runs over samples. $j, q \in \{1..d\}$ run over features. $q$ is the free index of the weight $w_q$ we take the derivative with respect to.

**Step 1: the derivative of the sigmoid.** Start from $\sigma(z) = (1 + e^{-z})^{-1}$:

$$\sigma'(z) = \frac{e^{-z}}{(1 + e^{-z})^2} = \sigma(z)\,\bigl(1 - \sigma(z)\bigr).$$

**Step 2: one sample's loss, as a function of $z_i$.** Let $\ell_i = -\bigl[y_i \log p_i + (1 - y_i)\log(1 - p_i)\bigr]$. Apply the chain rule through $p_i = \sigma(z_i)$:

$$\frac{\partial \ell_i}{\partial z_i} = \Bigl(-\frac{y_i}{p_i} + \frac{1 - y_i}{1 - p_i}\Bigr)\,p_i(1 - p_i) = -y_i(1 - p_i) + (1 - y_i)\,p_i = p_i - y_i.$$

The $p_i(1 - p_i)$ cancels exactly. This is why logistic regression's gradient looks just like linear regression's: it is *prediction minus label*.

**Step 3: through the linear part.** We have $z_i = \sum_j X_{ij} w_j + b$, so $\partial z_i / \partial w_q = X_{iq}$ and $\partial z_i / \partial b = 1$. Average over the samples and add the derivative of the penalty, $\frac{\partial}{\partial w_q}\frac{\lambda}{2}\sum_j w_j^2 = \lambda w_q$:

$$\frac{\partial J}{\partial w_q} = \frac{1}{n}\sum_{i} (p_i - y_i)\,X_{iq} + \lambda\,w_q, \qquad \frac{\partial J}{\partial b} = \frac{1}{n}\sum_{i} (p_i - y_i).$$

The penalty does not contain $b$, so $\partial J / \partial b$ has no $\lambda$ term.

**Step 4: matrix form.** Let $r = p - y \in \mathbb{R}^n$ be the residual vector. Because $\sum_i X_{iq} r_i = (X^\top r)_q$:

$$\boxed{\begin{aligned}
p &= \sigma(Xw + b\,\mathbf{1}) && n \\
r &= p - y && n \\
\nabla_w J &= \tfrac{1}{n} X^\top r + \lambda w && (d \times n)(n) = d \\
\tfrac{\partial J}{\partial b} &= \tfrac{1}{n}\textstyle\sum_i r_i && 1
\end{aligned}}$$

**Step 5: the update.** Compute $p$, $r$, $\nabla_w J$ and $\partial J/\partial b$ from the *current* $(w, b)$. Only then update both parameters. If you update `w` first and then compute the bias gradient again from the new `w`, you get a different (wrong) trajectory.

**Step 6: computing the cost without `nan`.** The naive code computes $p = \sigma(z)$ first and then $\log p$ and $\log(1 - p)$. In `float64` this breaks in two ways:

- **Large positive $z$.** Already at $z \approx 37$, $e^{-z}$ is below machine epsilon and $p$ rounds to exactly `1.0`. Then `np.log(1 - p)` is `-inf`. Even a *correctly* classified sample with $y_i = 1$ gives `0 * -inf = nan`, and one `nan` makes the whole mean `nan`.
- **Large negative $z$.** `np.exp(-z)` overflows to `inf`, so $p$ becomes `0.0` and `np.log(p)` is `-inf`.

The fix is to never form $p$ inside the cost. Work with $\log\sigma(z)$ directly. Since $1 - \sigma(z) = \sigma(-z)$, the per-sample loss is

$$\ell_i = -\Bigl[y_i \log\sigma(z_i) + (1 - y_i)\log\sigma(-z_i)\Bigr],$$

so a single helper, $\log\sigma(\cdot)$, is enough. Rewrite it so that the exponent is never positive:

$$\log\sigma(z) = -\log\bigl(1 + e^{-z}\bigr) = \begin{cases} -\log\bigl(1 + e^{-z}\bigr) & z \ge 0 \\ z - \log\bigl(1 + e^{z}\bigr) & z < 0 \end{cases} \;=\; \min(z, 0) - \log\bigl(1 + e^{-|z|}\bigr).$$

The case $z < 0$ comes from factoring $1 + e^{-z} = e^{-z}(e^{z} + 1)$. Now $e^{-|z|} \in (0, 1]$, so nothing can overflow. The function `np.log1p(t)` computes $\log(1 + t)$ accurately even when $t$ is tiny. For $z = -1000$ the result is $-1000$ (finite), not `-inf`.

The same helper also gives a sigmoid that never overflows: $p = \sigma(z) = \exp\bigl(\log\sigma(z)\bigr)$. The gradient formula does not change: $r = p - y$, with $p$ computed this way.

#### Part 2: from math to code

| Math | Code | Note |
|---|---|---|
| $\log\sigma(z)$ | `np.minimum(z, 0) - np.log1p(np.exp(-np.abs(z)))` | helper `safe_log_sigmoid`; the exponent is always $\le 0$ |
| $p = \sigma(Xw + b)$ | `np.exp(safe_log_sigmoid(X @ self.w + self.b))` | `b` is a scalar and broadcasts to every sample |
| $J$ | `-np.mean(y*safe_log_sigmoid(z) + (1-y)*safe_log_sigmoid(-z)) + 0.5*lam*np.sum(w**2)` | uses $1 - \sigma(z) = \sigma(-z)$; measured **before** each update |
| $r = p - y$ | `r = p - y` | shape `(n,)` |
| $\nabla_w J$ | `X.T @ r / n + lam * self.w` | shape `(d,)` |
| $\partial J/\partial b$ | `r.mean()` | no `lam` term |
| update | `self.w = self.w - lr * grad_w` | creates a new array, so `w_init` is never touched |

```python
import numpy as np

def safe_log_sigmoid(z):
    """log(sigmoid(z)) without overflow or log(0): min(z, 0) - log(1 + exp(-|z|))."""
    return np.minimum(z, 0) - np.log1p(np.exp(-np.abs(z)))

def _sigmoid(z):
    return np.exp(safe_log_sigmoid(z))                   # stable for any z

class LogisticRegressionGD:
    def __init__(self, w_init, b_init, lr, n_steps, lam):
        self.w_init = np.array(w_init, dtype=np.float64)   # np.array copies: no shared memory
        self.b_init = float(b_init)
        self.lr, self.n_steps, self.lam = lr, n_steps, lam
        self.w, self.b = self.w_init.copy(), self.b_init
        self.loss_history = []

    def predict_proba(self, X):
        return _sigmoid(X @ self.w + self.b)

    def _cost(self, X, y):
        z = X @ self.w + self.b
        bce = -np.mean(y * safe_log_sigmoid(z) + (1 - y) * safe_log_sigmoid(-z))   # log(1 - p) = log sigma(-z)
        return float(bce + 0.5 * self.lam * np.sum(self.w ** 2))

    def fit(self, X, y):
        X = np.asarray(X, dtype=np.float64)
        y = np.asarray(y, dtype=np.float64)
        n = X.shape[0]
        self.w, self.b = self.w_init.copy(), self.b_init     # reset: fit twice -> same result
        self.loss_history = []
        for _ in range(self.n_steps):
            self.loss_history.append(self._cost(X, y))       # cost BEFORE the update
            r = self.predict_proba(X) - y                    # residual p - y
            grad_w = X.T @ r / n + self.lam * self.w
            grad_b = r.mean()                                # bias is not regularized
            self.w = self.w - self.lr * grad_w               # simultaneous update
            self.b = float(self.b - self.lr * grad_b)
        return self

    def predict(self, X):
        return (self.predict_proba(X) >= 0.5).astype(int)
```

#### Common mistakes

1. **Writing `self.w = w_init` and then `self.w -= ...`.** The in-place `-=` changes the caller's array. It also changes the starting point you need to reset to in the next `fit`.
2. **Not resetting in `fit`.** A second `fit` call would then continue from where the first one stopped.
3. **Regularizing the bias.** Adding `lam * self.b` to `grad_b` moves $b$ toward 0. The cost does not ask for that.
4. **Recording the cost after the update.** That shifts `loss_history` by one step.
5. **Using `> 0.5` in `predict`.** A sample with $p_i = 0.5$ exactly must get label `1`.
6. **Computing `np.log(p)` and `np.log(1 - p)`.** Once $|z|$ is large, $p$ rounds to exactly `0.0` or `1.0`. The cost becomes `inf` or `nan` (`0 * -inf`). Use `safe_log_sigmoid(z)` and `safe_log_sigmoid(-z)` instead. Clipping $p$ to $[\varepsilon, 1 - \varepsilon]$ avoids the `nan`, but it returns a wrong, capped cost.

</details>
