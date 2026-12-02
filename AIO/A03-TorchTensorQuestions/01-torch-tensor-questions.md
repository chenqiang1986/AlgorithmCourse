# A03 Practice Set: PyTorch Tensor Questions

Implement the 10 functions below in a single file `submission.py`. Only `torch` is allowed (not `torch`), every input is a `torch.Tensor` and every output must be one, and every import and helper must live inside that file. Each function is worth 1 point. Do not use Python loops over tensor elements.

For each problem, first write the statement as a rigorous formula with **full indices** (every sum, every subscript), then turn each index into a tensor axis (broadcasting, `dim=`, `einsum`).

Workflow: open [01-torch-tensor-questions/Starter code.ipynb](./01-torch-tensor-questions/Starter%20code.ipynb) in Colab, write `submission.py`, zip and download it, then upload the zip to [01-torch-tensor-questions/Self-check.ipynb](./01-torch-tensor-questions/Self-check.ipynb) in a fresh session.

---

### Problem 1: `standardize_columns(X)`

Let $X$ be an $n \times d$ matrix. View each **column** $X_{:,j}$ as a vector holding feature $j$ of all $n$ samples. Standardize every column: subtract the column's mean and divide by the column's population standard deviation (divide by $n$, not $n-1$), so each column ends up with mean $0$ and standard deviation $1$.
If a column is constant (standard deviation $0$), that column of the result is all zeros. Do **not** modify `X` in place. The result has the same shape as `X`.

---

### Problem 2: `pairwise_sq_dist(A, B)`

Let $A$ be an $n \times d$ matrix and $B$ an $m \times d$ matrix. View each row of $A$ as a vector $A_i \in \mathbb{R}^d$ and each row of $B$ as a vector $B_j \in \mathbb{R}^d$.
Return the $n \times m$ matrix $D$ where $D_{ij}$ is the squared Euclidean distance between $A_i$ and $B_j$.

---

### Problem 3: `softmax_rows(Z)`

Let $Z$ be an $n \times c$ matrix. View each row $Z_i$ as a vector of $c$ logits. Return the $n \times c$ matrix whose row $i$ is $\text{softmax}(Z_i)$, so every row is positive and sums to $1$.
It must work for huge logits such as $1000$ (no `inf` / `nan`) and must not modify `Z` in place.

---

### Problem 4: `one_hot(labels, num_classes)`

Let `labels` be a 1-D integer vector of length $n$, where entry $\ell_i \in \{0, \dots, C-1\}$ and $C$ = `num_classes`. Return the $n \times C$ float matrix whose row $i$ is the one-hot vector of $\ell_i$ (a single $1.0$ at position $\ell_i$, zeros elsewhere).

---

### Problem 5: `batched_bilinear(x, W, y)`

Let $x$ be a $b \times n$ matrix, $W$ an $n \times m$ matrix and $y$ a $b \times m$ matrix. View row $k$ of $x$ as a vector $x_k \in \mathbb{R}^n$ and row $k$ of $y$ as a vector $y_k \in \mathbb{R}^m$.
Return the length-$b$ vector whose entry $k$ is the scalar $x_k^\top W\, y_k$. Use a single `torch.einsum` call.

---

### Problem 6: `moving_average(x, k)`

Let $x$ be a 1-D vector of length $n$ and let $k \ge 1$ be the window size. Return the vector of averages of every window of $k$ consecutive entries of $x$ (the `'valid'` moving average), of length $n-k+1$.
If $k > n$, return an empty tensor.

---

### Problem 7: `cosine_similarity_matrix(X)`

Let $X$ be an $n \times d$ matrix and view each row as a vector $x_i \in \mathbb{R}^d$. Return the $n \times n$ matrix $C$ where $C_{ij}$ is the cosine of the angle between $x_i$ and $x_j$.
If a row has zero norm, its similarity with every row (including itself) is $0$, not `nan`.

---

### Problem 8: `masked_row_mean(X, mask)`

Let $X$ be an $n \times d$ matrix and $M$ a boolean matrix of the same shape. View row $X_i$ as a vector and row $M_i$ as a selector of which of its entries count. Return the length-$n$ vector whose entry $i$ is the mean of the entries of $X_i$ selected by $M_i$.
`X` may contain `nan`, but **only** at positions where $M$ is `False`. A row with no selected entries gets $0.0$.

---

### Problem 9: `top_k_per_row(X, k)`

Let $X$ be an $n \times d$ matrix with distinct values in each row, and let $1 \le k \le d$. View each row $X_i$ as a vector. Return the $n \times k$ integer matrix whose row $i$ lists the positions (column indices) of the $k$ largest entries of $X_i$, ordered from the largest to the smallest.

---

### Problem 10: `attention(Q, K, V)`

First consider a single example (no batch index). Let $Q$ be an $n \times d$ matrix, $K$ an $m \times d$ matrix and $V$ an $m \times e$ matrix. View row $Q_i \in \mathbb{R}^d$ as the $i$-th *query* vector, row $K_j \in \mathbb{R}^d$ as the $j$-th *key* vector and row $V_j \in \mathbb{R}^e$ as the $j$-th *value* vector.
For each query $Q_i$:

1. Compute its dot product with every key, and divide each by $\sqrt{d}$. This gives $m$ scores.
2. Apply softmax to the $m$ scores to get $m$ weights that are non-negative and sum to $1$.
3. Return the weighted average of the value vectors, using these weights.

Stacking the results of all $n$ queries gives an $n \times e$ matrix.

Now add the batch index: $Q$ is $b \times n \times d$, $K$ is $b \times m \times d$ and $V$ is $b \times m \times e$. Apply the above independently to each batch index $t$, using $Q_t$, $K_t$, $V_t$. The result has shape $b \times n \times e$.
The softmax must be numerically stable for large scores.
