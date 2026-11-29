# Lesson 3: PCA Algorithm: Eigendecomposition and SVD
*ML / M07-Unsupervised / M07-02-DimentionReduction*

Lesson 2 showed that principal components are eigenvectors of the covariance
matrix. This lesson turns that into a step-by-step algorithm, shows how the
**SVD** computes the same result more stably, and explains how to project and
reconstruct data.

## 1. The algorithm (eigendecomposition route)

Input: data $X\in\mathbb{R}^{n\times D}$, target dimension $d$.

1. **Center:** $\mu=\frac1n\sum_i x_i$, then $X_c=X-\mu$.
2. **Covariance:** $S=\frac1n X_c^\top X_c$ (or $\frac1{n-1}$; the directions
   are identical).
3. **Eigendecompose:** $S=W\Lambda W^\top$ with
   $\Lambda=\operatorname{diag}(\lambda_1\ge\cdots\ge\lambda_D)$.
4. **Keep the top $d$ columns:** $W_d=[w_1,\dots,w_d]\in\mathbb{R}^{D\times d}$.
5. **Project:** $Z=X_c\,W_d\in\mathbb{R}^{n\times d}$.

Each row of $Z$ is the new $d$-dimensional representation of a sample; its
entries are called **scores**, and the columns of $W_d$ are the
**loadings** (or components).

## 2. Reconstruction

To map back to the original space, use the transpose (since
$W_d^\top W_d=I$) and add the mean:

$$
\hat X = Z\,W_d^\top+\mu .
$$

The information lost is exactly the part of $X_c$ outside the span of
$W_d$. The mean squared **reconstruction error** equals the sum of the
discarded eigenvalues:

$$
\frac1n\sum_{i=1}^n\lVert x_i-\hat x_i\rVert^2=\sum_{k=d+1}^{D}\lambda_k .
$$

So "maximize retained variance" and "minimize reconstruction error" are the
**same** problem. Both views describe PCA.

## 3. The SVD route

Forming $X_c^\top X_c$ squares the condition number and costs $O(nD^2)$,
which is wasteful when $D$ is large. The **singular value decomposition** works
directly on $X_c$:

$$
X_c = U\,\Sigma\,V^\top,
$$

with $U\in\mathbb{R}^{n\times r}$ and $V\in\mathbb{R}^{D\times r}$ having
orthonormal columns, and $\Sigma=\operatorname{diag}(\sigma_1\ge\sigma_2\ge\cdots)$.

Plug into the covariance:

$$
S=\frac1n X_c^\top X_c=\frac1n V\Sigma^\top U^\top U\Sigma V^\top
=V\,\frac{\Sigma^2}{n}\,V^\top .
$$

This is an eigendecomposition of $S$, so:

| PCA quantity | From the SVD |
|---|---|
| Principal directions $w_k$ | columns of $V$ |
| Eigenvalues $\lambda_k$ | $\sigma_k^2/n$ |
| Scores $Z=X_cW_d$ | $U_d\Sigma_d$ (first $d$ columns) |

In practice, libraries (including scikit-learn) use the SVD.

```text
        X_c   =    U      x    Sigma    x    V^T
      (n x D)    (n x r)     (r x r)       (r x D)
                              |
                keep top d singular values
                              v
        Z = U_d * Sigma_d      (n x d)   <-- the reduced data
```

## 4. Core template

```python
import numpy as np

def pca_fit(X, d):
    mu = X.mean(axis=0)
    Xc = X - mu
    U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
    W = Vt[:d].T                         # D x d, principal directions
    var = s**2 / len(X)                  # eigenvalues of covariance
    return mu, W, var

def pca_transform(X, mu, W):
    return (X - mu) @ W                  # n x d scores

def pca_inverse(Z, mu, W):
    return Z @ W.T + mu                  # back to D dims
```

The sign of each component is arbitrary ($w$ and $-w$ are both valid), so do
not be surprised if two implementations disagree by a sign.

## Reading Example: PCA on a 2-D cloud

```python
import numpy as np

rng = np.random.default_rng(0)
t = rng.normal(size=200)
X = np.column_stack([t, 0.5 * t]) + 0.1 * rng.normal(size=(200, 2))

mu, W, var = pca_fit(X, d=1)
Z = pca_transform(X, mu, W)
Xhat = pca_inverse(Z, mu, W)

print("direction:", W.ravel())             # about +-(0.89, 0.45)
print("variance :", var)                   # first is much larger
print("recon MSE:", np.mean(np.sum((X - Xhat)**2, axis=1)))
```

The data lie near the line $x_2=0.5x_1$, so the first direction is
$\approx(2,1)/\sqrt5=(0.89,0.45)$. The reconstruction MSE is about the size of
the **second** variance, matching the identity in Section 2.

## Class Practice 1: Eigenvalues from singular values

### Problem

A centered dataset with $n=4$ samples has singular values
$\sigma=(4,\,2)$. What are the PCA variances $\lambda_k$, and what fraction of
total variance does the first component carry?

<details>
<summary>Solution</summary>

$\lambda_k=\sigma_k^2/n$, so $\lambda_1=16/4=4$ and $\lambda_2=4/4=1$.

$$
\frac{\lambda_1}{\lambda_1+\lambda_2}=\frac{4}{5}=0.8 .
$$

The answer is **$\lambda=(4,1)$, and 80%**.

</details>

## Class Practice 2: Implement PCA and compare with scikit-learn

### Problem

Using `pca_fit` and `pca_transform` above, reduce the 4-D Iris data to 2-D.
Verify that your variances match `sklearn.decomposition.PCA` (up to the
$n$ vs. $n-1$ divisor) and that the components agree up to sign.

Starter code:

```python
from sklearn.datasets import load_iris
from sklearn.decomposition import PCA

X = load_iris().data
# TODO: your PCA with d=2, then compare with sklearn
```

<details>
<summary>Solution</summary>

```python
import numpy as np
from sklearn.datasets import load_iris
from sklearn.decomposition import PCA

X = load_iris().data
mu, W, var = pca_fit(X, d=2)
Z = pca_transform(X, mu, W)

sk = PCA(n_components=2).fit(X)
print(var[:2] * len(X) / (len(X) - 1))   # sklearn divides by n-1
print(sk.explained_variance_)
print(np.allclose(np.abs(W.T), np.abs(sk.components_)))  # True
```

After converting divisors, the variances match (about $4.23$ and $0.24$), and
the components match up to sign.

</details>

## Common Mistakes

### 3.1 Using `eig` on a non-symmetric matrix

Use `np.linalg.eigh` for symmetric $S$ (real, sorted ascending), or just use
the SVD. Plain `eig` may return complex values or unsorted order.

### 3.2 Forgetting to sort eigenvalues

`eigh` returns eigenvalues in **ascending** order; reverse them to put the
largest first.

### 3.3 Fitting on test data

Compute $\mu$ and $W$ on the **training** set only, then apply
`pca_transform` to test data with the same $\mu$ and $W$.

## Key Takeaways

- PCA = center, then eigendecompose $S$ (or SVD $X_c$), keep top $d$ directions.
- Scores are $Z=X_cW_d$; reconstruction is $ZW_d^\top+\mu$.
- Retained variance is $\sum_{k\le d}\lambda_k$ and reconstruction error is
  $\sum_{k>d}\lambda_k$: the same objective seen two ways.
- With the SVD, $\lambda_k=\sigma_k^2/n$ and $V$ holds the directions.

Next, Lesson 4 asks the practical question: how many components $d$ should we
keep?
