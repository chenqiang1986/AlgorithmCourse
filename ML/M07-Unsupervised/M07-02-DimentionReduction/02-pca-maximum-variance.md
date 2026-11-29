# Lesson 2: PCA as Maximum Variance
*ML / M07-Unsupervised / M07-02-DimentionReduction*

**Principal Component Analysis (PCA)** finds the direction along which the
data vary the most, then the next most-varying direction orthogonal to it, and
so on. This lesson derives the **first** principal component.

## 1. Centering the data

PCA works on **centered** data. Compute the mean
$\mu=\frac1n\sum_i x_i$ and subtract it from every sample:

$$
\tilde x_i = x_i-\mu,\qquad \text{so}\qquad \frac1n\sum_{i=1}^n\tilde x_i=0 .
$$

From now on write $x_i$ for the centered sample. Stacking them gives the
centered matrix $X\in\mathbb{R}^{n\times D}$.

## 2. Projecting onto a direction

Let $w\in\mathbb{R}^D$ be a **unit vector**, $\lVert w\rVert=1$. The
coordinate of sample $x_i$ along $w$ is the scalar

$$
z_i = w^\top x_i .
$$

Because the data are centered, the mean of the $z_i$ is $0$, so their variance
is simply

$$
\operatorname{Var}(z)=\frac1n\sum_{i=1}^n (w^\top x_i)^2 .
$$

## 3. The objective

The first principal component is the unit direction with the largest
projected variance:

$$
w_1=\arg\max_{\lVert w\rVert=1}\;\frac1n\sum_{i=1}^n (w^\top x_i)^2 .
$$

Rewrite the sum using the **covariance matrix**

$$
S=\frac1n X^\top X\in\mathbb{R}^{D\times D}.
$$

Then $\frac1n\sum_i (w^\top x_i)^2=\frac1n\lVert Xw\rVert^2=w^\top S\,w$, and

$$
w_1=\arg\max_{\lVert w\rVert=1}\; w^\top S\,w .
$$

$S$ is symmetric and positive semi-definite: its diagonal holds each feature's
variance and its off-diagonal entries hold covariances between features.

## 4. Solving it with a Lagrange multiplier

Maximize $w^\top S w$ subject to $w^\top w=1$. The Lagrangian is

$$
\mathcal{L}(w,\lambda)=w^\top S w-\lambda\,(w^\top w-1).
$$

Set the gradient to zero:

$$
\begin{aligned}
\nabla_w\mathcal{L} &= 2Sw-2\lambda w = 0\\
\Longrightarrow\quad S\,w &= \lambda\,w .
\end{aligned}
$$

So $w$ must be an **eigenvector** of $S$. Multiplying by $w^\top$ gives the
value of the objective:

$$
w^\top S\,w=\lambda\,w^\top w=\lambda .
$$

The variance along an eigenvector **equals its eigenvalue**. To maximize it,
choose the eigenvector with the **largest eigenvalue** $\lambda_1$.

> The first principal component is the top eigenvector of the covariance
> matrix, and $\lambda_1$ is the variance it captures.

## 5. More components

The second component maximizes variance subject to being **orthogonal** to
$w_1$, and gives the eigenvector with the second-largest eigenvalue, and so
on. Sorting eigenvalues $\lambda_1\ge\lambda_2\ge\cdots\ge\lambda_D\ge0$:

$$
w_k=\text{eigenvector of } S \text{ for } \lambda_k,\qquad w_j^\top w_k=0\ (j\ne k).
$$

The directions $w_1,\dots,w_D$ form an **orthonormal basis**: PCA is a
rotation of the axes so that the first axes carry the most variance.

## 6. A tiny worked example

Centered 2-D data with covariance matrix

$$
S=\begin{pmatrix}3&1\\1&3\end{pmatrix}.
$$

Eigenvalues solve $\det(S-\lambda I)=(3-\lambda)^2-1=0$, so $\lambda=4$ or
$\lambda=2$.

- $\lambda_1=4$: $(S-4I)w=0\Rightarrow w_1=\tfrac1{\sqrt2}(1,1)^\top$.
- $\lambda_2=2$: $w_2=\tfrac1{\sqrt2}(1,-1)^\top$.

The first component points along the diagonal and captures
$4/(4+2)=\tfrac23$ of the total variance.

## Class Practice 1: Project onto a direction

### Problem

Centered points $x_1=(2,2)$, $x_2=(-1,-1)$, $x_3=(-1,-1)$. Compute the
coordinates $z_i=w^\top x_i$ and the projected variance for
$w=\tfrac1{\sqrt2}(1,1)^\top$.

<details>
<summary>Solution</summary>

$z_1=\tfrac1{\sqrt2}(2+2)=2\sqrt2$, and
$z_2=z_3=\tfrac1{\sqrt2}(-2)=-\sqrt2$.

The mean is $(2\sqrt2-\sqrt2-\sqrt2)/3=0$, as expected for centered data.

$$
\operatorname{Var}(z)=\frac{(2\sqrt2)^2+(\sqrt2)^2+(\sqrt2)^2}{3}=\frac{8+2+2}{3}=4 .
$$

The answer is **4**.

</details>

## Class Practice 2: Verify that the top eigenvector wins

### Problem

For $S=\begin{pmatrix}3&1\\1&3\end{pmatrix}$ evaluate $w^\top S w$ for the unit
vectors $w=(1,0)^\top$ and $w=\tfrac1{\sqrt2}(1,1)^\top$. Which is larger, and
how does it compare with $\lambda_1$?

<details>
<summary>Solution</summary>

For $w=(1,0)^\top$: $w^\top S w=S_{11}=3$.

For $w=\tfrac1{\sqrt2}(1,1)^\top$:

$$
w^\top S w=\tfrac12(3+1+1+3)=4=\lambda_1 .
$$

The diagonal direction gives $4>3$, and $4$ is the largest value any unit
vector can reach. The answer is **4**.

</details>

## Common Mistakes

### 2.1 Forgetting to center

Without subtracting the mean, the "first component" often just points at the
data mean instead of along the direction of greatest spread.

### 2.2 Forgetting to scale features

Variance depends on units. A feature in millimeters will dominate one in
meters. Standardize features first when units differ (Lesson 6).

### 2.3 Allowing non-unit $w$

Without $\lVert w\rVert=1$ the variance can be made arbitrarily large by
scaling $w$, so the problem has no maximum.

## Key Takeaways

- Center the data, then maximize $w^\top S w$ over unit vectors $w$.
- The solution satisfies $Sw=\lambda w$: principal components are
  eigenvectors of the covariance matrix.
- The variance along component $k$ equals the eigenvalue $\lambda_k$.
- Components are orthogonal; PCA rotates the axes by the eigenbasis.

Next, Lesson 3 turns this derivation into a full algorithm using
eigendecomposition and the SVD.
