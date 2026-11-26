# M07-01 - Clustering
*ML / M07-Unsupervised / M07-01-Clustering*

This folder contains the clustering section of the unsupervised learning
module.

## Course Goals

In this module, we will learn:

1. How K-Means groups samples and why its loop always converges.
2. How to choose the number of clusters $k$.
3. How to initialize centroids to avoid poor local minima.
4. How to chain K-Means, initialization, and silhouette into one pipeline, and how scikit-learn replaces the hand-written code.

## Lessons

1. [01-kmeans-algorithm-and-convergence.md](./01-kmeans-algorithm-and-convergence.md)
   The inertia objective, Lloyd's algorithm, and the convergence argument.
2. [02-choosing-k.md](./02-choosing-k.md)
   Elbow method, silhouette score, and other ways to pick $k$.
3. [03-centroid-initialization.md](./03-centroid-initialization.md)
   Random starts, multiple restarts, and K-Means++.
4. [04-putting-it-together.md](./04-putting-it-together.md)
   Hand-built end-to-end pipeline, then the same with scikit-learn.

More lessons can be added later as the course grows.
