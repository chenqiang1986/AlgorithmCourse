# Homework: Lesson 22 — Solution Structure of Linear Systems
*Fundamental Math / Algebra I*

This set reviews [22-practice-review-solution-structure-of-linear-systems.md](./22-practice-review-solution-structure-of-linear-systems.md),
building on [Lesson 5](./05-geometric-interpretation-and-solution-count.md) and
[Lesson 6](./06-unknown-coefficients.md). For every system, write it in standard form
$a_1x+b_1y=c_1$, $a_2x+b_2y=c_2$, compute $D=a_1b_2-a_2b_1$, and when $D=0$ check the
constants. Whenever a system has infinitely many solutions, **describe the solution set**,
not just its size.

## Part A: Classify the System

### Problem 1

Classify the system and explain using slopes and intercepts.

$$
\begin{cases}
y=-2x+5\\
4x+2y=7
\end{cases}
$$

<details>
<summary>Solution</summary>

$4x+2y=7\Rightarrow y=-2x+\tfrac72$. Both slopes are $-2$, but the intercepts are $5$ and
$\tfrac72$. The lines are parallel and distinct: **no solution**.

</details>

### Problem 2

Classify the system using the cross product $D$.

$$
\begin{cases}
3x-4y=12\\
-9x+12y=-36
\end{cases}
$$

<details>
<summary>Solution</summary>

$D=3(12)-(-9)(-4)=36-36=0$. The multiplier is $r=-3$, and $-3(12)=-36$ ✓. The second
equation is the first times $-3$: **infinitely many solutions**, every point on
$3x-4y=12$.

</details>

### Problem 3

Classify the system. If it has exactly one solution, find it.

$$
\begin{cases}
5x+3y=2\\
3x+5y=6
\end{cases}
$$

<details>
<summary>Solution</summary>

$D=25-9=16\ne0$: **exactly one solution**.

Adding gives $8x+8y=8$, so $x+y=1$. Subtracting the first from the second gives
$-2x+2y=4$, so $y-x=2$. Then $y=\tfrac32$ and $x=-\tfrac12$.

The solution is $\boxed{\left(-\tfrac12,\tfrac32\right)}$. Check:
$5\left(-\tfrac12\right)+3\left(\tfrac32\right)=2$ ✓.

</details>

### Problem 4

Classify the system.

$$
\begin{cases}
\dfrac{x}{3}-\dfrac{y}{2}=1\\
2x-3y=5
\end{cases}
$$

<details>
<summary>Solution</summary>

Multiply the first equation by $6$: $2x-3y=6$. The left sides now match exactly, but
$6\ne5$. Elimination gives $0=1$, a false statement: **no solution**.

</details>

## Part B: Zero Coefficients and Describing Solution Sets

### Problem 5

Classify the system and find its solution set.

$$
\begin{cases}
4x=12\\
x-3y=6
\end{cases}
$$

<details>
<summary>Solution</summary>

$a_1=4$, $b_1=0$, $a_2=1$, $b_2=-3$: $D=4(-3)-1(0)=-12\ne0$, **exactly one solution**.

$x=3$, then $3-3y=6$ gives $y=-1$. The solution is $\boxed{(3,-1)}$: the vertical line
$x=3$ crosses the slanted line once.

</details>

### Problem 6

Classify the system and find its solution set.

$$
\begin{cases}
3y=-6\\
-y=2
\end{cases}
$$

<details>
<summary>Solution</summary>

Both $x$-coefficients are $0$, so $D=0$. Both equations say $y=-2$: the same horizontal
line. **Infinitely many solutions:**

$$
\{(t,-2): t \text{ any real number}\}.
$$

$x$ is free because neither equation restricts it.

</details>

### Problem 7

The system below has infinitely many solutions. Describe the solution set in the form
$(\ldots,\ \ldots)$ with a parameter $t$, chosen so the entries have no fractions. Then list
three solutions.

$$
\begin{cases}
2x-5y=10\\
-4x+10y=-20
\end{cases}
$$

<details>
<summary>Solution</summary>

The second equation is $-2$ times the first, so every solution satisfies $2x-5y=10$, or
$y=\dfrac{2x-10}{5}$. Letting $x=5t$:

$$
y=\frac{10t-10}{5}=2t-2,\qquad \{(5t,\ 2t-2): t \text{ any real number}\}.
$$

Three solutions: $t=0,1,2$ give $(0,-2)$, $(5,0)$, $(10,2)$. Check $(10,2)$:
$20-10=10$ ✓.

</details>

## Part C: Parameters

### Problem 8

For which $k$ does the system have (a) exactly one solution, (b) no solution, (c)
infinitely many solutions?

$$
\begin{cases}
kx+3y=9\\
4x+6y=18
\end{cases}
$$

<details>
<summary>Solution</summary>

$D=6k-12=0\iff k=2$.

(a) $k\ne2$.

(b) At $k=2$: $2x+3y=9$ and $4x+6y=18$, with $r=2$ and $2(9)=18$ ✓. So $k=2$ gives the
same line. **No value of $k$** produces no solution.

(c) $k=2$.

</details>

### Problem 9

For which $k$ does the system have exactly one, no, or infinitely many solutions? When it
has exactly one, find it in terms of $k$.

$$
\begin{cases}
x+ky=1\\
kx+y=1
\end{cases}
$$

<details>
<summary>Solution</summary>

$D=1-k^2=0\iff k=1$ or $k=-1$.

- $k=1$: both equations are $x+y=1$. **Infinitely many**: $\{(t,\ 1-t)\}$.
- $k=-1$: $x-y=1$ and $-x+y=1$, with $r=-1$ and $-1(1)=-1\ne1$. **No solution.**
- $k\ne\pm1$: **exactly one solution.** Subtracting the equations gives
  $(1-k)x-(1-k)y=0$, so $(1-k)(x-y)=0$. Since $k\ne1$, we may divide: $x=y$. Then
  $(1+k)x=1$, so

$$
x=y=\frac{1}{1+k}.
$$

</details>

### Problem 10

Find all $a$ and $b$ that give each structure.

$$
\begin{cases}
ax+2y=4\\
3x-6y=b
\end{cases}
$$

<details>
<summary>Solution</summary>

$D=a(-6)-3(2)=-6a-6=0\iff a=-1$.

- **Exactly one:** $a\ne-1$, any $b$.
- At $a=-1$: $-x+2y=4$ and $3x-6y=b$, so $r=-3$. The constant must be $-3(4)=-12$.
  - **Infinitely many:** $a=-1$ and $b=-12$.
  - **No solution:** $a=-1$ and $b\ne-12$.

</details>

## Part D: Error Analysis and Context

### Problem 11

A student classifies the system below.

$$
\begin{cases}
x+y=3\\
2x+2y=k
\end{cases}
$$

> Multiply the first equation by $-2$ and add: $0=k-6$. That is not a true statement, so
> the system has no solution.

Identify and repair the error. Can this system ever have exactly one solution?

<details>
<summary>Solution</summary>

$0=k-6$ is not automatically false: its truth depends on $k$.

- $k=6$: $0=0$ is true, so the equations are the same line: **infinitely many**.
- $k\ne6$: the statement is false: **no solution**.

It can **never** have exactly one solution, because $D=1(2)-2(1)=0$ for every $k$. The
parameter appears only in a constant, and constants cannot change the slopes.

</details>

### Problem 12

Gym A charges a $\$40$ joining fee plus $\$25$ per month. Gym B charges a $\$10$ joining fee
plus $\$25$ per month. Let $m$ be the number of months and $C$ the total cost.

(a) Write a system and classify it. Is there a month when the two gyms cost the same?

(b) Gym B changes its joining fee to $\$f$. For which $f$ does the system have infinitely many
solutions? What does that mean for a customer?

(c) Instead, Gym B keeps the $\$10$ fee but raises the monthly price to $\$30$. Classify the
new system and find when the costs are equal.

<details>
<summary>Solution</summary>

(a) $C=40+25m$ and $C=10+25m$. Same slope $25$, different intercepts: **no solution**.
Gym A always costs exactly $\$30$ more, so the costs are never equal.

(b) The lines match only when the intercepts match: $f=40$. Then the two plans are
identical, so they cost the same in **every** month.

(c) The slopes $25$ and $30$ differ, so there is **exactly one** solution:
$40+25m=10+30m$ gives $m=6$ and $C=190$. After $\boxed{6}$ months both gyms cost
$\boxed{\$190}$.

</details>
