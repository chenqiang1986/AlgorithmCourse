# Lesson 4: Putting It Together — A Full Clustering Pipeline
*ML / M07 — Unsupervised Learning*

Lessons 1–3 gave three separate tools: K-Means (Lloyd's loop), K-Means++
initialization with restarts, and the silhouette score for choosing $k$. This
lesson chains them into one pipeline by hand, then shows how scikit-learn
replaces all of it in a few lines.

## 1. The pipeline

```text
standardize X
for each candidate k = 2..K_max:
    repeat n_init times:
        mu0 = kmeans_pp_init(X, k)          # Lesson 3
        labels, mu, J = lloyd(X, mu0)       # Lesson 1
    keep the run with the lowest J          # best of n_init restarts
    score(k) = silhouette(X, labels)        # Lesson 2
best k = argmax score(k)
```

Two loops nest: the **inner** loop (restarts) fights bad local minima for a
fixed $k$; the **outer** loop (over $k$) uses the silhouette to compare
different $k$. Inertia $J$ may only be compared between runs with the **same**
$k$ (Lesson 2: $J$ always falls as $k$ grows).

## 2. Guided practice: build the pipeline by hand

Use only NumPy (plus `make_blobs` to create data). Solve each part in order;
every part reuses the previous ones.

### Setup

```python
import numpy as np
from sklearn.datasets import make_blobs

X, _ = make_blobs(n_samples=400, centers=4,
                  cluster_std=[1.0, 1.5, 0.5, 1.0], random_state=7)
X = (X - X.mean(axis=0)) / X.std(axis=0)      # standardize first
```

### Part 1: K-Means++ initialization (Lesson 3)

```python
def kmeans_pp_init(X, k, rng):
    # TODO: return array of shape (k, d); rng is a np.random.Generator
    ...
```

<details>
<summary>Solution</summary>

```python
def kmeans_pp_init(X, k, rng):
    centers = [X[rng.integers(len(X))]]
    for _ in range(k - 1):
        d2 = np.min([((X - c) ** 2).sum(axis=1) for c in centers], axis=0)
        centers.append(X[rng.choice(len(X), p=d2 / d2.sum())])
    return np.array(centers)
```

</details>

### Part 2: Lloyd's algorithm (Lesson 1)

Write `lloyd(X, mu, max_iter=100)` that starts from the given centroids and
returns `labels, mu, J`. Stop when the centroids stop moving. Keep an old
centroid if its cluster becomes empty.

```python
def lloyd(X, mu, max_iter=100):
    # TODO: assignment step, update step, loop, final inertia J
    ...
```

*Hint:* squared distances as an $(n,k)$ matrix are
`((X[:, None, :] - mu[None, :, :]) ** 2).sum(axis=2)`; then `argmin(axis=1)`.
Final $J$ is `((X - mu[labels]) ** 2).sum()`.

<details>
<summary>Solution</summary>

```python
def assign(X, mu):
    d2 = ((X[:, None, :] - mu[None, :, :]) ** 2).sum(axis=2)
    return d2.argmin(axis=1)

def update(X, labels, mu):
    new = mu.copy()
    for j in range(len(mu)):
        if np.any(labels == j):          # empty cluster: keep old centroid
            new[j] = X[labels == j].mean(axis=0)
    return new

def lloyd(X, mu, max_iter=100):
    for _ in range(max_iter):
        labels = assign(X, mu)
        new_mu = update(X, labels, mu)
        if np.allclose(new_mu, mu):
            break
        mu = new_mu
    labels = assign(X, mu)
    J = ((X - mu[labels]) ** 2).sum()
    return labels, mu, J
```

</details>

### Part 3: Restarts — keep the best $J$ (Lesson 3)

Write `kmeans_best(X, k, n_init=10, seed=0)`: run K-Means++ followed by
`lloyd` `n_init` times and return the `(labels, mu, J)` of the run with the
smallest $J$.

```python
def kmeans_best(X, k, n_init=10, seed=0):
    # TODO
    ...
```

*Hint:* create **one** `rng = np.random.default_rng(seed)` outside the loop.
Re-creating it inside would give ten identical runs.

<details>
<summary>Solution</summary>

```python
def kmeans_best(X, k, n_init=10, seed=0):
    rng = np.random.default_rng(seed)
    best = None
    for _ in range(n_init):
        res = lloyd(X, kmeans_pp_init(X, k, rng))
        if best is None or res[2] < best[2]:
            best = res
    return best
```

</details>

### Part 4: Silhouette score (Lesson 2)

```python
def my_silhouette(X, labels):
    # TODO: mean of s(i) = (b - a) / max(a, b); singleton cluster -> 0
    ...
```

<details>
<summary>Solution</summary>

```python
def my_silhouette(X, labels):
    D = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(axis=2))
    ks = np.unique(labels)
    s = np.zeros(len(X))
    for i in range(len(X)):
        own = labels == labels[i]
        if own.sum() == 1:
            continue
        a = D[i, own].sum() / (own.sum() - 1)
        b = min(D[i, labels == c].mean() for c in ks if c != labels[i])
        s[i] = (b - a) / max(a, b)
    return s.mean()
```

</details>

### Part 5: Choose $k$

Write `choose_k(X, k_range, n_init=10)` that, for every $k$, finds the best
restart with `kmeans_best`, scores it with `my_silhouette`, and returns
`best_k, results` where `results[k] = (J, silhouette)`.

```python
def choose_k(X, k_range, n_init=10):
    # TODO
    ...
```

<details>
<summary>Solution</summary>

```python
def choose_k(X, k_range, n_init=10):
    results = {}
    for k in k_range:
        labels, mu, J = kmeans_best(X, k, n_init)
        results[k] = (J, my_silhouette(X, labels))
    best_k = max(results, key=lambda k: results[k][1])
    return best_k, results

best_k, results = choose_k(X, range(2, 9))
for k, (J, s) in results.items():
    print(k, round(J, 2), round(s, 4))
print("best k =", best_k)
```

</details>

### Check

- The best $k$ should be **4**, the number of blobs used to make the data.
- $J$ should **decrease** with $k$ while the silhouette **peaks** at $k=4$
  (roughly $0.79$) and falls on both sides.
- Plot $J$ against $k$ (Lesson 2, Class Practice 4) and confirm the elbow
  agrees with the silhouette.

## 3. The same pipeline with scikit-learn

Everything above is a few library calls. In practice use these and keep the
hand versions for understanding.

| Hand-written | scikit-learn |
|---|---|
| standardize | `StandardScaler().fit_transform(X)` |
| `kmeans_pp_init` + `lloyd` + `kmeans_best` | `KMeans(n_clusters=k, init="k-means++", n_init=10)` |
| `J` | `km.inertia_` |
| `labels`, `mu` | `km.labels_`, `km.cluster_centers_` |
| `my_silhouette` | `silhouette_score(X, labels)` |
| `choose_k` loop | a plain `for` loop, or `silhouette_samples` for per-sample $s(i)$ |

```python
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

X, _ = make_blobs(n_samples=400, centers=4,
                  cluster_std=[1.0, 1.5, 0.5, 1.0], random_state=7)
X = StandardScaler().fit_transform(X)

scores = {}
for k in range(2, 9):
    km = KMeans(n_clusters=k, init="k-means++", n_init=10, random_state=0).fit(X)
    scores[k] = silhouette_score(X, km.labels_)
    print(k, round(km.inertia_, 2), round(scores[k], 4))

best_k = max(scores, key=scores.get)
final = KMeans(n_clusters=best_k, n_init=10, random_state=0).fit(X)
print("best k =", best_k, "centers:\n", final.cluster_centers_)
```

You can also put scaling and clustering in one object:

```python
from sklearn.pipeline import make_pipeline
model = make_pipeline(StandardScaler(), KMeans(n_clusters=4, n_init=10, random_state=0))
labels = model.fit_predict(X)
```

### Class Practice 5: Compare hand-written and sklearn

### Problem

Run both versions on the same standardized `X` and compare for $k=2,\ldots,8$.

1. Do the best $k$ agree?
2. Do the inertia and silhouette values match? If a value differs (e.g.
   $k=6$), explain why.
3. How long does each version take for $n=400$? Use `time.perf_counter()`.

<details>
<summary>Solution</summary>

1. Yes, both pick $k=4$.
2. They match closely for most $k$. Small differences (for $k=6$, $J$ is
   about $16.67$ by hand and $16.62$ in sklearn, and the silhouette is about
   $0.62$ versus $0.71$) appear because the two use different random seeds,
   so the best of ten restarts can settle in a different local minimum.
   Here the two partitions of the same data really are different. This is exactly why
   restarts are needed, and why you compare runs by $J$, not by label ids.
3. sklearn is much faster: it uses optimized compiled code, while the hand
   version builds an $(n,k,d)$ array each iteration and an $n\times n$
   distance matrix for the silhouette. The silhouette is $O(n^2)$ either way,
   so for large $n$ use `silhouette_score(X, labels, sample_size=2000)`.

</details>

## Common Mistakes

### 4.1 Not standardizing

A feature with a large scale (e.g. income in dollars next to age in years)
dominates the distance and the clusters ignore the other features.

### 4.2 Comparing $J$ across different $k$

$J$ always shrinks as $k$ grows. Compare $J$ only among restarts with the
same $k$, and use the silhouette (or elbow) across different $k$.

### 4.3 Reusing one seed for every restart

Creating the random generator inside the restart loop makes all restarts
identical, so `n_init` gives no benefit.

## Key Takeaways

- The full pipeline is: standardize, then for each $k$ do K-Means++ plus
  Lloyd, repeated `n_init` times keeping the lowest $J$, then score with the
  silhouette and pick the best $k$.
- Restarts handle **local minima** (same $k$, compare $J$); the silhouette
  handles **choosing $k$**.
- scikit-learn's `KMeans(init="k-means++", n_init=10)` and `silhouette_score`
  do all of this; write it by hand once to understand it, then use the library.

This completes the K-Means notes: how it works, how to start it, and how to
pick $k$.
