# Lesson 0: Introduction to Unsupervised Learning
*ML / M07 — Unsupervised Learning*

This lesson explains what unsupervised learning is, why we need it, how it
differs from supervised learning, and the two families of methods the rest of
this module covers: clustering and dimension reduction.

## 1. What is unsupervised learning?

In unsupervised learning we are given only inputs:

$$
\mathcal D=\{x_1,x_2,\ldots,x_n\},\qquad x_i\in\mathbb R^d,
$$

with **no target** $y_i$. The goal is not to predict something, but to
**discover structure** in the data itself: groups, patterns, directions of
variation, or a compact representation.

![Two side-by-side panels. The left panel, titled "Supervised: (x, y) pairs", shows ten points in two colors, blue in the upper left and orange in the lower right, separated by a dashed line, captioned "Colors are given labels; learn the boundary". The right panel, titled "Unsupervised: only x", shows the same ten points all in gray, with a green dashed ellipse around the upper-left group and a red dashed ellipse around the lower-right group, captioned "No labels; discover the structure yourself".](./images/supervised-vs-unsupervised.svg)

## 2. Why do we need it?

1. **Labels are expensive.** Labeling needs experts, time, and money (medical
   images, legal documents), while raw data is cheap and plentiful.
2. **We often do not know the answer in advance.** Customer segments, topics
   in a corpus, or types of cells are things we want to *find*, not things
   someone already named.
3. **Raw data is high-dimensional and noisy.** Hundreds of features are hard
   to visualize, slow to process, and cause overfitting. We need a compact
   representation first.
4. **It supports other tasks.** Clusters and low-dimensional features are
   used for preprocessing, anomaly detection, data compression, and
   pre-training before a supervised model.

## 3. The most important difference from supervised learning

| | Supervised | Unsupervised |
|---|---|---|
| Data | $(x_i, y_i)$ | $x_i$ only |
| Goal | Predict $y$ from $x$ | Find structure in $x$ |
| Feedback | Loss against the true label | None: no ground truth |
| Evaluation | Test accuracy, MSE, ... | Indirect: internal metrics, visual checks, downstream use |

**The key difference is the absence of labels, and therefore the absence of
a ground-truth answer.** In supervised learning, a loss such as
$\sum_i (y_i-\hat y_i)^2$ tells us exactly how wrong we are. In unsupervised
learning there is no "correct" output to compare with, so:

- the result depends on the **assumptions** we choose (distance metric,
  number of clusters, number of components);
- "good" is defined by a criterion we pick (compactness, variance preserved),
  and judging it often needs domain knowledge.

## 4. Two common families of methods

```text
Unsupervised learning
├── Clustering            : group similar samples   (n samples -> k groups)
└── Dimension reduction   : compress the features   (d features -> m < d)
```

### 4.1 Clustering

Partition samples into groups so that points in the same group are similar and
points in different groups are different. Each sample gets a **group id**.

- Examples: customer segmentation, grouping news articles, image
  segmentation.
- Typical algorithms: K-Means, hierarchical clustering, DBSCAN, Gaussian
  mixture models.
- Core question: *how do we measure similarity, and how many groups are
  there?*

### 4.2 Dimension reduction

Map each $x_i\in\mathbb R^d$ to a shorter vector $z_i\in\mathbb R^m$ with
$m<d$, keeping as much useful information as possible. Each sample gets a
**new, shorter representation**.

- Examples: visualizing data in 2D, removing redundant features,
  compressing images, denoising.
- Typical algorithms: PCA (linear), t-SNE and UMAP (nonlinear, mainly for
  visualization), autoencoders.
- Core question: *what information do we keep, and what do we throw away?*

### 4.3 Side-by-side

| | Clustering | Dimension reduction |
|---|---|---|
| Changes | Which **group** a sample belongs to | How many **features** a sample has |
| Output | Discrete label $c_i\in\{1,\ldots,k\}$ | Vector $z_i\in\mathbb R^m$ |
| Typical use | Discover groups | Visualize, compress, denoise |

The two are often combined: reduce dimension with PCA first, then cluster in
the low-dimensional space.

## Key Takeaways

- Unsupervised learning works on inputs $x$ only, with no labels $y$.
- We need it because labels are costly, structure is unknown, and raw data
  is high-dimensional.
- The most important difference from supervised learning: **no ground-truth
  target**, so results rely on our assumptions and indirect evaluation.
- Clustering groups samples; dimension reduction shrinks the features.

Next, we start with clustering in [M07-01-Clustering](./M07-01-Clustering/),
and then move on to [M07-02-DimentionReduction](./M07-02-DimentionReduction/).
