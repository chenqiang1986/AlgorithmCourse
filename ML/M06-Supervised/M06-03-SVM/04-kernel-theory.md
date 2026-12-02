# Lesson 4: Kernel Theory — Validity, Construction, and Infinite Features
*ML / M06 — Supervised Learning*

[Lesson 3](03-kernel-trick.md) used kernels as a tool. This lesson answers
the theory questions behind it: what exactly is a kernel, how do we test a
candidate, how do we build new ones from old ones, and what does an RBF
kernel's "infinite-dimensional feature space" really mean?

## 1. Definition of a kernel

Let $\mathcal X$ be the input space (e.g. $\mathbb R^d$).

> A function $K:\mathcal X\times\mathcal X\to\mathbb R$ is a **(valid)
> kernel** if there exist a feature map $\varphi:\mathcal X\to\mathcal H$
> into some inner-product space $\mathcal H$ (possibly infinite-dimensional)
> such that
> $$K(\mathbf x,\mathbf z)=\langle\varphi(\mathbf x),\varphi(\mathbf z)\rangle_{\mathcal H}
> \quad\text{for all }\mathbf x,\mathbf z\in\mathcal X.$$

So a kernel is exactly "a dot product in some feature space". The pair
$(\mathcal H,\varphi)$ is not unique; only $K$ matters.

Two quantities we use constantly:

- **Gram matrix.** For points $\mathbf x_1,\dots,\mathbf x_n$,
  $G_{ij}=K(\mathbf x_i,\mathbf x_j)$.
- **Induced geometry.** $\lVert\varphi(\mathbf x)\rVert^2=K(\mathbf x,\mathbf x)$ and
  $\lVert\varphi(\mathbf x)-\varphi(\mathbf z)\rVert^2=K(\mathbf x,\mathbf x)-2K(\mathbf x,\mathbf z)+K(\mathbf z,\mathbf z)$.
  A kernel therefore defines lengths, distances, and angles in feature space
  without ever constructing it.

Examples with explicit features:

| Kernel | Feature map |
| --- | --- |
| $\mathbf x^T\mathbf z$ | $\varphi(\mathbf x)=\mathbf x$ |
| $1$ (constant) | $\varphi(\mathbf x)=1$ |
| $x^2z^2$ ($d=1$) | $\varphi(x)=x^2$ |
| $(\mathbf x^T\mathbf z+1)^2$ | the 6-D map from Lesson 3 (for $d=2$) |

## 2. The validity test

Given a candidate $K$, we want to decide validity without hunting for
$\varphi$.

### Mercer / PSD characterization

$K$ is a valid kernel **if and only if**

1. it is **symmetric**: $K(\mathbf x,\mathbf z)=K(\mathbf z,\mathbf x)$, and
2. every Gram matrix is **positive semidefinite (PSD)**: for every $n$, all
   points $\mathbf x_1,\dots,\mathbf x_n$, and every $\mathbf c\in\mathbb R^n$,

$$
\mathbf c^TG\mathbf c=\sum_{i,j}c_ic_jK(\mathbf x_i,\mathbf x_j)\ge0 .
$$

Equivalently, all eigenvalues of every Gram matrix are $\ge0$.

### Why necessity is easy

If $K=\langle\varphi(\mathbf x),\varphi(\mathbf z)\rangle$, then

$$
\mathbf c^TG\mathbf c
=\Bigl\langle\sum_ic_i\varphi(\mathbf x_i),\sum_jc_j\varphi(\mathbf x_j)\Bigr\rangle
=\Bigl\lVert\sum_ic_i\varphi(\mathbf x_i)\Bigr\rVert^2\ge0 .
$$

Sufficiency (PSD $\Rightarrow$ a feature map exists) is the Moore–Aronszajn
theorem; see the extra reading at the end.

## 3. Building new valid kernels

Let $K_1,K_2$ be valid kernels, $a\ge0$, $f:\mathcal X\to\mathbb R$ any
function, and $\psi:\mathcal X'\to\mathcal X$ any map. Then each of the
following is valid.

| # | New kernel | Why it is valid |
| --- | --- | --- |
| 1 | $aK_1(\mathbf x,\mathbf z)$ | scale features by $\sqrt a$ |
| 2 | $K_1+K_2$ | concatenate the feature vectors $(\varphi_1,\varphi_2)$ |
| 3 | $K_1\cdot K_2$ | tensor-product features $\varphi_1\otimes\varphi_2$ (Schur product theorem: the elementwise product of PSD matrices is PSD) |
| 4 | $f(\mathbf x)K_1(\mathbf x,\mathbf z)f(\mathbf z)$ | features $f(\mathbf x)\varphi_1(\mathbf x)$ |
| 5 | $K_1(\psi(\mathbf x),\psi(\mathbf z))$ | features $\varphi_1\circ\psi$ |
| 6 | $p(K_1)$, $p$ a polynomial with nonnegative coefficients | repeated rules 1–3 and the constant kernel $1$ |
| 7 | $\exp(K_1)$ | power series $\sum_k K_1^k/k!$ has nonnegative coefficients, and limits of valid kernels are valid |

**Not closed:** differences $K_1-K_2$ and negative scalings $-K_1$ are
generally invalid (take $K_2=2K_1$).

### Example: the polynomial kernel

$\mathbf x^T\mathbf z$ is valid, the constant $1$ is valid, so
$\mathbf x^T\mathbf z+1$ is valid by rule 2, and
$(\mathbf x^T\mathbf z+1)^p$ is valid by rule 3 applied repeatedly.

### Example: deriving RBF validity

$$
\begin{aligned}
e^{-\gamma\lVert\mathbf x-\mathbf z\rVert^2}
&=e^{-\gamma\lVert\mathbf x\rVert^2}\;
e^{2\gamma\,\mathbf x^T\mathbf z}\;
e^{-\gamma\lVert\mathbf z\rVert^2}.
\end{aligned}
$$

The middle factor is $\exp$ of the valid kernel $2\gamma\,\mathbf x^T\mathbf z$
(rules 1 and 7). The outer factors are $f(\mathbf x)$ and $f(\mathbf z)$ with
$f(\mathbf x)=e^{-\gamma\lVert\mathbf x\rVert^2}$ (rule 4). So the RBF kernel
is valid.

## 4. How to use the test

Given a candidate $K$, decide in one of two ways.

1. **To show it is invalid:** find a set of points whose Gram matrix is not
   positive semidefinite. One or two points are usually enough.
2. **To show it is valid:** either observe a feature map $\varphi$ with
   $K(\mathbf x,\mathbf z)=\langle\varphi(\mathbf x),\varphi(\mathbf z)\rangle$,
   or build $K$ from known simple kernels using the valid operations in
   Section 3. Checking finitely many Gram matrices proves nothing.

Quick necessary conditions (each is a $1\times1$ or $2\times2$ Gram test):

$$
K(\mathbf x,\mathbf x)\ge0,
\qquad
K(\mathbf x,\mathbf z)^2\le K(\mathbf x,\mathbf x)\,K(\mathbf z,\mathbf z)
$$

The second is Cauchy–Schwarz in feature space.

### Invalid examples

- $K(x,z)=xz-1$: the single point $x=0$ gives $G=[-1]$, which is not $\ge0$.
- $K(\mathbf x,\mathbf z)=\lVert\mathbf x-\mathbf z\rVert^2$: for $x=0,\ z=1$,
  $G=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ has eigenvalues $\pm1$.
- The sigmoid "kernel" $\tanh(a\,\mathbf x^T\mathbf z+b)$ is not PSD for
  general $a,b$, though it is sometimes used anyway.

## Reading Example: a numeric PSD check

```python
import numpy as np

rng = np.random.default_rng(0)
X = rng.normal(size=(6, 2))
D = ((X[:, None, :] - X[None, :, :]) ** 2).sum(-1)    # squared distances

grams = {
    "linear":   X @ X.T,
    "rbf":      np.exp(-D),
    "sq. dist": D,
    "tanh":     np.tanh(2 * X @ X.T - 1),
}
for name, G in grams.items():
    print(f"{name:9s} min eigenvalue = {np.linalg.eigvalsh(G).min():8.4f}")
```

Typical output: linear $\approx0$ (rank 2, so some eigenvalues are exactly 0
up to round-off), RBF $>0$, squared distance $\approx-9.95$, tanh
$\approx-3.43$.

- `eigvalsh` is for symmetric matrices and returns real eigenvalues.
- A tiny negative value like $-10^{-16}$ is round-off; use a tolerance such
  as $-10^{-8}$.
- One negative eigenvalue disproves validity. All-nonnegative eigenvalues on
  one sample only fail to disprove it.

## Class Practice 1: Valid or not?

### Problem

Decide whether each is a valid kernel on $\mathbb R^d$ and justify.

(a) $K=\mathbf x^T\mathbf z+(\mathbf x^T\mathbf z)^2$
(b) $K=\mathbf x^T\mathbf z-1$
(c) $K=\exp(\mathbf x^T\mathbf z)$
(d) $K=\lVert\mathbf x\rVert^2+\lVert\mathbf z\rVert^2-\lVert\mathbf x-\mathbf z\rVert^2$

<details>
<summary>Solution</summary>

(a) $\mathbf x^T\mathbf z$ is valid, $(\mathbf x^T\mathbf z)^2$ is a product of valid
kernels, and the sum is valid (rules 2, 3). **Valid.**

(b) Take the single point $\mathbf x=\mathbf0$: $G=[-1]$, so
$c^2G<0$. **Invalid.**

(c) $\exp$ of a valid kernel (rule 7). **Valid.**

(d) Expanding,
$\lVert\mathbf x\rVert^2+\lVert\mathbf z\rVert^2-\lVert\mathbf x-\mathbf z\rVert^2=2\mathbf x^T\mathbf z$,
a nonnegative multiple of the linear kernel (rule 1). **Valid.** (It is
the squared-distance kernel from Section 4 that is invalid; the
combination that cancels its squares is the dot product.)

</details>

## Class Practice 2: Build and verify

### Problem

Show that

$$
K(\mathbf x,\mathbf z)=(\mathbf x^T\mathbf z+1)^3+5\,e^{-\lVert\mathbf x-\mathbf z\rVert^2}
$$

is a valid kernel, listing the rules used.

<details>
<summary>Solution</summary>

1. $\mathbf x^T\mathbf z$ is valid (linear), and the constant $1$ is valid
   (feature map $\varphi=1$).
2. $\mathbf x^T\mathbf z+1$ is valid by the sum rule.
3. $(\mathbf x^T\mathbf z+1)^3$ is valid by applying the product rule twice.
4. $e^{-\lVert\mathbf x-\mathbf z\rVert^2}$ is the RBF kernel with
   $\gamma=1$, valid by Section 3. Multiplying by $5\ge0$ keeps it valid.
5. The sum of two valid kernels is valid.

</details>

## Class Practice 3: Truncating the RBF feature map

### Problem

Let $d=1$, $\gamma=\tfrac12$, $x=1$, $z=\tfrac12$. Using
$\varphi_k(x)=e^{-x^2/2}\,x^k/\sqrt{k!}$, compute the partial sums
$S_N=\sum_{k=0}^{N}\varphi_k(x)\varphi_k(z)$ for $N=0,1,2$ and compare with
the exact $K(x,z)$.

<details>
<summary>Solution</summary>

With $2\gamma=1$: $\varphi_k(x)=e^{-x^2/2}x^k/\sqrt{k!}$.

| $k$ | $\varphi_k(1)$ | $\varphi_k(0.5)$ | term | $S_k$ |
| --- | --- | --- | --- | --- |
| 0 | $0.6065$ | $0.8825$ | $0.5353$ | $0.5353$ |
| 1 | $0.6065$ | $0.4413$ | $0.2676$ | $0.8029$ |
| 2 | $0.4289$ | $0.1560$ | $0.0669$ | $0.8698$ |

Exact: $e^{-\frac12(0.5)^2}=e^{-0.125}\approx0.8825$. The partial sums
approach it quickly (the next terms bring $S_3\approx0.8810$,
$S_4\approx0.8824$, $S_5\approx0.8825$), so a handful of coordinates
already gives a good finite approximation of an infinite-dimensional dot
product.

</details>

## Extra Reading: Infinite-Dimensional Feature Spaces

This section is optional, for interest. It explains what "infinite-dimensional
feature space" means for the RBF kernel.

Take $d=1$ and expand the exponential from the derivation above:

$$
e^{-\gamma(x-z)^2}
=e^{-\gamma x^2}e^{-\gamma z^2}\sum_{k=0}^{\infty}\frac{(2\gamma)^k}{k!}x^kz^k
=\sum_{k=0}^{\infty}\varphi_k(x)\,\varphi_k(z),
$$

with

$$
\boxed{\varphi_k(x)=e^{-\gamma x^2}\sqrt{\frac{(2\gamma)^k}{k!}}\;x^k,
\qquad k=0,1,2,\dots}
$$

So $\varphi(x)=(\varphi_0(x),\varphi_1(x),\dots)$ has **infinitely many
coordinates**, and $K(x,z)=\langle\varphi(x),\varphi(z)\rangle$ is a genuine
(convergent) dot product. Each coordinate is a monomial times a Gaussian
envelope, and the factorial in the denominator makes high-degree terms
shrink fast. In $\mathbb R^d$ the same idea uses all monomials of all
degrees.

### The general statement (no proof)

- **Moore–Aronszajn.** Every symmetric PSD kernel $K$ corresponds to a
  unique Hilbert space $\mathcal H_K$ of functions on $\mathcal X$ (its
  *reproducing kernel Hilbert space*, RKHS) in which
  $K(\mathbf x,\cdot)$ plays the role of $\varphi(\mathbf x)$ and
  $\langle K(\mathbf x,\cdot),K(\mathbf z,\cdot)\rangle=K(\mathbf x,\mathbf z)$.
  Thus "valid kernel" $\Longleftrightarrow$ "dot product in some Hilbert
  space".
- **Mercer's theorem.** On a compact domain, a continuous PSD kernel has an
  expansion
  $K(\mathbf x,\mathbf z)=\sum_{k=1}^\infty\lambda_ke_k(\mathbf x)e_k(\mathbf z)$
  with $\lambda_k\ge0$, giving the explicit feature map
  $\varphi_k=\sqrt{\lambda_k}\,e_k$.

### Consequences for SVM

- The kernel SVM solution
  $f(\mathbf x)=\sum_i\alpha_iy_iK(\mathbf x_i,\mathbf x)+b$ is a finite
  combination of $n$ functions, even though $\mathcal H$ is infinite. The
  dual stays a finite $n$-variable problem.
- For RBF with distinct training points, the Gram matrix is positive
  definite, so some $f\in\mathcal H$ fits any labeling. With large $C$ this
  can give zero training error, which is why $\gamma$ and $C$ need tuning.

## Common Mistakes

### 1.1 "It looks like a similarity, so it is a kernel"
Similarity is not enough; the Gram matrices must be PSD. Distance-based
formulas such as $-\lVert\mathbf x-\mathbf z\rVert^2$ or
$\tanh(a\mathbf x^T\mathbf z+b)$ can fail.

### 1.2 Testing one Gram matrix
A single PSD matrix does not prove validity, while a single non-PSD matrix
does disprove it.

### 1.3 Subtracting kernels
$K_1-K_2$ is not generally valid. Only nonnegative combinations and
products are safe.

## Key Takeaways

- A kernel is an inner product $K(\mathbf x,\mathbf z)=\langle\varphi(\mathbf x),\varphi(\mathbf z)\rangle$ in some Hilbert space.
- Valid $\Longleftrightarrow$ symmetric with PSD Gram matrices; use the eigenvalue test to refute, construction rules to prove.
- Valid kernels are closed under nonnegative scaling, sums, products, $f(\mathbf x)K f(\mathbf z)$, composition with a map, nonnegative-coefficient polynomials, and $\exp$.
- RBF is $\exp$ of a linear kernel times Gaussian envelopes, and its feature space is infinite-dimensional, yet the SVM solution remains a finite sum over support vectors.

This completes the SVM module's core theory. Natural next steps are
support vector regression or kernel PCA, both of which reuse these ideas.
