# Lesson 5: Nonlinear Methods: t-SNE and UMAP
*ML / M07-Unsupervised / M07-02-DimentionReduction*

PCA can only rotate and drop axes. When data lie on a **curved** surface, a
flat projection overlaps points that are actually far apart along the surface.
This lesson introduces manifold learning and the two most common methods for
2-D visualization: **t-SNE** and **UMAP**.

## 1. The manifold idea

A **manifold** is a curved surface that looks flat locally. A sheet of paper
rolled into a spiral (the "Swiss roll") lives in 3-D, but is intrinsically
2-D: two nearby points on the sheet are near in 3-D, while points on
different layers may be close in 3-D yet far along the sheet.

```text
Swiss roll in 3-D:           What we want (unrolled):

   ~~~~~~@                    @-----------------@
  ~~~~@~~~   PCA squashes     |  layers stay      |
 ~~~@~~~~    layers together  |  separated        |
                              @-----------------@
```

Nonlinear methods preserve **local neighborhoods**: points that are neighbors
in $\mathbb{R}^D$ should stay neighbors in the low-dimensional map.

## 2. t-SNE in three steps

**t-distributed Stochastic Neighbor Embedding** builds two probability
distributions over pairs of points and makes them match.

1. **High-dimensional similarities.** For each point $i$, a Gaussian turns
   distances into the probability that $j$ is its neighbor:

$$
p_{j\mid i}=\frac{\exp\!\big(-\lVert x_i-x_j\rVert^2/2\sigma_i^2\big)}
{\sum_{k\ne i}\exp\!\big(-\lVert x_i-x_k\rVert^2/2\sigma_i^2\big)} .
$$

   The width $\sigma_i$ is set so each point has a target **perplexity**
   (roughly the effective number of neighbors, typically $5$ to $50$).

2. **Low-dimensional similarities.** Place points $y_i\in\mathbb{R}^2$ and use
   a heavy-tailed Student-$t$ kernel:

$$
q_{ij}=\frac{(1+\lVert y_i-y_j\rVert^2)^{-1}}
{\sum_{k\ne l}(1+\lVert y_k-y_l\rVert^2)^{-1}} .
$$

   Heavy tails let moderately distant points sit far apart, which keeps
   clusters from crowding together.

3. **Optimize.** Move the $y_i$ by gradient descent to minimize the KL
   divergence between the two distributions:

$$
\mathrm{KL}(P\,\Vert\,Q)=\sum_{i\ne j}p_{ij}\log\frac{p_{ij}}{q_{ij}} .
$$

## 3. UMAP in one paragraph

**UMAP** also builds a weighted $k$-nearest-neighbor graph in the original
space, then finds a low-dimensional layout whose graph is as similar as
possible (a cross-entropy objective). Compared with t-SNE it is usually
**faster**, scales to larger datasets, and tends to preserve more **global**
structure. Its main knobs are `n_neighbors` (local vs. global focus) and
`min_dist` (how tightly points pack).

## 4. Comparison

| | PCA | t-SNE | UMAP |
|---|---|---|---|
| Type | linear | nonlinear | nonlinear |
| Speed | very fast | slow | fast |
| Deterministic | yes | no (random init) | mostly no |
| New data (`transform`) | yes | no | yes (fitted model) |
| Preserves | global variance | local neighbors | local + some global |
| Typical use | preprocessing, compression | 2-D visualization | visualization, preprocessing |

## 5. Core template

```python
from sklearn.manifold import TSNE
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

# common trick: PCA first to ~50 dims for speed and denoising
X50 = PCA(n_components=50).fit_transform(X)
Y = TSNE(n_components=2, perplexity=30, init="pca",
         random_state=0).fit_transform(X50)

plt.scatter(Y[:, 0], Y[:, 1], c=labels, s=8, cmap="tab10")
```

UMAP lives in a separate package (`pip install umap-learn`):

```python
import umap
Y = umap.UMAP(n_neighbors=15, min_dist=0.1, random_state=0).fit_transform(X50)
```

## 6. How to read these plots

- **Clusters are meaningful; sizes and gaps are not.** t-SNE can expand a
  dense cluster and shrink a sparse one, so cluster area says nothing about
  variance.
- **Distances between clusters are unreliable.** Two clusters drawn far apart
  may not be farther in the original space than two drawn close.
- **Perplexity changes the picture.** Always try several values, for example
  $5,30,50$.
- **Different seeds give different layouts.** A real structure appears in all
  of them.
- **Do not use them as features** for a final model without care: t-SNE has
  no `transform` for new points and its axes have no meaning.

## Class Practice 1: Choose the method

### Problem

For each task, pick PCA or t-SNE/UMAP and say why.

1. Compress 10,000 features to 100 before training a linear model.
2. Draw a 2-D map of single-cell gene-expression profiles to look for cell
   types.
3. Reduce new incoming data with the same transformation learned on training
   data, in a fast production service.

<details>
<summary>Solution</summary>

1. **PCA.** Fast, deterministic, invertible, and variance preservation suits
   compression.
2. **t-SNE or UMAP.** The goal is to reveal local cluster structure that may be
   nonlinear.
3. **PCA** (or a fitted UMAP model). It has a cheap, stable `transform`; t-SNE
   cannot embed new points without refitting.

</details>

## Class Practice 2: Compare PCA and t-SNE on digits

### Problem

Embed the 64-D digits data into 2-D with PCA and with t-SNE
(`perplexity=30`). Color points by digit label. Which method separates the ten
classes better, and why?

Starter code:

```python
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE

X, y = load_digits(return_X_y=True)
# TODO: two scatter plots side by side
```

<details>
<summary>Solution</summary>

```python
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE

X, y = load_digits(return_X_y=True)
Zp = PCA(n_components=2).fit_transform(X)
Zt = TSNE(n_components=2, perplexity=30, init="pca",
          random_state=0).fit_transform(X)

fig, ax = plt.subplots(1, 2, figsize=(11, 5))
for a, Z, name in zip(ax, [Zp, Zt], ["PCA", "t-SNE"]):
    a.scatter(Z[:, 0], Z[:, 1], c=y, s=8, cmap="tab10")
    a.set_title(name)
plt.show()
```

PCA shows heavy overlap because two directions capture only about $29\%$ of the
variance and digit classes differ along curved, nonlinear structure. t-SNE
forms ten fairly distinct islands since it preserves local neighborhoods,
where images of the same digit are neighbors.

</details>

## Common Mistakes

### 5.1 Interpreting cluster size or spacing

These are artifacts of the optimization, not measurable properties.

### 5.2 Running t-SNE once with defaults

Vary perplexity and seed before concluding anything.

### 5.3 Running t-SNE on raw high-dimensional data

It is slow and noisy; reduce to about $50$ dimensions with PCA first.

## Key Takeaways

- Real data often lie on a low-dimensional **manifold**; linear projections
  can overlap its folds.
- t-SNE and UMAP preserve **local** neighborhoods and are mainly for
  visualization.
- Read the plots qualitatively: clusters yes, sizes and gaps no.
- PCA remains the default for compression and preprocessing.

Next, Lesson 6 combines scaling, PCA, and a classifier into one pipeline.
