# Lesson 1: Why Reduce Dimensions?
*ML / M07-Unsupervised / M07-02-DimentionReduction*

Real datasets often have tens, hundreds, or thousands of features per sample.
**Dimension reduction** compresses each sample from $D$ features to
$d \ll D$ features while keeping as much useful structure as possible. This
lesson explains why that is needed and what the main families of methods are.

## 1. The problem: too many features

Let the data be a matrix $X\in\mathbb{R}^{n\times D}$: $n$ samples (rows) and
$D$ features (columns). High $D$ causes four practical problems:

- **Visualization:** we can only plot 2-D or 3-D.
- **Computation and memory:** cost grows with $D$ for almost every model.
- **Overfitting:** more features than samples lets a model memorize noise.
- **Redundancy:** many features are correlated (height in cm and in inches),
  so they carry the same information several times.

Dimension reduction is **unsupervised**: it uses only $X$, never labels,
exactly like clustering in [M07-01](../M07-01-Clustering/README.md).

## 2. The curse of dimensionality

As $D$ grows, space becomes strange and distance-based methods break down.

**Volume concentrates in the corners.** A unit cube in $D$ dimensions has
volume $1$, but the inscribed ball of radius $0.5$ has volume

$$
V_D=\frac{\pi^{D/2}}{\Gamma(D/2+1)}\,(0.5)^D \;\longrightarrow\; 0
\quad\text{as } D\to\infty .
$$

Almost all of the cube's volume lies far from the center.

**Distances become similar.** For random points in a high-dimensional cube the
nearest and farthest neighbors have almost the same distance:

$$
\frac{d_{\max}-d_{\min}}{d_{\min}}\;\longrightarrow\;0 .
$$

K-Means and k-NN rely on "near" vs. "far", so they lose their signal.

**Data becomes sparse.** To keep the same density of samples, the number of
samples must grow **exponentially** in $D$. With $10$ bins per feature, covering
$D=2$ needs $10^2$ cells, but $D=10$ needs $10^{10}$.

## 3. Two ways to reduce dimensions

```text
Feature selection:   keep a SUBSET of the original columns
                     [age, income, height, shoe_size] -> [age, income]

Feature extraction:  build NEW columns from combinations of the old ones
                     [age, income, height, shoe_size] -> [z1, z2]
                     where z1 = 0.6*age + 0.8*income + ...
```

| | Feature selection | Feature extraction |
|---|---|---|
| New features | original columns | new combinations |
| Interpretable | yes | usually harder |
| Examples | variance threshold, Lasso | PCA, t-SNE, UMAP, autoencoders |

This module focuses on **feature extraction**.

## 4. The projection idea

Most methods look for a map $f:\mathbb{R}^D\to\mathbb{R}^d$. The simplest
choice is a **linear projection**: pick $d$ directions and record how far each
sample goes along each one.

![A scatter plot of twelve blue points that slope upward from lower left to upper right. A solid red line labeled PC1, max variance, runs along the long axis of the cloud. A dashed purple horizontal line labeled poor direction runs along the bottom. Short green dashed segments from several points to the red line show the distance lost by projecting onto it.](./images/pca-projection.svg)

Projecting onto the red line keeps the points **spread out**, so we can still
tell samples apart. Projecting onto the purple line squashes them together and
destroys information. The core question of the next lessons is: **which
directions should we keep?**

## 5. Linear vs. nonlinear structure

- **Linear methods** (PCA) assume the data lie near a flat subspace (a line or
  plane inside $\mathbb{R}^D$).
- **Nonlinear methods** (t-SNE, UMAP) allow the data to lie on a curved
  surface, called a **manifold**, such as a rolled-up sheet ("Swiss roll").

We study the linear case first because it has a clean closed-form answer.

## Class Practice 1: Redundant features

### Problem

A dataset has three features per house: area in $\text{m}^2$, area in
$\text{ft}^2$ (exactly $10.76\times$ the first), and number of rooms. Is the
data really 3-dimensional? What would a good 2-D representation be?

<details>
<summary>Solution</summary>

The $\text{ft}^2$ column is a fixed multiple of the $\text{m}^2$ column, so the
points lie on a **2-D plane** inside $\mathbb{R}^3$. The intrinsic dimension is
$2$.

A lossless 2-D representation keeps (area, rooms) and drops the redundant
column (feature selection), or uses $z_1\propto$ area and $z_2=$ rooms
(feature extraction).

The answer is **2 dimensions**, with no information lost.

</details>

## Class Practice 2: Distances in high dimension

### Problem

Draw $n=500$ random points uniformly from $[0,1]^D$. For $D\in\{2,10,100,1000\}$
compute the ratio $(d_{\max}-d_{\min})/d_{\min}$ between one reference point
and all others. Describe the trend.

Starter code:

```python
import numpy as np

rng = np.random.default_rng(0)
for D in [2, 10, 100, 1000]:
    X = rng.random((500, D))
    # TODO: distances from X[0] to X[1:], then the ratio
```

<details>
<summary>Solution</summary>

```python
import numpy as np

rng = np.random.default_rng(0)
for D in [2, 10, 100, 1000]:
    X = rng.random((500, D))
    d = np.linalg.norm(X[1:] - X[0], axis=1)
    print(D, (d.max() - d.min()) / d.min())
```

The ratio falls from well above $1$ at $D=2$ to a few hundredths at
$D=1000$: nearest and farthest neighbors become almost equally far. This is why
distance-based methods degrade, and why reducing $D$ first can help.

</details>

## Common Mistakes

### 1.1 Confusing reduction with selection

PCA components are **mixtures** of all original features, not a subset of
them. Do not read "component 1" as "feature 1".

### 1.2 Thinking fewer dimensions is always better

Reduction discards information. Too aggressive a cut hurts downstream accuracy;
Lesson 4 shows how to choose $d$.

## Key Takeaways

- Dimension reduction maps $D$ features to $d\ll D$ without using labels.
- High $D$ causes sparsity, near-equal distances, overfitting, and cost.
- Selection keeps original columns; extraction builds new ones.
- A good projection keeps the samples **spread out**.

Next, Lesson 2 turns "keep the spread" into a precise objective and derives
PCA's first principal component.
