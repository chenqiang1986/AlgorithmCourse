# Lesson 1: K-Means — The Algorithm and Why It Converges
*ML / M07 — Unsupervised Learning*

K-Means is the most widely used clustering algorithm. This lesson defines its
objective, shows the two-step loop (Lloyd's algorithm), and proves that the
loop always stops.

## 1. The goal

Given samples $x_1,\ldots,x_n\in\mathbb R^d$ and a number $k$, split the
samples into $k$ groups $C_1,\ldots,C_k$, each represented by a **centroid**
$\mu_j\in\mathbb R^d$. A good grouping has every sample close to its own
centroid. K-Means minimizes the **inertia** (within-cluster sum of squares):

$$
J(C,\mu)=\sum_{j=1}^{k}\sum_{x_i\in C_j}\lVert x_i-\mu_j\rVert_2^2 .
$$

Finding the global minimum of $J$ is NP-hard, so K-Means uses a fast
iterative heuristic.

## 2. The algorithm (Lloyd's algorithm)

1. **Initialize** $k$ centroids $\mu_1,\ldots,\mu_k$ (see Lesson 3).
2. **Assignment step:** put each sample in the cluster of its nearest
   centroid:

$$
c_i=\arg\min_{j}\lVert x_i-\mu_j\rVert_2^2 .
$$

3. **Update step:** move each centroid to the mean of its cluster:

$$
\mu_j=\frac{1}{|C_j|}\sum_{x_i\in C_j}x_i .
$$

4. **Repeat** steps 2–3 until the assignments no longer change (or $J$
   improves by less than a tolerance).

![Three panels left to right showing one K-Means iteration with k equal to 2. Panel 0 shows eight gray samples and two square centroids, one blue and one orange. Panel 1 shows the same samples colored by nearest centroid: three blue samples on the upper left and five orange samples on the right and bottom. Panel 2 shows the two centroids moved to the center of their own colored samples.](./images/kmeans-iteration.svg)

Cost per iteration: $O(nkd)$ for the distances, $O(nd)$ for the means.

## 3. Why the update step uses the mean

For a fixed cluster $C_j$, the best centroid minimizes
$f(\mu)=\sum_{x_i\in C_j}\lVert x_i-\mu\rVert^2$. Setting the gradient to zero:

$$
\nabla_\mu f=-2\sum_{x_i\in C_j}(x_i-\mu)=0
\;\Longrightarrow\;
\mu=\frac{1}{|C_j|}\sum_{x_i\in C_j}x_i .
$$

$f$ is convex, so the mean is the exact minimizer. That is why the algorithm
is called K-**Means**, and why squared Euclidean distance is its natural
metric.

## 4. Why it converges

K-Means is **coordinate descent** on $J$ over two groups of variables: the
assignments $C$ and the centroids $\mu$.

- **Assignment step never increases $J$.** With $\mu$ fixed, every sample
  moves to its nearest centroid, so each term $\lVert x_i-\mu_{c_i}\rVert^2$
  can only shrink or stay the same.
- **Update step never increases $J$.** With $C$ fixed, the mean is the
  minimizer of each cluster's cost (Section 3).
- **$J\ge 0$**, so the sequence of values is bounded below.
- **Finitely many partitions.** There are at most $k^n$ ways to assign $n$
  samples to $k$ clusters. $J$ is non-increasing and a partition can not
  repeat unless $J$ stopped changing (use a fixed tie-breaking rule), so the
  loop cannot cycle and must stop after finitely many steps.

$$
J^{(0)}\ge J^{(1)}\ge J^{(2)}\ge\cdots\ge 0 .
$$

**Caveat:** it converges to a **local minimum**, not necessarily the global
one. Different initializations can give different final clusterings. This
motivates Lesson 3.

## Class Practice 1: Run K-Means by hand

### Problem

One-dimensional samples $\{1,2,9,10,11\}$, $k=2$, initial centroids
$\mu_1=1$ and $\mu_2=2$. Run K-Means until convergence. Give the final
centroids and inertia $J$.

<details>
<summary>Solution</summary>

**Iteration 1.** Assignment: $1\to\mu_1$ (distance 0 vs 1); $2\to\mu_2$;
$9,10,11\to\mu_2$. So $C_1=\{1\}$, $C_2=\{2,9,10,11\}$.
Update: $\mu_1=1$, $\mu_2=(2+9+10+11)/4=8$.

**Iteration 2.** Assignment: $1\to\mu_1$; $2\to\mu_1$ (distance 1 vs 6);
$9,10,11\to\mu_2$. So $C_1=\{1,2\}$, $C_2=\{9,10,11\}$.
Update: $\mu_1=1.5$, $\mu_2=10$.

**Iteration 3.** The assignments are unchanged, so we stop.

$$
J=(0.5^2+0.5^2)+(1^2+0^2+1^2)=0.5+2=2.5 .
$$

The answer is **$\mu=(1.5,\,10)$, $J=2.5$**. Note how $J$ went down from
iteration to iteration, as the proof guarantees.

</details>

## Class Practice 2: Guided coding — K-Means from scratch

Build K-Means in NumPy in four small steps. Each step has a function stub and
a quick check; solve them in order, then compare with the solution at the end.
Details to keep in mind: **empty clusters** have no mean, and features should
be **standardized** first because distance is dominated by large-scale
features.

### Setup

```python
import numpy as np

rng = np.random.default_rng(0)
# three blobs around (0,0), (5,5), (0,5)
X = np.vstack([rng.normal(c, 0.6, size=(50, 2)) for c in [(0, 0), (5, 5), (0, 5)]])
k = 3
```

### Step 1: Initialize centroids

Pick $k$ distinct samples at random as the starting centroids.

```python
def init_centroids(X, k, rng):
    # TODO: return an array of shape (k, d)
    ...
```

*Hint:* `rng.choice(len(X), k, replace=False)` gives $k$ distinct row indices.

*Check:* the result has shape `(3, 2)` and every row is a row of `X`.

### Step 2: Assignment step

For every sample, find the index of its nearest centroid.

```python
def assign(X, mu):
    # TODO: return labels of shape (n,), values in 0..k-1
    ...
```

*Hint:* think of `X` as a sequence of $n$ vectors $X_i$ and `mu` as a
sequence of $k$ vectors $\mu_j$. We want the squared distance
$\|X_i - \mu_j\|^2$ for **every pair** $(i, j)$, then for each $i$ the
$j$ that minimizes it:

$$
\text{label}_i = \arg\min_j \|X_i - \mu_j\|^2
$$

Expand the vector norm into a sum over coordinates $c$:

$$
\text{label}_i = \arg\min_j \sum_{c} (X_{ic} - \mu_{jc})^2
$$

Now translate each piece into NumPy:

- $X_{ic} - \mu_{jc}$ for all $i, j, c$: `X[:, None, :] - mu[None, :, :]`,
  shape $(n,k,d)$ (broadcasting lines up $i$ with $i$, $j$ with $j$).
- $(\cdot)^2$: `** 2`.
- $\sum_c$: `.sum(axis=2)`, giving an $(n,k)$ matrix `D[i, j]`.
- $\arg\min_j$: `.argmin(axis=1)`.

The square root is not needed, since it does not change which $j$ is smallest.

*Check:* `assign(X, mu).shape == (150,)`.

### Step 3: Update step

Move every centroid to the mean of its cluster. If a cluster is empty, keep
the old centroid.

```python
def update(X, labels, mu):
    # TODO: return new centroids of shape (k, d)
    ...
```

*Hint:* `X[labels == j].mean(axis=0)` is the mean of cluster $j$; test
`np.any(labels == j)` first.

### Step 4: The loop and the inertia

Combine the steps. Stop when the centroids no longer move (or after
`max_iter`). Also record $J$ after every iteration.

```python
def kmeans(X, k, max_iter=100, seed=0):
    # TODO: return labels, mu, history   (history = list of J values)
    ...
```

*Hint:* $J=\sum_i\lVert x_i-\mu_{c_i}\rVert^2$ is
`((X - mu[labels]) ** 2).sum()`.

### Check: verify the convergence proof

Run `labels, mu, history = kmeans(X, k)` and confirm:

1. `history` is **non-increasing**: `all(a >= b - 1e-12 for a, b in zip(history, history[1:]))`.
2. The final centroids are close to $(0,0)$, $(5,5)$, $(0,5)$ in some order.
3. Change `seed` several times. Do you always get the same final $J$? If
   not, you have met the local-minimum caveat from Section 4.

<details>
<summary>Solution</summary>

```python
def init_centroids(X, k, rng):
    return X[rng.choice(len(X), k, replace=False)]

def assign(X, mu):
    d2 = ((X[:, None, :] - mu[None, :, :]) ** 2).sum(axis=2)   # (n, k)
    return d2.argmin(axis=1)

def update(X, labels, mu):
    return np.array([X[labels == j].mean(axis=0) if np.any(labels == j)
                     else mu[j] for j in range(len(mu))])

def kmeans(X, k, max_iter=100, seed=0):
    rng = np.random.default_rng(seed)
    mu = init_centroids(X, k, rng)
    history = []
    for _ in range(max_iter):
        labels = assign(X, mu)
        new_mu = update(X, labels, mu)
        history.append(((X - new_mu[labels]) ** 2).sum())
        if np.allclose(new_mu, mu):
            break
        mu = new_mu
    return labels, mu, history
```

Notes:

- `history` is recorded after the update step, so each value is $J$ for the
  current assignment with its updated centroids. It never goes up, matching
  Section 4.
- Different seeds can end at very different $J$. With seeds 0–3 on this
  data, the final $J$ was about 702, 703, 109, and 754. The small value
  (about 109) is the correct three-blob solution; the others put two
  centroids in one blob and are stuck in a worse local minimum. Each run
  still decreases $J$ monotonically. Lesson 3 fixes this with K-Means++ and
  multiple restarts.
- In practice use `sklearn.cluster.KMeans`; the from-scratch version is for
  understanding.

</details>

## Common Mistakes

### 1.1 Forgetting to scale features

A feature in the thousands will decide every distance. Standardize first.

### 1.2 Expecting a unique answer

Different initializations can end in different local minima. Always compare
several runs (Lesson 3).

### 1.3 Using K-Means on non-spherical clusters

K-Means assumes compact, roughly round clusters of similar size. Rings or
long curved shapes need other methods (DBSCAN, spectral clustering).

## Key Takeaways

- K-Means minimizes inertia $J=\sum_j\sum_{x_i\in C_j}\lVert x_i-\mu_j\rVert^2$.
- The loop alternates **assign to nearest centroid** and **move centroid to
  the mean**.
- Each step cannot increase $J$, $J\ge0$, and there are finitely many
  partitions, so the algorithm converges, but only to a local minimum.

The algorithm needs $k$ as an input. Next, [Lesson 2](./02-choosing-k.md)
shows how to choose it.
