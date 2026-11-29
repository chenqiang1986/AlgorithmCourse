# M07-02 - Dimension Reduction
*ML / M07-Unsupervised / M07-02-DimentionReduction*

This folder contains the dimension reduction section of the unsupervised
learning module.

## Course Goals

In this module, we will learn:

1. Why high-dimensional data is hard to work with, and what dimension reduction tries to preserve.
2. How PCA finds the directions of maximum variance.
3. How to compute PCA with the covariance matrix and the SVD.
4. How to choose the number of components $d$ with explained variance and the scree plot.
5. How nonlinear methods (t-SNE, UMAP) differ from PCA and when to use each.
6. How to chain scaling, PCA, and a downstream model into one pipeline, and how scikit-learn replaces the hand-written code.

## Lessons

1. [01-why-reduce-dimensions.md](./01-why-reduce-dimensions.md)
   The curse of dimensionality, feature selection vs. feature extraction, and the projection idea.
2. [02-pca-maximum-variance.md](./02-pca-maximum-variance.md)
   Centering, projection, the variance objective, and the first principal component.
3. [03-pca-eigen-and-svd.md](./03-pca-eigen-and-svd.md)
   Covariance eigendecomposition, SVD, and the full PCA algorithm.
4. [04-choosing-components.md](./04-choosing-components.md)
   Explained variance ratio, scree plot, reconstruction error, and PCA's limits.
5. [05-nonlinear-methods-tsne-umap.md](./05-nonlinear-methods-tsne-umap.md)
   Manifolds, t-SNE, UMAP, and how to read their plots.
6. [06-putting-it-together.md](./06-putting-it-together.md)
   Hand-built PCA, then the same with scikit-learn and a downstream classifier.

More lessons can be added later as the course grows.
