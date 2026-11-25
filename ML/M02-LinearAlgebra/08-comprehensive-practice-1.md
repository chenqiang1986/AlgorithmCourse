# Practice: Rank, Determinants, Eigenvalues, Quadratic Forms
*ML / M02 — Linear Algebra, Classes 3–5*

A printable practice set covering [Lesson 3](./03-determinant-and-rank.md),
[Lesson 4](./04-eigenvalues-eigenvectors-and-diagonalization.md), and
[Lesson 5](./05-quadratic-forms-and-positive-definiteness.md). Part 2
([09-comprehensive-practice-2.md](./09-comprehensive-practice-2.md)) covers SVD,
the pseudoinverse, and mixed review.

## Rules

- Work by hand first; use NumPy only to check.
- Show your steps. A bare number is not an answer.
- Answers are at the end. Do not look until you have tried every problem.

## Part A: Elimination, Null Space, and Rank

**1.** Row-reduce
$$
A=\begin{pmatrix}1&2&1&0\\2&4&3&1\\1&2&2&1\end{pmatrix}
$$
to reduced row echelon form. State the pivot columns, the rank, a basis for the
null space, and the nullity.

<div style="height: 150px"></div>

**2.** A $5\times7$ matrix has rank $3$. Give $\dim C(A)$, $\dim N(A)$,
$\dim C(A^T)$, and $\dim N(A^T)$.

<div style="height: 70px"></div>

**3.** For which $b_3$ is $Ax=b$ consistent, where
$A=\begin{pmatrix}1&2\\2&4\\3&6\end{pmatrix}$ and $b=(1,2,b_3)^T$? When it is
consistent, how many solutions are there?

<div style="height: 100px"></div>

**4.** True or false (give a one-line reason): (a) a $4\times6$ matrix can have
a trivial null space; (b) a square matrix with a nonzero null vector has
$\det=0$; (c) if $A$ is $m\times n$ with $m>n$, then $Ax=b$ has a solution for
every $b$.

<div style="height: 100px"></div>

## Part B: Determinants and Independence

**5.** Compute $\det\begin{pmatrix}2&1&0\\1&3&1\\0&1&2\end{pmatrix}$ by cofactor
expansion.

<div style="height: 100px"></div>

**6.** Compute, using row operations,
$$\det\begin{pmatrix}1&2&0&1\\2&4&1&3\\0&1&1&0\\1&0&2&1\end{pmatrix}.$$

<div style="height: 130px"></div>

**7.** Let $A$ be $3\times3$ with $\det A=-2$. Find $\det(3A)$, $\det(A^2)$,
$\det(A^{-1})$, $\det(A^T)$, and $\det(\operatorname{adj}A)$.

<div style="height: 100px"></div>

**8.** Are $(1,2,3)$, $(2,3,4)$, $(3,5,7)$ linearly independent? If not, write a
dependence relation and give the dimension of their span.

<div style="height: 100px"></div>

**9.** For which $t$ are $(1,1,t)$, $(1,t,1)$, $(t,1,1)$ linearly dependent?

<div style="height: 120px"></div>

**10.** Area scaling: $T(x)=Ax$ with $A=\begin{pmatrix}3&1\\1&2\end{pmatrix}$
maps the unit square to a parallelogram. Find its area and say whether $T$
preserves orientation.

<div style="height: 80px"></div>

## Part C: Eigenvalues and Diagonalization

**11.** Find the eigenvalues and eigenvectors of
$A=\begin{pmatrix}4&1\\2&3\end{pmatrix}$, write $A=PDP^{-1}$, and compute $A^3$.

<div style="height: 150px"></div>

**12.** For $B=\begin{pmatrix}2&1\\0&2\end{pmatrix}$ find the algebraic and
geometric multiplicity of $\lambda=2$. Is $B$ diagonalizable?

<div style="height: 100px"></div>

**13.** Orthogonally diagonalize
$S=\begin{pmatrix}2&0&0\\0&3&1\\0&1&3\end{pmatrix}$: give eigenvalues
(with multiplicity) and an orthonormal eigenbasis.

<div style="height: 150px"></div>

**14.** A $3\times3$ matrix $A$ has eigenvalues $1,2,3$. Find $\operatorname{tr}A$,
$\det A$, the eigenvalues of $A^{-1}$, of $A^2-2A+I$, and
$\det(A^2-2A+I)$. Is $A^2-2A+I$ invertible?

<div style="height: 120px"></div>

**15.** Compute $e^{A}$ for $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ via
diagonalization.

<div style="height: 130px"></div>

**16.** Proof. Let $S$ be real symmetric. Show (a) every eigenvalue is real and
(b) eigenvectors for distinct eigenvalues are orthogonal.

<div style="height: 150px"></div>

**17.** Give a real $2\times2$ matrix with no real eigenvalues. Why does this not
contradict the spectral theorem?

<div style="height: 80px"></div>

## Part D: Quadratic Forms and Definiteness

**18.** Write $Q(x,y)=5x^2+4xy+2y^2$ as $x^TSx$. Find the eigenvalues, the
principal axes, and the semi-axis lengths of the curve $Q=1$.

<div style="height: 150px"></div>

**19.** Classify each conic as ellipse, hyperbola, or degenerate/parabolic by the
signs of the eigenvalues: (a) $x^2+4xy+y^2=1$; (b) $x^2+4xy+4y^2=1$;
(c) $3x^2+2xy+3y^2=1$.

<div style="height: 120px"></div>

**20.** Classify as positive definite, positive semidefinite, negative definite,
or indefinite:
(a) $\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}$,
(b) $\begin{pmatrix}1&2\\2&1\end{pmatrix}$,
(c) $\begin{pmatrix}1&2\\2&4\end{pmatrix}$.

<div style="height: 120px"></div>

**21.** For which $a$ is $\begin{pmatrix}a&1\\1&4\end{pmatrix}$ positive definite?

<div style="height: 80px"></div>

**22.** Show that $A^TA$ is positive semidefinite for any real $m\times n$ matrix
$A$, and that it is positive definite iff $A$ has full column rank.

<div style="height: 120px"></div>

**23.** Let $f(x)=\tfrac12x^TSx$ with the $S$ from Problem 18. Find the condition
number $\kappa(S)$. Which direction is the steepest curvature, and what does a
large $\kappa$ do to gradient descent?

<div style="height: 100px"></div>

<div style="page-break-before: always"></div>

## Answers

<details>
<summary>Answers to Part A</summary>

**1.** Row ops: $R_2\leftarrow R_2-2R_1$, $R_3\leftarrow R_3-R_1$, then $R_3\leftarrow R_3-R_2$:
$$\operatorname{rref}(A)=\begin{pmatrix}1&2&0&-1\\0&0&1&1\\0&0&0&0\end{pmatrix}.$$
Pivot columns $1,3$; rank $2$. Free variables $x_2=s,\ x_4=t$:
$x_1=-2s+t,\ x_3=-t$. Null basis $(-2,1,0,0)^T,\ (1,0,-1,1)^T$; nullity $2$.
(Check: rank $+$ nullity $=4$.)

**2.** $3,\ 4,\ 3,\ 2$ (rank–nullity: $7-3=4$ and $5-3=2$).

**3.** The column space is the line through $(1,2,3)^T$, so consistent iff
$b_3=3$. Then $A$ has rank $1$ and nullity $1$: infinitely many solutions.

**4.** (a) False: nullity $\ge6-4=2$. (b) True: $\det=0$ iff singular. (c) False:
the column space has dimension $\le n<m$, so it is not all of $\mathbb R^m$.

</details>

<details>
<summary>Answers to Part B</summary>

**5.** $2(6-1)-1(2-0)+0=8$.

**6.** $R_2-2R_1,\ R_4-R_1$ do not change $\det$; expanding down column 1 leaves
$\det\begin{pmatrix}0&1&1\\1&1&0\\-2&2&0\end{pmatrix}=4$. So $\det=4$.

**7.** $\det(3A)=27(-2)=-54$; $\det(A^2)=4$; $\det(A^{-1})=-\tfrac12$;
$\det(A^T)=-2$; $\det(\operatorname{adj}A)=(\det A)^{n-1}=4$.

**8.** Dependent: $v_3=v_1+v_2$, i.e. $v_1+v_2-v_3=0$. The span has dimension $2$.

**9.** $\det=-(t-1)^2(t+2)$, so dependent iff $t=1$ or $t=-2$.

**10.** $\det A=6-1=5$: area $5$; $\det>0$, so orientation is preserved.

</details>

<details>
<summary>Answers to Part C</summary>

**11.** $\lambda^2-7\lambda+10=0\Rightarrow\lambda=5,2$. Eigenvectors $(1,1)^T$
for $5$ and $(1,-2)^T$ for $2$. $P=\begin{pmatrix}1&1\\1&-2\end{pmatrix}$,
$D=\operatorname{diag}(5,2)$.
$$A^3=\begin{pmatrix}86&39\\78&47\end{pmatrix}.$$
Check: trace $133=125+8$, $\det=1000=10^3$.

**12.** Characteristic polynomial $(\lambda-2)^2$: algebraic multiplicity $2$.
$B-2I$ has rank $1$, so geometric multiplicity $1$. Not diagonalizable
(defective).

**13.** Eigenvalues $2,2,4$. Orthonormal eigenbasis: $e_1=(1,0,0)^T$ and
$\tfrac1{\sqrt2}(0,1,-1)^T$ for $\lambda=2$; $\tfrac1{\sqrt2}(0,1,1)^T$ for $\lambda=4$.

**14.** $\operatorname{tr}A=6$, $\det A=6$. $A^{-1}$: $1,\tfrac12,\tfrac13$.
$A^2-2A+I=(A-I)^2$: $0,1,4$; determinant $0$; not invertible.

**15.** Eigenvalues $\pm1$ with eigenvectors $(1,\pm1)/\sqrt2$.
$$e^A=\begin{pmatrix}\cosh1&\sinh1\\\sinh1&\cosh1\end{pmatrix}
=\tfrac12\begin{pmatrix}e+e^{-1}&e-e^{-1}\\e-e^{-1}&e+e^{-1}\end{pmatrix}.$$

**16.** (a) $Sv=\lambda v$, $v\ne0$ possibly complex. Then
$\bar v^TSv=\lambda\|v\|^2$, and $\bar v^TSv$ equals its own conjugate because
$S$ is real symmetric, so it is real; hence $\lambda$ is real.
(b) $Sv=\lambda v$, $Sw=\mu w$, $\lambda\ne\mu$:
$\lambda\,v^Tw=(Sv)^Tw=v^TSw=\mu\,v^Tw$, so $(\lambda-\mu)v^Tw=0\Rightarrow v^Tw=0$.

**17.** The rotation $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ has eigenvalues $\pm i$.
It is not symmetric, so the spectral theorem does not apply.

</details>

<details>
<summary>Answers to Part D</summary>

**18.** $S=\begin{pmatrix}5&2\\2&2\end{pmatrix}$, trace $7$, det $6$: eigenvalues
$6$ and $1$. Axes: $(2,1)/\sqrt5$ for $6$, $(1,-2)/\sqrt5$ for $1$. In principal
coordinates $6u^2+v^2=1$: semi-axes $1/\sqrt6$ (along $(2,1)$) and $1$ (along $(1,-2)$).

**19.** (a) eigenvalues $3,-1$: hyperbola. (b) eigenvalues $5,0$: $5u^2=1$, two
parallel lines (degenerate). (c) eigenvalues $4,2$: ellipse.

**20.** (a) eigenvalues $2,\,2\pm\sqrt2$, all positive: positive definite.
(b) eigenvalues $3,-1$: indefinite. (c) eigenvalues $5,0$: positive semidefinite.

**21.** Need $a>0$ and $4a-1>0$, i.e. $a>\tfrac14$.

**22.** $x^TA^TAx=\|Ax\|^2\ge0$. It equals $0$ only when $Ax=0$; that forces
$x=0$ exactly when $N(A)=\{0\}$, i.e. full column rank.

**23.** $\kappa=6/1=6$. Curvature is largest ($6$) along $(2,1)$ and smallest
($1$) along $(1,-2)$. Gradient descent's step size is limited by the largest
curvature, so progress along the flat direction is slow and the iterates zigzag;
the convergence rate degrades as $\kappa$ grows.

</details>

## Skills Map

| Problems | Skill | Lesson |
|---|---|---|
| 1–4 | Elimination, null space, rank–nullity | 3 |
| 5–10 | Determinants, independence, area scaling | 3 |
| 11–17 | Eigenpairs, diagonalization, spectral theorem | 4 |
| 18–23 | Quadratic forms, definiteness, conditioning | 5 |

Next: [Practice Part 2: SVD, Pseudoinverse, and Mixed Review](./09-comprehensive-practice-2.md).
