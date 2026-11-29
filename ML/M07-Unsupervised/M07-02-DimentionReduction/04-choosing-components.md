# Lesson 4: Choosing the Number of Components $d$
*ML / M07-Unsupervised / M07-02-DimentionReduction*

PCA needs $d$ before it starts. Like $k$ in K-Means
([M07-01 Lesson 2](../M07-01-Clustering/02-choosing-k.md)), there is no label
to tell us the answer, so we use diagnostics. This lesson also covers PCA's
limitations.

## 1. Explained variance ratio

The eigenvalue $\lambda_k$ is the variance captured by component $k$. The
**explained variance ratio** and its running total are

$$
r_k=\frac{\lambda_k}{\sum_{j=1}^{D}\lambda_j},\qquad
R(d)=\sum_{k=1}^{d} r_k .
$$

$R(d)$ is the fraction of total variance kept by the top $d$ components. It
never decreases and reaches $1$ at $d=D$. Equivalently, $1-R(d)$ is the
relative reconstruction error from Lesson 3.

## 2. Rules of thumb

1. **Variance threshold:** the smallest $d$ with $R(d)\ge$ a target such as
   $90\%$ or $95\%$ (use $80\%$ for visualization-style summaries).
2. **Scree plot / elbow:** plot $\lambda_k$ against $k$ and keep the
   components before the curve flattens, the same idea as the elbow method.
3. **Kaiser rule:** on *standardized* data, keep components with
   $\lambda_k>1$ (they explain more than one original feature's worth of
   variance).
4. **Downstream performance:** treat $d$ as a hyperparameter and pick the
   value with the best cross-validated score of the next model.
5. **Fixed by the goal:** $d=2$ or $3$ for plotting.

![Combined chart titled Scree Plot and Cumulative Explained Variance. Blue bars for components 1 to 7 fall quickly from about 45 percent to about 2 percent. An orange line shows the cumulative variance rising from 45 percent to nearly 99 percent. A dashed red line at 90 percent is crossed at component 4, which is circled and labeled first d equals 4 reach 90 percent.](./images/scree-plot.svg)

In the picture, four components keep about $90\%$ of the variance, so the
remaining three can be dropped with little loss.

## 3. Core template

```python
import numpy as np
from sklearn.decomposition import PCA

pca = PCA().fit(X_scaled)                    # keep all components
cum = np.cumsum(pca.explained_variance_ratio_)
d = int(np.searchsorted(cum, 0.95) + 1)      # smallest d with R(d) >= 0.95
print(d, cum[:d])
```

scikit-learn also accepts the threshold directly:
`PCA(n_components=0.95)` keeps just enough components to reach $95\%$.

## 4. Reading example: digits

The scikit-learn digits dataset has $D=64$ pixels per image.

```python
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA

X = load_digits().data
pca = PCA(n_components=0.90).fit(X)
print(pca.n_components_)                     # about 21
```

Twenty-one components, roughly a third of the pixels, retain $90\%$ of the
variance. Neighboring pixels are strongly correlated, so most of the 64
columns are redundant.

## 5. Where PCA fails

- **Variance is not importance.** A high-variance direction can be noise, and
  a low-variance direction can separate the classes. PCA ignores labels.
- **Linear only.** If the data lie on a curve (Swiss roll, concentric circles)
  no straight projection untangles them. Lesson 5 addresses this.
- **Scale sensitive.** Features with large units dominate the variance.
  Standardize first when units differ.
- **Outliers.** A single extreme point can tilt a component, since variance
  is a squared quantity.
- **Interpretability.** Each component mixes all features; names like
  "component 2" carry no meaning without inspecting the loadings.

## Class Practice 1: Pick $d$ from eigenvalues

### Problem

A standardized dataset has eigenvalues $(5,\,3,\,1.5,\,0.3,\,0.2)$. Find the
smallest $d$ that keeps at least $90\%$ of the variance, and say how many
components the Kaiser rule keeps.

<details>
<summary>Solution</summary>

The total is $5+3+1.5+0.3+0.2=10$.

$$
R(1)=0.5,\quad R(2)=0.8,\quad R(3)=0.95 .
$$

$R(2)<0.9\le R(3)$, so $d=3$. Kaiser keeps $\lambda_k>1$: the values
$5,3,1.5$, which is also $3$ components.

The answer is **$d=3$** for both rules.

</details>

## Class Practice 2: Reconstruction error vs. $d$

### Problem

On the digits data, fit PCA with all components. For $d\in\{2,5,10,20,40\}$
compute the mean squared reconstruction error of the first $d$ components and
check it equals the sum of the discarded variances.

Starter code:

```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA

X = load_digits().data
# TODO: for each d, reconstruct with the first d components
```

<details>
<summary>Solution</summary>

```python
import numpy as np
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA

X = load_digits().data
pca = PCA().fit(X)
mu, comps = pca.mean_, pca.components_

for d in [2, 5, 10, 20, 40]:
    W = comps[:d].T
    Xhat = (X - mu) @ W @ W.T + mu
    mse = np.mean(np.sum((X - Xhat) ** 2, axis=1))
    # sklearn variances use the n-1 divisor
    rest = pca.explained_variance_[d:].sum() * (len(X) - 1) / len(X)
    print(d, round(mse, 3), round(rest, 3))
```

The two columns agree for every $d$, and the error shrinks quickly at first,
then slowly: the same elbow shape as the scree plot.

</details>

## Common Mistakes

### 4.1 Choosing $d$ on the test set

Pick $d$ using training data (or cross-validation), never the test set.

### 4.2 Reading $R(d)$ as accuracy

$90\%$ retained variance does not mean $90\%$ of the information needed for a
task. Always check the downstream metric.

### 4.3 Skipping standardization

Without it the scree plot reflects units, not structure.

## Key Takeaways

- $R(d)=\sum_{k\le d}\lambda_k/\sum_j\lambda_j$ measures retained variance.
- Choose $d$ by a variance threshold, the scree elbow, or cross-validated
  downstream performance.
- PCA is linear, scale-sensitive, outlier-sensitive, and label-blind.

Next, Lesson 5 introduces nonlinear methods (t-SNE and UMAP) for data that a
straight projection cannot unfold.
