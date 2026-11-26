# Lesson 3: Initializing Centroids — Random Starts and K-Means++
*ML / M07 — Unsupervised Learning*

K-Means converges only to a **local** minimum (Lesson 1), so the starting
centroids decide which minimum we reach. This lesson covers how to start
well.

## 1. Why initialization matters

Consider three tight groups $A$, $B$, $C$ along a line. If two initial
centroids land inside $A$ and only one is placed between $B$ and $C$, K-Means
splits $A$ in two and merges $B$ and $C$. The loop then converges happily:
no step improves $J$, but the answer is poor. Bad starts can also be
slower, needing many more iterations.

## 2. Simple strategies

- **Forgy (random samples):** pick $k$ distinct data points as the initial
  centroids. Fast and simple, but two picks can land in the same group.
- **Random partition:** assign every sample a random cluster, then compute
  the means. All centroids start near the global mean, which tends to be
  a weak start.
- **Multiple restarts:** run the whole algorithm several times with
  different seeds and keep the result with the lowest inertia $J$. This is
  the `n_init` parameter in scikit-learn.

## 3. K-Means++: spread the centroids out

K-Means++ picks centroids one by one, favoring points **far from the
centroids already chosen**.

1. Choose the first centroid $\mu_1$ uniformly at random from the samples.
2. For each sample $x$, let $D(x)$ be the distance to its **nearest**
   already-chosen centroid.
3. Choose the next centroid from the samples with probability

$$
P(x)=\frac{D(x)^2}{\sum_{x'}D(x')^2}.
$$

4. Repeat steps 2–3 until $k$ centroids are chosen, then run Lloyd's
   algorithm as usual.

Why squared distance? Far points get a much higher chance, yet it stays
random, so a single outlier does not always win. A chosen sample has
$D=0$, so it cannot be picked twice.

**Guarantee:** the expected inertia after K-Means++ seeding is within a
factor $O(\log k)$ of the optimal $J$, even before any Lloyd iteration.
Plain random seeding has no such bound. In practice K-Means++ also reduces
the number of iterations.

## 4. Guided practice: implement K-Means++ initialization

Build `kmeans_pp_init(X, k, seed=0)` in four small steps. Fill in each
`TODO`, run the check after it, then open the solution only if you are stuck.
`X` has shape `(n, d)`; the function returns an array of shape `(k, d)`.

### Step 1: Pick the first centroid uniformly

```python
import numpy as np

def kmeans_pp_init(X, k, seed=0):
    rng = np.random.default_rng(seed)
    centers = []
    # TODO: choose one random row of X and append it to centers
    return np.array(centers)
```

<details>
<summary>Hint</summary>

`rng.integers(n)` returns a random index in `[0, n)`.

</details>

<details>
<summary>Solution</summary>

```python
centers = [X[rng.integers(len(X))]]
```

</details>

### Step 2: Compute $D(x)^2$ for every sample

$D(x)^2$ is the squared distance from $x$ to its **nearest** chosen centroid.
Write it as a helper:

```python
def nearest_sq_dist(X, centers):
    # TODO: return an array of shape (n,)
    pass
```

Check:

```python
X = np.array([[0.], [1.], [10.]])
print(nearest_sq_dist(X, [np.array([0.])]))   # expect [0. 1. 100.]
```

<details>
<summary>Hint</summary>

For one centroid `c`, `((X - c) ** 2).sum(axis=1)` gives all $n$ squared
distances. Do that for every centroid, then take the element-wise minimum
across centroids.

</details>

<details>
<summary>Solution</summary>

```python
def nearest_sq_dist(X, centers):
    return np.min([((X - c) ** 2).sum(axis=1) for c in centers], axis=0)
```

</details>

### Step 3: Turn distances into probabilities and sample

Inside the loop, compute $P(x)=D(x)^2/\sum D(x')^2$ and draw one index with
those probabilities.

```python
    for _ in range(k - 1):
        d2 = nearest_sq_dist(X, centers)
        # TODO: probs = ...
        # TODO: idx = ...   (sample an index according to probs)
        # TODO: append X[idx] to centers
```

Check with the Class Practice 3 data: with $X=\{0,1,10\}$ and the first
centroid fixed at $0$, `probs` must be `[0, 1/101, 100/101]`.

<details>
<summary>Hint</summary>

`rng.choice(len(X), p=probs)` draws an index with the given probabilities.
A point that is already a centroid has $D=0$, so it is never drawn again.

</details>

### Step 4: Put it together and test it

<details>
<summary>Full solution</summary>

```python
import numpy as np

def nearest_sq_dist(X, centers):
    return np.min([((X - c) ** 2).sum(axis=1) for c in centers], axis=0)

def kmeans_pp_init(X, k, seed=0):
    rng = np.random.default_rng(seed)
    centers = [X[rng.integers(len(X))]]                  # step 1
    for _ in range(k - 1):
        d2 = nearest_sq_dist(X, centers)                 # step 2: D(x)^2
        probs = d2 / d2.sum()                            # step 3
        centers.append(X[rng.choice(len(X), p=probs)])
    return np.array(centers)
```

</details>

Test it: on three well-separated blobs, K-Means++ should place one centroid
in each blob far more often than Forgy (random samples) does.

```python
from sklearn.datasets import make_blobs
X, y = make_blobs(n_samples=300, centers=3, cluster_std=0.5, random_state=1)

def one_per_blob(centers):
    # TODO: True if the k centroids are nearest to k different true blobs
    # hint: for each centroid find the blob label of its nearest sample in X
    pass

trials = 200
pp = sum(one_per_blob(kmeans_pp_init(X, 3, seed=s)) for s in range(trials))
rng = np.random.default_rng(0)
forgy = sum(one_per_blob(X[rng.choice(len(X), 3, replace=False)]) for _ in range(trials))
print("k-means++:", pp / trials, " forgy:", forgy / trials)
```

Expected: K-Means++ is close to $1.0$, Forgy is about $0.2$ to $0.3$
(random picks collide in the same blob often).

<details>
<summary>Solution for <code>one_per_blob</code></summary>

```python
def one_per_blob(centers):
    labels = [y[np.argmin(((X - c) ** 2).sum(axis=1))] for c in centers]
    return len(set(labels)) == len(centers)
```

</details>

In scikit-learn this is the default:

```python
from sklearn.cluster import KMeans
km = KMeans(n_clusters=3, init="k-means++", n_init=10, random_state=0).fit(X)
```

`n_init=10` combines both ideas: ten K-Means++ starts, keeping the best $J$.

## Class Practice 3: K-Means++ probabilities

### Problem

One-dimensional samples $\{0,1,10\}$. The first centroid chosen is $0$. What
is the probability that K-Means++ picks $10$ as the second centroid?

<details>
<summary>Solution</summary>

Distances to the nearest chosen centroid ($0$): $D(0)=0$, $D(1)=1$,
$D(10)=10$. So $D^2=0,\,1,\,100$ and the sum is $101$.

$$
P(10)=\frac{100}{101}\approx 0.99 .
$$

The answer is **$100/101$**. Plain random seeding would give only $1/3$
(or $1/2$ among the two non-chosen points), so K-Means++ very likely picks
the far-away point, spreading the centroids.

</details>

## Common Mistakes

### 3.1 Running K-Means once

One run can land in a poor local minimum. Use several restarts and keep the
lowest $J$.

### 3.2 Comparing restarts by labels

Cluster ids are arbitrary (cluster "0" in one run may be cluster "2" in
another). Compare runs by inertia, not by label numbers.

## Key Takeaways

- Initialization decides which local minimum K-Means reaches.
- Random starts can place two centroids in the same group; use **multiple
  restarts** and keep the lowest inertia.
- **K-Means++** samples new centroids with probability $\propto D(x)^2$,
  spreading them out, with an $O(\log k)$ guarantee on expected inertia.
- It is the scikit-learn default; combine it with `n_init`.

You now know how K-Means works, how to pick $k$, and how to start it well.
[Lesson 4](./04-putting-it-together.md) chains all three into one pipeline.
