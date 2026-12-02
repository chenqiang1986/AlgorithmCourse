# Lesson 3: Kernels and the Kernel Trick
*ML / M06 — Supervised Learning*

Lessons 1–2 built a *linear* classifier. This lesson shows how the dual
form lets SVM draw **nonlinear** boundaries at almost no extra cost, by
replacing dot products with a kernel function.

## 1. Why linear is not enough

Some data cannot be separated by any hyperplane in the original space. In
1-D, if one class sits between two groups of the other class, no single
threshold works.

The fix: map each input into a higher-dimensional **feature space** with
$\varphi:\mathbb R^d\to\mathbb R^m$, then fit a linear SVM there.

![Left panel: five points on a number line, three blue (negative class) at x = -1, 0, 1 and two orange (positive class) at x = -3 and x = 3, so no single cut point separates the classes. Right panel: the same points mapped to the plane by phi(x) = (x, x squared) lie on a parabola; the blue points sit near the bottom at height 0 and 1, the orange points sit at height 9, and a horizontal green line at x squared equals 5 separates them.](assets/kernel-lifting-1d-to-2d.svg)

A line in feature space is a curved boundary in the original space:
$x^2=5$ means $x=\pm\sqrt5$.

## 2. The kernel trick

Look again at the dual from [Lesson 2](02-svm-lagrange-dual.md):

$$
\underset{\boldsymbol\alpha}{\operatorname{maximize}}\quad
\sum_i\alpha_i-\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\,
\mathbf x_i^T\mathbf x_j .
$$

The data appear **only** through dot products. After the map $\varphi$, the
dot product becomes $\varphi(\mathbf x_i)^T\varphi(\mathbf x_j)$. Define the
**kernel**

$$
K(\mathbf x,\mathbf z)=\varphi(\mathbf x)^T\varphi(\mathbf z).
$$

If $K$ can be computed directly from $\mathbf x,\mathbf z$, we never need to
build $\varphi(\mathbf x)$ at all. That is the kernel trick.

### The kernel SVM

$$
\begin{aligned}
\underset{\boldsymbol\alpha}{\operatorname{maximize}}\quad
&\sum_i\alpha_i-\frac12\sum_{i,j}\alpha_i\alpha_jy_iy_j\,K(\mathbf x_i,\mathbf x_j)\\
\text{subject to}\quad
&0\le\alpha_i\le C,\qquad\sum_i\alpha_iy_i=0 .
\end{aligned}
$$

The constraints are unchanged. Only the matrix of dot products is replaced
by the **Gram matrix** $G_{ij}=K(\mathbf x_i,\mathbf x_j)$.

### Prediction and intercept

Since $\mathbf w=\sum_i\alpha_iy_i\varphi(\mathbf x_i)$ lives in feature
space, we never write it down. Instead:

$$
\boxed{f(\mathbf x)=\sum_{i}\alpha_iy_i\,K(\mathbf x_i,\mathbf x)+b,
\qquad \hat y=\operatorname{sign}f(\mathbf x).}
$$

Only support vectors ($\alpha_i>0$) contribute. The intercept follows from
KKT exactly as before: for any $0<\alpha_i<C$,

$$
b=y_i-\sum_j\alpha_jy_j\,K(\mathbf x_j,\mathbf x_i).
$$

## 3. Worked example: the quadratic kernel

For $\mathbf x,\mathbf z\in\mathbb R^2$ take

$$
K(\mathbf x,\mathbf z)=(\mathbf x^T\mathbf z+1)^2 .
$$

Expanding,

$$
(\mathbf x^T\mathbf z+1)^2
=1+2x_1z_1+2x_2z_2+x_1^2z_1^2+x_2^2z_2^2+2x_1x_2z_1z_2,
$$

which equals $\varphi(\mathbf x)^T\varphi(\mathbf z)$ for

$$
\varphi(\mathbf x)=\bigl(1,\ \sqrt2x_1,\ \sqrt2x_2,\ x_1^2,\ x_2^2,\ \sqrt2x_1x_2\bigr).
$$

Computing $K$ costs one dot product in $\mathbb R^2$; computing it through
$\varphi$ costs a dot product in $\mathbb R^6$. For degree $p$ in $d$
dimensions the feature space has $\binom{d+p}{p}$ coordinates, while $K$
still costs $O(d)$.

## 4. Common kernels

| Kernel | $K(\mathbf x,\mathbf z)$ | Boundary shape | Parameters |
| --- | --- | --- | --- |
| Linear | $\mathbf x^T\mathbf z$ | hyperplane | $C$ |
| Polynomial | $(\gamma\,\mathbf x^T\mathbf z+r)^p$ | degree-$p$ curve | $p,\gamma,r,C$ |
| RBF (Gaussian) | $\exp\!\left(-\gamma\lVert\mathbf x-\mathbf z\rVert_2^2\right)$ | very flexible, local | $\gamma,C$ |

### The RBF kernel

$K(\mathbf x,\mathbf z)\in(0,1]$ is a similarity score: $1$ when
$\mathbf x=\mathbf z$, decaying toward $0$ with distance. Its implicit
feature space is **infinite-dimensional**, which is why we could never
compute $\varphi$ explicitly, yet the kernel is trivial to evaluate.

The decision function is a weighted sum of bumps centered at support
vectors:

$$
f(\mathbf x)=\sum_i\alpha_iy_i\,e^{-\gamma\lVert\mathbf x_i-\mathbf x\rVert^2}+b .
$$

### What makes a function a valid kernel?

$K$ is valid (Mercer) when it is symmetric and every Gram matrix it produces
is positive semidefinite: for any points $\mathbf x_1,\dots,\mathbf x_n$ and
any $\mathbf c\in\mathbb R^n$,

$$
\mathbf c^TG\mathbf c=\sum_{i,j}c_ic_jK(\mathbf x_i,\mathbf x_j)\ge0 .
$$

This guarantees a feature map exists and that the dual stays a concave
problem. Sums, positive scalings, and products of valid kernels are valid.

## 5. Tuning $C$ and $\gamma$

- **Large $\gamma$:** each bump is narrow, so the boundary hugs individual
  points. Low bias, high variance, risk of overfitting.
- **Small $\gamma$:** bumps are wide and smooth; in the limit the boundary
  looks nearly linear. Risk of underfitting.
- **Large $C$:** few margin violations tolerated, so a more complex boundary.
  **Small $C$:** wider margin, smoother boundary.

$\gamma$ and $C$ interact, so choose them together by cross-validation on a
log-scale grid, e.g. $C,\gamma\in\{10^{-3},\dots,10^{3}\}$. Always scale
features first; RBF uses raw distances.

## Reading Example: RBF SVM with scikit-learn

```python
from sklearn.datasets import make_circles
from sklearn.model_selection import train_test_split
from sklearn.metrics.pairwise import rbf_kernel
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

X, y = make_circles(n_samples=400, factor=0.4, noise=0.1, random_state=0)
X_tr, X_val, y_tr, y_val = train_test_split(X, y, random_state=0)

scaler = StandardScaler().fit(X_tr)
X_tr, X_val = scaler.transform(X_tr), scaler.transform(X_val)

for C in [0.1, 1, 10, 100]:
    for gamma in [0.01, 0.1, 1, 10]:
        svc = SVC(kernel="rbf", C=C, gamma=gamma).fit(X_tr, y_tr)
        print(f"C={C:<6} gamma={gamma:<5} "
              f"val accuracy={svc.score(X_val, y_val):.3f} "
              f"support vectors={len(svc.support_)}")

svc = SVC(kernel="rbf", C=1, gamma=1).fit(X_tr, y_tr)
print(svc.dual_coef_.shape)   # alpha_i * y_i for each support vector
print(svc.intercept_)         # b

# Predict on the first 3 validation points
x_new = X_val[:3]
print(svc.classes_)                  # [0 1]
print(svc.decision_function(x_new))  # f(x): one real number per point
print(svc.predict(x_new))            # class labels, e.g. [1 0 0]

# Rebuild f(x) by hand from the kernel expansion
K = rbf_kernel(svc.support_vectors_, x_new, gamma=1)  # shape (n_sv, 3)
print(svc.dual_coef_ @ K + svc.intercept_)            # matches decision_function
```

Details worth noticing:

- A linear SVM cannot fit concentric circles; the RBF kernel can.
- `dual_coef_` stores $\alpha_iy_i$ and `intercept_` stores $b$, matching the
  boxed prediction formula. For a kernel other than linear there is no
  `coef_`, because $\mathbf w$ lives in feature space.
- **What `predict` returns:** class labels, not scores. They come from
  `svc.classes_`, so here they are $0$ and $1$ (the labels `make_circles`
  uses), not $-1$ and $+1$. Internally scikit-learn maps `classes_[0]` to
  $-1$ and `classes_[1]` to $+1$.
- **What `decision_function` returns:** the real number
  $f(\mathbf x)=\sum_i\alpha_iy_iK(\mathbf x_i,\mathbf x)+b$, one per input
  row. `predict` is just its sign: $f>0$ gives `classes_[1]`, $f\le0$ gives
  `classes_[0]`. The magnitude is a confidence-like signed score, and
  $\lvert f\rvert=1$ is the margin boundary.
- **The by-hand check** multiplies `dual_coef_` (the $\alpha_iy_i$ row) by the
  kernel values between support vectors and the new points, then adds $b$.
  The result equals `decision_function`, confirming that only support
  vectors matter. `gamma=1` must match the value used to fit.
- The scaler is fit on the training split only, then applied to both splits.
- The loop fits one model per $(C,\gamma)$ pair. Compare validation accuracy and
  the number of support vectors across pairs: a larger $\gamma$ typically
  uses more of them.

## Class Practice 1: Kernel value by hand

### Problem

Let $\mathbf x=(1,2)$, $\mathbf z=(3,1)$ and $K(\mathbf x,\mathbf z)=(\mathbf x^T\mathbf z+1)^2$.
Compute $K$ directly, then verify with the explicit 6-dimensional
$\varphi$ from Section 3.

<details>
<summary>Solution</summary>

Direct: $\mathbf x^T\mathbf z=3+2=5$, so $K=(5+1)^2=36$.

Via $\varphi$: $\varphi(\mathbf x)=(1,\sqrt2,2\sqrt2,1,4,2\sqrt2)$ and
$\varphi(\mathbf z)=(1,3\sqrt2,\sqrt2,9,1,3\sqrt2)$. The dot product is

$$
1+6+4+9+4+12=36 .
$$

Both routes agree, but the direct one never left $\mathbb R^2$.

</details>

## Class Practice 2: Lift and separate

### Problem

A 1-D training set has label $y=-1$ at $x\in\{-1,0,1\}$ and label $y=+1$ at
$x\in\{-3,3\}$. Use the feature map $\varphi(x)=(x,x^2)$.

1. Compute $\varphi(x_i)$ for all five points and plot them on the
   $(\varphi_1,\varphi_2)=(x,x^2)$ plane, marking the two classes differently.
2. Verify that the lifted points are linearly separable by drawing one
   separating line. (In the original 1-D line, no single threshold works.)
3. Identify the maximum-margin line: which points are the support vectors,
   what are $\mathbf w$ and $b$, and what is the margin?
4. Use your line to classify $x=2.5$.

<details>
<summary>Solution</summary>

1. The lifted points are

   | $x$ | $y$ | $\varphi(x)=(x,x^2)$ |
   | --- | --- | --- |
   | $-1$ | $-1$ | $(-1,1)$ |
   | $0$ | $-1$ | $(0,0)$ |
   | $1$ | $-1$ | $(1,1)$ |
   | $-3$ | $+1$ | $(-3,9)$ |
   | $3$ | $+1$ | $(3,9)$ |

   All five points lie on the parabola $\varphi_2=\varphi_1^2$. The three
   $y=-1$ points sit low (heights $0,1,1$) and the two $y=+1$ points sit high
   (height $9$).

2. The horizontal line $\varphi_2=5$ has every $y=-1$ point below it and both
   $y=+1$ points above it, so the lifted data are linearly separable. In the
   original 1-D line this same line is the pair of thresholds $x=\pm\sqrt5$.

3. The classes are separated vertically, so the widest gap is between the
   highest negative points and the lowest positive points. The negatives
   closest to the gap are $(\pm1,1)$ and the positives closest are $(\pm3,9)$.
   The best line sits halfway between heights $1$ and $9$, at $\varphi_2=5$.
   The point $(0,0)$ is not a support vector because it is farther away.

   The support vectors are $x=\pm1$ and $x=\pm3$. Normalize so that
   $y_i(\mathbf w^T\varphi(x_i)+b)=1$ on them. With
   $\mathbf w=(0,\tfrac14)$ and $b=-\tfrac54$:

   - at $x=3$: $\tfrac94-\tfrac54=1$;
   - at $x=1$: $-(\tfrac14-\tfrac54)=1$.

   The margin (distance from the line to the closest point) is
   $1/\lVert\mathbf w\rVert=4$, so the full street between the two classes has
   width $8$.

4. $\varphi(2.5)=(2.5,6.25)$, and
   $f(2.5)=\tfrac{6.25}{4}-\tfrac54=0.3125>0$, so the label is $+1$.

</details>

## Class Practice 3: Predict with a kernel expansion

### Problem

A trained RBF SVM with $\gamma=0.5$ has two support vectors:
$x_1=0$ with $y_1=-1,\ \alpha_1=1$ and $x_2=2$ with $y_2=+1,\ \alpha_2=1$.
Take $b=0$. Compute $f(1.5)$ and the predicted label.

<details>
<summary>Solution</summary>

$$
\begin{aligned}
f(1.5)&=\alpha_2y_2e^{-0.5(2-1.5)^2}+\alpha_1y_1e^{-0.5(0-1.5)^2}+b\\
&=e^{-0.125}-e^{-1.125}\\
&\approx0.8825-0.3247=0.558>0 .
\end{aligned}
$$

The query is much closer to the positive support vector, so its bump
dominates. The answer is $+1$.

</details>

## Common Mistakes

### 1.1 Forgetting to scale features
RBF depends on Euclidean distance; one large-scale feature dominates $\gamma\lVert\mathbf x-\mathbf z\rVert^2$.

### 1.2 Tuning $\gamma$ without $C$
They trade off against each other; search a 2-D grid.

### 1.3 Looking for $\mathbf w$
With a nonlinear kernel, $\mathbf w$ is in feature space; use the
$\alpha_iy_iK(\mathbf x_i,\mathbf x)$ expansion instead.

## Key Takeaways

- The SVM dual uses data only through dot products, so $\mathbf x_i^T\mathbf x_j$ can be replaced by $K(\mathbf x_i,\mathbf x_j)$.
- A kernel is an implicit dot product in a (possibly infinite) feature space; a valid kernel has PSD Gram matrices.
- Prediction is $f(\mathbf x)=\sum_i\alpha_iy_iK(\mathbf x_i,\mathbf x)+b$ over support vectors.
- RBF is the default nonlinear choice; tune $C$ and $\gamma$ jointly by cross-validation on scaled features.

The next step is to compare SVMs with other classifiers, or to see how the same kernel idea extends to regression and PCA.
