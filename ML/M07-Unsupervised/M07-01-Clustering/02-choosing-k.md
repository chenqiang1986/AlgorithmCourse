# Lesson 2: Choosing the Number of Clusters $k$
*ML / M07 — Unsupervised Learning*

K-Means needs $k$ before it starts, but in unsupervised learning there is no
label to tell us the right answer. This lesson covers the common ways to pick
$k$.

## 1. Why we cannot just minimize inertia

The best inertia $J(k)$ **never increases** as $k$ grows: a solution with
$k$ clusters can always be improved or matched by splitting one cluster. In
the extreme, $k=n$ puts every sample in its own cluster and gives $J=0$,
which is useless. So we need a rule that balances **fit** against
**simplicity**.

## 2. The elbow method

Run K-Means for $k=1,2,\ldots,K_{\max}$, plot $J(k)$ against $k$, and pick
the $k$ where the curve **bends** (the "elbow"). Before the elbow each extra
cluster removes a lot of inertia; after it, extra clusters only split
already-compact groups.

![Line chart titled Elbow Method: Inertia vs. k. The x axis is the number of clusters from 1 to 7 and the y axis is inertia. The blue curve drops steeply from k equals 1 to k equals 3, circled in red and labeled elbow k equals 3, and then flattens slowly toward k equals 7.](./images/elbow-curve.svg)

Pros: cheap, easy to explain. Cons: the elbow is often **ambiguous** on real
data, and the choice is subjective.

## 3. The silhouette score

For each sample $i$ define

- $a(i)$: the mean distance from $i$ to the other samples in **its own**
  cluster (cohesion);
- $b(i)$: the smallest mean distance from $i$ to the samples of **any other**
  cluster (separation).

$$
s(i)=\frac{b(i)-a(i)}{\max\{a(i),\,b(i)\}}\in[-1,1].
$$

- $s(i)\approx 1$: well inside its cluster, far from the others.
- $s(i)\approx 0$: on the boundary between two clusters.
- $s(i)<0$: probably assigned to the wrong cluster.

The **mean silhouette** over all samples is computed for each candidate $k$;
choose the $k$ with the **highest** score. Unlike inertia, it does not
automatically improve as $k$ grows, so it has a real peak.

## 4. Other approaches

- **Gap statistic:** compare $\log J(k)$ with its value on random reference
  data with no structure; pick the $k$ with the largest gap.
- **Information criteria (BIC/AIC):** used with Gaussian mixture models, a
  probabilistic cousin of K-Means.
- **Domain knowledge and downstream use:** sometimes the business needs
  exactly 4 customer segments, or $k$ is tuned by how well the clusters help
  a later supervised task. This is often the deciding factor.
- **Stability:** a good $k$ gives similar clusters when the data are
  resampled.

## 5. Core template

```python
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

for k in range(2, 9):                      # silhouette needs k >= 2
    km = KMeans(n_clusters=k, n_init=10, random_state=0).fit(X)
    print(k, km.inertia_, silhouette_score(X, km.labels_))
# plot km.inertia_ for the elbow; pick the k with the largest silhouette
```

`km.inertia_` is $J$. Use both signals together, and then check the clusters
make sense to a human.

## Class Practice 2: Compute a silhouette value

### Problem

One-dimensional clusters $C_1=\{1,2\}$ and $C_2=\{9,10,11\}$. Compute $s(i)$
for the sample $x=2$.

<details>
<summary>Solution</summary>

$a$: the only other point in $C_1$ is $1$, so $a=|2-1|=1$.

$b$: distances to $C_2$ are $7,8,9$, so $b=(7+8+9)/3=8$.

$$
s=\frac{b-a}{\max\{a,b\}}=\frac{8-1}{8}=0.875 .
$$

The answer is **0.875**: the sample sits firmly in its cluster.

</details>

## Class Practice 3: Implement `silhouette_score` by hand

### Problem

Without calling `sklearn.metrics.silhouette_score`, write
`my_silhouette_score(X, labels)` that returns the mean silhouette over all
samples. Then check that it matches sklearn on K-Means labels.

Rules:

- $a(i)$ is the mean distance to the **other** points of its own cluster
  (divide by $|C|-1$, not $|C|$).
- $b(i)$ is the smallest mean distance to any **other** cluster.
- If a cluster has only one point, define $s(i)=0$.
- Use Euclidean distance. You may use NumPy, but no clustering metrics.

Starter code:

```python
import numpy as np
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

def my_silhouette_score(X, labels):
    # TODO
    pass

X, _ = make_blobs(n_samples=300, centers=4, random_state=0)
for k in range(2, 7):
    labels = KMeans(n_clusters=k, n_init=10, random_state=0).fit_predict(X)
    mine = my_silhouette_score(X, labels)
    ref = silhouette_score(X, labels)
    print(k, round(mine, 4), round(ref, 4), np.isclose(mine, ref))
```

Expected: every line prints `True`, and the best $k$ is 4.

<details>
<summary>Hint</summary>

Build the full $n\times n$ distance matrix once with broadcasting, then loop
over samples. For sample $i$, use the boolean mask `labels == c` to pick the
columns of cluster $c$.

</details>

<details>
<summary>Solution</summary>

```python
def my_silhouette_score(X, labels):
    X = np.asarray(X, dtype=float)
    n = len(X)
    # pairwise Euclidean distances, shape (n, n)
    D = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(axis=2))
    clusters = np.unique(labels)

    s = np.zeros(n)
    for i in range(n):
        own = labels[i]
        own_mask = labels == own
        size = own_mask.sum()
        if size == 1:                 # singleton cluster: s(i) = 0
            continue
        a = D[i, own_mask].sum() / (size - 1)   # D[i,i]=0, so exclude self by size-1
        b = min(D[i, labels == c].mean() for c in clusters if c != own)
        s[i] = (b - a) / max(a, b)
    return s.mean()
```

Why `size - 1`: the sum over the own cluster includes the distance from $i$
to itself, which is $0$, so the sum is correct, but the mean must be taken
over the other $|C|-1$ points.

Complexity: $O(n^2 d)$ time and $O(n^2)$ memory for the distance matrix, which
is why silhouette is slow on large data sets.

</details>

## Class Practice 4: Plot $J$ against $k$ (elbow curve)

### Problem

Using `make_blobs(n_samples=300, centers=4, random_state=0)`, run K-Means for
$k=1,\ldots,10$, record the inertia $J(k)$, and draw the elbow plot:

1. x axis is $k$, y axis is inertia $J$; mark each point with a dot.
2. Title, axis labels, and integer ticks on the x axis.
3. Draw a vertical dashed line at the $k$ you think is the elbow and say why.
4. **Bonus:** put the mean silhouette on a second panel (for $k\ge 2$) and
   check that both plots agree.

Starter code:

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans

X, _ = make_blobs(n_samples=300, centers=4, random_state=0)

ks = range(1, 11)
inertias = []
# TODO: fit KMeans for each k and append km.inertia_

# TODO: plot
```

<details>
<summary>Solution</summary>

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

X, _ = make_blobs(n_samples=300, centers=4, random_state=0)

ks = list(range(1, 11))
inertias, sils = [], []
for k in ks:
    km = KMeans(n_clusters=k, n_init=10, random_state=0).fit(X)
    inertias.append(km.inertia_)
    sils.append(silhouette_score(X, km.labels_) if k >= 2 else np.nan)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

ax1.plot(ks, inertias, "o-")
ax1.axvline(4, linestyle="--", color="red", label="elbow k=4")
ax1.set_xticks(ks)
ax1.set_xlabel("k (number of clusters)")
ax1.set_ylabel("inertia J")
ax1.set_title("Elbow method")
ax1.legend()

ax2.plot(ks, sils, "o-", color="green")
ax2.axvline(4, linestyle="--", color="red")
ax2.set_xticks(ks)
ax2.set_xlabel("k (number of clusters)")
ax2.set_ylabel("mean silhouette")
ax2.set_title("Silhouette score")

plt.tight_layout()
plt.show()
```

What to see: $J$ falls steeply until $k=4$ (the true number of blobs) and then
only creeps down, so the elbow is at $k=4$. The silhouette peaks at the same
$k$. Note that $J$ keeps decreasing for all $k$, while the silhouette does not.

</details>

## Common Mistakes

### 2.1 Picking the $k$ with the smallest inertia

That is always the largest $k$. Use the elbow or another criterion.

### 2.2 Trusting one metric blindly

Elbow and silhouette can disagree. Treat them as evidence, then inspect the
clusters and ask whether they are meaningful.

## Key Takeaways

- Inertia decreases monotonically in $k$, so it cannot be minimized to
  choose $k$.
- **Elbow:** look for the bend in $J(k)$. **Silhouette:** maximize the mean
  of $s(i)$.
- Domain needs and stability checks matter as much as any formula.

Even with the right $k$, a bad starting point can give a bad local minimum.
[Lesson 3](./03-centroid-initialization.md) is about starting well.
