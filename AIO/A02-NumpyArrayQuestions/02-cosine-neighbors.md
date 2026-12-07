# A02 Practice: Cosine Neighbors

Workflow: open [02-cosine-neighbors/Starter code.ipynb](./02-cosine-neighbors/Starter%20code.ipynb) in Colab, write `submission.py`, zip and download it, then upload the zip to [02-cosine-neighbors/Self-check.ipynb](./02-cosine-neighbors/Self-check.ipynb) in a fresh session.

---

### Problem: `cosine_neighbors(V)`

In a table of embeddings, two tokens are considered similar when their vectors point in almost the same direction. A common first step is to scale every embedding to unit length, compute all pairwise similarities, and find the most similar partner of every token.

Implement:

```python
def cosine_neighbors(V):
```

The input `V` is a two-dimensional NumPy array of shape `(n, d)`. Each row is one token's embedding. Use zero-based indices $i = 0, \dots, n-1$ and $k = 0, \dots, d-1$.

For each row $i$, compute its raw length:

$$\ell_i = \sqrt{\sum_{k=0}^{d-1} V_{i,k}^2}$$

Use `TOL = 1e-9`. Lengths at or below TOL are treated as zero when scaling, but the returned `lengths` array must contain the raw lengths, including lengths at or below TOL.

Scale each row to unit length:

$$W_{i,k} = \begin{cases} \dfrac{V_{i,k}}{\ell_i}, & \ell_i > \text{TOL}, \\ 0, & \ell_i \le \text{TOL}. \end{cases}$$

Compute the similarity matrix:

$$S = WW^T, \qquad S_{i,j} = \sum_{k=0}^{d-1} W_{i,k} W_{j,k}.$$

For each row $i$, find `nearest[i]`, the index $j \ne i$ with the largest $S_{i,j}$. In a tie, choose the **smallest** such $j$.

Return exactly:

```python
return W, lengths, S, nearest
```

Shapes: `W (n,d)`; `lengths (n,)`; `S (n,n)`; `nearest (n,)` with integer dtype. All four are NumPy arrays. Do not modify `V`.

**Constraints:** $2 \le n \le 300$; $1 \le d \le 100$; TOL = 1e-9; time limit 2 seconds; CPU. All entries of `V` are finite.
