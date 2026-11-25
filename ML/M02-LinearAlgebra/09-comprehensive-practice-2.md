# Practice: SVD, Pseudoinverse, and Mixed Review
*ML / M02 — Linear Algebra, Classes 6–7*

A printable practice set covering [Lesson 6](./06-singular-value-decomposition.md)
and [Lesson 7](./07-pseudoinverse.md), followed by mixed problems that tie the
whole module together. Part 1 is
[08-comprehensive-practice-1.md](./08-comprehensive-practice-1.md).

## Rules

- Work by hand first; use NumPy only to check.
- Show your steps. Answers are at the end.

## Part E: Singular Value Decomposition

**24.** Let $A=\begin{pmatrix}3&2&2\\2&3&-2\end{pmatrix}$. Compute $AA^T$, find the
singular values, and find a full SVD $A=U\Sigma V^T$ (shapes $2\times2$,
$2\times3$, $3\times3$).

<div style="height: 200px"></div>

**25.** For the matrix in Problem 24 find $\|A\|_2$, $\|A\|_F$, the best rank-1
approximation $A_1$, and $\|A-A_1\|_2$ and $\|A-A_1\|_F$.

<div style="height: 130px"></div>

**26.** The shapes of a full SVD of a $6\times4$ matrix of rank $3$: give the
shapes of $U,\Sigma,V$ and of the compact SVD factors $U_r,\Sigma_r,V_r$.

<div style="height: 80px"></div>

**27.** Let $S$ be symmetric with eigenvalues $3$ and $-2$. What are its singular
values? Give an SVD of $S=\operatorname{diag}(3,-2)$ with nonnegative
$\Sigma$.

<div style="height: 100px"></div>

**28.** A square $A$ has singular values $4,3,1$. Find $|\det A|$, $\|A\|_F$,
$\|A\|_2$, and the condition number $\kappa_2(A)$.

<div style="height: 100px"></div>

**29.** An image is a $1000\times800$ matrix. Storing a rank-$k$ SVD truncation
takes $k(m+n+1)$ numbers. For $k=20$, what fraction of the original $mn$ storage
is this? For which $k$ would the truncation stop saving space?

<div style="height: 100px"></div>

**30.** (PCA link.) A centered data matrix $X$ with $n=101$ samples and $3$
features has singular values $10,\ 6,\ 2$. Find the variance along each principal
component (divide by $n-1$) and the fraction of variance explained by the first
component.

<div style="height: 100px"></div>

**31.** Proof. Show that $A^TA$ and $AA^T$ have the same nonzero eigenvalues, and
that the singular values of $A$ are their square roots.

<div style="height: 130px"></div>

## Part F: The Pseudoinverse

**32.** Compute $\Sigma^+$ for $\Sigma=\begin{pmatrix}2&0\\0&\tfrac12\\0&0\end{pmatrix}$.
What are the shapes of $\Sigma$ and $\Sigma^+$?

<div style="height: 90px"></div>

**33.** Let $A=\begin{pmatrix}1&1\\1&-1\\1&1\end{pmatrix}$ and
$b=(1,2,3)^T$. Compute $A^+$ with the full-column-rank formula, then the
least-squares solution $\hat x=A^+b$ and the residual $b-A\hat x$. Check that the
residual is orthogonal to the columns of $A$.

<div style="height: 180px"></div>

**34.** $A=\begin{pmatrix}1&2&2\end{pmatrix}$ ($1\times3$). Find $A^+$, then the
minimum-norm solution of $Ax=3$ and its norm. Describe all solutions.

<div style="height: 120px"></div>

**35.** $A=\begin{pmatrix}1&1\\1&1\end{pmatrix}$ is rank-deficient. Find a compact
SVD and $A^+$, then compute $A^+b$ for $b=(2,0)^T$. Is $Ax=b$ solvable? What does
$A^+b$ minimize?

<div style="height: 150px"></div>

**36.** Verify the four Penrose identities for $A$ and $A^+$ from Problem 35, and
identify $AA^+$ and $A^+A$ geometrically.

<div style="height: 130px"></div>

**37.** True or false: (a) $(A^+)^+=A$; (b) $(AB)^+=B^+A^+$ always; (c) if $A$ is
invertible then $A^+=A^{-1}$; (d) $\operatorname{rank}A^+=\operatorname{rank}A$;
(e) $A^+b$ always solves $Ax=b$ exactly when a solution exists.

<div style="height: 100px"></div>

**38.** (Regularization.) $A$ has a singular value $\sigma=10^{-8}$. By what factor
does $A^+$ amplify noise in the corresponding direction? Ridge regression replaces
$1/\sigma$ by $\sigma/(\sigma^2+\lambda)$. Evaluate this for $\lambda=10^{-4}$.
Why does a pseudoinverse cutoff (rcond) help?

<div style="height: 110px"></div>

## Part G: Mixed Review

**39.** Decide which tool is natural: (a) test whether a symmetric Hessian gives a
minimum; (b) compute $A^{100}$; (c) fit a line to noisy data; (d) compress a
photo; (e) detect whether columns are dependent.

<div style="height: 100px"></div>

**40.** Let $A$ be real $m\times n$. Fill in the relationships: for a square
symmetric positive definite matrix, eigenvalues vs. singular values; for any
square $A$, $|\det A|$ vs. singular values; $\operatorname{rank}A$ vs. singular
values; $\operatorname{rank}A=\,?$ vs. $\operatorname{rank}A^TA$.

<div style="height: 100px"></div>

**41.** (Code.) Predict the output (shapes, and the values you can) and then run:

```python
import numpy as np
A = np.array([[3., 2., 2.], [2., 3., -2.]])
U, s, Vt = np.linalg.svd(A, full_matrices=False)
print(U.shape, s, Vt.shape)
print(np.allclose(U @ np.diag(s) @ Vt, A))
print(np.linalg.matrix_rank(A), np.linalg.cond(A))
print(np.linalg.pinv(A) @ np.array([5., 1.]))
```

<div style="height: 130px"></div>

**42.** (Synthesis.) Given $X\in\mathbb R^{n\times d}$ of full column rank, show that
the normal equations solution $\hat w=(X^TX)^{-1}X^Ty$ equals $X^+y$, and
express $\hat w$ using $X=U\Sigma V^T$. Then explain, in terms of singular values,
why highly correlated features make $\hat w$ unstable.

<div style="height: 160px"></div>

<div style="page-break-before: always"></div>

## Answers

<details>
<summary>Answers to Part E</summary>

**24.** $AA^T=\begin{pmatrix}17&8\\8&17\end{pmatrix}$, eigenvalues $25,9$, so
$\sigma_1=5,\ \sigma_2=3$. $u_1=\tfrac1{\sqrt2}(1,1)^T$, $u_2=\tfrac1{\sqrt2}(1,-1)^T$.
$v_i=A^Tu_i/\sigma_i$:
$v_1=\tfrac1{\sqrt2}(1,1,0)^T$, $v_2=\tfrac1{3\sqrt2}(1,-1,4)^T$, and the null vector
$v_3=\tfrac13(2,-2,-1)^T$ completes $V$. $\Sigma=\begin{pmatrix}5&0&0\\0&3&0\end{pmatrix}$.

**25.** $\|A\|_2=5$; $\|A\|_F=\sqrt{25+9}=\sqrt{34}$ (also $\sqrt{9+4+4+4+9+4}$).
$A_1=5u_1v_1^T=\tfrac52\begin{pmatrix}1&1&0\\1&1&0\end{pmatrix}$.
$\|A-A_1\|_2=\sigma_2=3$ and $\|A-A_1\|_F=\sigma_2=3$ (only one discarded value).

**26.** Full: $U$ $6\times6$, $\Sigma$ $6\times4$, $V$ $4\times4$. Compact:
$U_r$ $6\times3$, $\Sigma_r$ $3\times3$, $V_r$ $4\times3$.

**27.** Singular values are $|\lambda|$: $3$ and $2$.
$\operatorname{diag}(3,-2)=I\cdot\operatorname{diag}(3,2)\cdot\operatorname{diag}(1,-1)$:
$U=I$, $\Sigma=\operatorname{diag}(3,2)$, $V=\operatorname{diag}(1,-1)$ (the sign
goes into one factor).

**28.** $|\det A|=4\cdot3\cdot1=12$; $\|A\|_F=\sqrt{16+9+1}=\sqrt{26}$;
$\|A\|_2=4$; $\kappa_2=4/1=4$.

**29.** $20\cdot1801=36020$ vs. $800000$: $4.5\%$. Break-even when
$k(m+n+1)=mn$: $k=800000/1801\approx444$; beyond that it takes more space.

**30.** Variances $100/100=1,\ 36/100=0.36,\ 4/100=0.04$. Total $1.40$; first
component explains $1/1.4\approx71.4\%$.

**31.** If $A^TAv=\lambda v$ with $\lambda\ne0$, then $w=Av\ne0$ (else $\lambda v=0$) and
$AA^Tw=A(A^TAv)=\lambda Av=\lambda w$. The map is reversible by symmetry, so the
nonzero spectra agree (with multiplicities). Singular values are defined as
$\sigma_i=\sqrt{\lambda_i(A^TA)}$.

</details>

<details>
<summary>Answers to Part F</summary>

**32.** $\Sigma^+=\begin{pmatrix}\tfrac12&0&0\\0&2&0\end{pmatrix}$: invert nonzero
entries and transpose. $\Sigma$ is $3\times2$, $\Sigma^+$ is $2\times3$.

**33.** $A^TA=\begin{pmatrix}3&1\\1&3\end{pmatrix}$, inverse
$\tfrac18\begin{pmatrix}3&-1\\-1&3\end{pmatrix}$.
$$A^+=(A^TA)^{-1}A^T=\begin{pmatrix}\tfrac14&\tfrac12&\tfrac14\\\tfrac14&-\tfrac12&\tfrac14\end{pmatrix}.$$
$\hat x=(2,0)^T$, $A\hat x=(2,2,2)^T$, residual $(-1,0,1)^T$. Dot with column 1:
$-1+0+1=0$; with column 2: $-1+0+1=0$. ✓

**34.** $A^+=A^T/\|A\|^2=\tfrac19(1,2,2)^T$. $x^*=A^+\cdot3=\tfrac13(1,2,2)^T$,
$\|x^*\|=1$. All solutions: $x^*+N(A)$, i.e. the plane $x_1+2x_2+2x_3=3$;
$x^*$ is its point closest to the origin.

**35.** $A=2\,uu^T$ with $u=\tfrac1{\sqrt2}(1,1)^T$: $\sigma=2$, $U_r=V_r=u$.
$A^+=\tfrac12uu^T=\tfrac14\begin{pmatrix}1&1\\1&1\end{pmatrix}$.
$A^+b=\tfrac14(2,2)^T=(\tfrac12,\tfrac12)^T$. $Ax=b$ is not solvable
($b\notin C(A)=\operatorname{span}\{(1,1)\}$). $A^+b$ minimizes $\|Ax-b\|$, and
among all minimizers it has the smallest $\|x\|$.

**36.** With $A=A^T$ and $A^+=A/4$: $AA^+A=A^3/4=A$ since $A^2=2A$
($A^3=4A$). ✓ $A^+AA^+=A^+$ ✓. $AA^+=\tfrac12A=uu^T$ and $A^+A=uu^T$ are
symmetric ✓. Both equal the orthogonal projector onto $\operatorname{span}\{(1,1)\}$
(column space $=$ row space here).

**37.** (a) True. (b) False in general. (c) True. (d) True. (e) True: if $Ax=b$ is
consistent, $AA^+b=b$, so $A^+b$ is a solution (the minimum-norm one).

**38.** $1/\sigma=10^{8}$: noise is amplified $10^8$-fold. Ridge:
$10^{-8}/(10^{-16}+10^{-4})\approx10^{-4}$. A cutoff treats tiny $\sigma$ as zero
(drops that direction), turning a $10^8$ amplification into $0$.

</details>

<details>
<summary>Answers to Part G</summary>

**39.** (a) Eigenvalues / positive definiteness (Lesson 5). (b) Diagonalization
$PD^{100}P^{-1}$. (c) Pseudoinverse / least squares. (d) Truncated SVD.
(e) Rank or determinant (rank $<$ number of columns, or $\det=0$).

**40.** SPD: eigenvalues $=$ singular values. Square: $|\det A|=\prod\sigma_i$.
$\operatorname{rank}A=$ the number of nonzero singular values.
$\operatorname{rank}A^TA=\operatorname{rank}A$.

**41.** Shapes: `(2, 2) [5. 3.] (2, 3)`; then `True`; then `2` and `1.6667`
(cond $=5/3$). Last line: $A^+b$ for $b=(5,1)$ is
$\sum\frac{u_i^Tb}{\sigma_i}v_i$: $u_1^Tb=6/\sqrt2$, $u_2^Tb=4/\sqrt2$; so
$x=\frac{6}{5\sqrt2}v_1+\frac{4}{3\sqrt2}v_2
=\tfrac35(1,1,0)^T+\tfrac29(1,-1,4)^T\approx(0.822,\ 0.378,\ 0.889)^T$.

**42.** Full column rank gives $X^TX=V\Sigma^2V^T$ (invertible), so
$(X^TX)^{-1}X^T=V\Sigma^{-2}V^TV\Sigma U^T=V\Sigma^{-1}U^T=X^+$. Hence
$\hat w=\sum_i\frac{u_i^Ty}{\sigma_i}v_i$. Correlated features give a tiny
$\sigma_{\min}$, so the term $1/\sigma_{\min}$ magnifies noise in $y$ along $v_{\min}$:
the coefficients become large and unstable (large $\kappa$). Ridge or truncation
fixes this.

</details>

## Skills Map

| Problems | Skill | Lesson |
|---|---|---|
| 24–31 | SVD construction, geometry, low rank, PCA | 6 |
| 32–38 | Pseudoinverse, least squares, min norm, regularization | 7 |
| 39–42 | Choosing tools, cross-lesson synthesis | 3–7 |
