# Lesson 22: Practice Review — Solution Structure of Linear Systems
*Fundamental Math / Algebra I*

Today is a practice-focused review of [Lesson 5](./05-geometric-interpretation-and-solution-count.md)
and [Lesson 6](./06-unknown-coefficients.md), centered on two-variable systems. The goal is
to decide a system's **solution structure** (one point, nothing, or a whole line) quickly and
reliably, without solving the system first, and then to describe that solution set
completely.

## Learning Targets

By the end of class, you should be able to:

- classify a two-variable system as having one, no, or infinitely many solutions using
  slopes, coefficient ratios, elimination, or the cross-product test;
- handle systems with zero coefficients (horizontal and vertical lines);
- describe an infinite solution set completely, not just say "infinitely many";
- find every parameter value that produces each structure; and
- interpret each structure in a real-world context.

## The Three Structures

Two linear equations in $x$ and $y$ are two lines. Their intersection is the solution set,
and there are only three possibilities.

![Three side-by-side line graphs. Left, "Independent, one solution": the lines y = x + 1 and y = -x + 1 cross at a single marked point. Middle, "Inconsistent, no solution": the parallel lines y = 2x + 3 and y = 2x - 1 have the same slope and never meet. Right, "Dependent, infinitely many solutions": y = 2x + 3 and 2y = 4x + 6 are drawn as a solid line and a dashed line lying exactly on top of each other, labeled "(same line)".](./images/three-line-cases.svg)

| Structure | Geometry | Solution set |
| --- | --- | --- |
| Exactly one solution | lines cross | one point $(x_0,y_0)$ |
| No solution | distinct parallel lines | empty set $\varnothing$ |
| Infinitely many | the same line | every point on that line |

There is no "exactly two solutions" case: two different points would force the lines to be
the same line.

## The Review Routine

Write both equations in standard form:

$$
\begin{cases}
a_1x+b_1y=c_1\\
a_2x+b_2y=c_2
\end{cases}
$$

1. **Compute the cross product** $D=a_1b_2-a_2b_1$.
2. If $D\ne0$: the left sides are **not** proportional, so the slopes differ:
   **exactly one solution**.
3. If $D=0$: the left sides are proportional. Find the multiplier $r$ with
   $a_2=ra_1$ and $b_2=rb_1$, then check the constant:
   - $c_2=rc_1$: the equations are the same line, **infinitely many solutions**;
   - $c_2\ne rc_1$: parallel lines, **no solution**.
4. **Describe** the set: the point, $\varnothing$, or the line written as $(t,\ \ldots)$.

$D\ne0$ is the same statement as $\dfrac{a_1}{a_2}\ne\dfrac{b_1}{b_2}$, cross-multiplied.
The cross-product form never divides, so it still works when a coefficient is $0$.

Four tools, one answer:

| Tool | One solution | No solution | Infinitely many |
| --- | --- | --- | --- |
| Slope-intercept | $m_1\ne m_2$ | $m_1=m_2$, $b_1\ne b_2$ | $m_1=m_2$, $b_1=b_2$ |
| Ratios | $\frac{a_1}{a_2}\ne\frac{b_1}{b_2}$ | $\frac{a_1}{a_2}=\frac{b_1}{b_2}\ne\frac{c_1}{c_2}$ | $\frac{a_1}{a_2}=\frac{b_1}{b_2}=\frac{c_1}{c_2}$ |
| Elimination | a variable survives | false statement, e.g. $0=5$ | true statement, $0=0$ |
| Cross product | $D\ne0$ | $D=0$, $c_2\ne rc_1$ | $D=0$, $c_2=rc_1$ |

## Class Practice 1: Classify Without Solving

### Problem

Classify each system. Use a different tool for at least two of them.

(a) $\begin{cases}y=3x-2\\6x-2y=4\end{cases}$ (b) $\begin{cases}4x-6y=10\\-6x+9y=15\end{cases}$

(c) $\begin{cases}2x+5y=1\\5x+2y=1\end{cases}$ (d) $\begin{cases}\frac{x}{2}+\frac{y}{3}=1\\3x+2y=6\end{cases}$

<details>
<summary>Solution</summary>

(a) Slope-intercept: $6x-2y=4\Rightarrow y=3x-2$. Same slope and same intercept, so
**infinitely many solutions**.

(b) $D=4(9)-(-6)(-6)=36-36=0$. The multiplier is $r=-\tfrac32$ because
$-\tfrac32(4,-6)=(-6,9)$. Check the constant: $-\tfrac32(10)=-15\ne15$, so
**no solution**.

(c) $D=2(2)-5(5)=-21\ne0$, so **exactly one solution**. (Adding gives $x+y=\tfrac27$,
subtracting gives $x=y$, so the point is $\left(\tfrac17,\tfrac17\right)$.)

(d) Clear fractions first: multiplying by $6$ gives $3x+2y=6$, identical to the second
equation. **Infinitely many solutions.**

</details>

**Class discussion:** In (d), the ratio test on the unscaled equation still works
($\frac{1/2}{3}=\frac{1/3}{2}=\frac{1}{6}$), but clearing fractions makes the match obvious.

## Class Practice 2: Describe the Whole Solution Set

### Problem

Systems (a) and (d) from Class Practice 1 both have infinitely many solutions. For each,
describe the solution set completely and list three solutions.

<details>
<summary>Solution</summary>

"Infinitely many" is the structure, not the answer. The answer is *which* points.

(a) Every solution lies on $y=3x-2$. Let $x=t$:

$$
\{(t,\ 3t-2) : t \text{ any real number}\}.
$$

Three solutions: $(0,-2)$, $(1,1)$, $(2,4)$. Check $(1,1)$ in the second equation:
$6(1)-2(1)=4$ ✓.

(d) Every solution lies on $3x+2y=6$, so $y=3-\tfrac32x$. Letting $x=2t$ avoids fractions:

$$
\{(2t,\ 3-3t) : t \text{ any real number}\}.
$$

Three solutions: $(0,3)$, $(2,0)$, $(4,-3)$.

</details>

**Class discussion:** "All real numbers" is wrong: $(0,0)$ is a pair of real numbers but
does not satisfy $y=3x-2$. The solution set is a line, not the whole plane.

## Class Practice 3: Zero Coefficients

### Problem

Classify each system and describe its solution set.

(a) $\begin{cases}x+2y=5\\3y=6\end{cases}$ (b) $\begin{cases}2x=8\\3x=5\end{cases}$
(c) $\begin{cases}2y=4\\-5y=-10\end{cases}$

<details>
<summary>Solution</summary>

Write every missing variable with a $0$ coefficient, then use $D$. Ratios like
$\frac{a_1}{a_2}=\frac{1}{0}$ are undefined, and vertical lines have no slope, so the cross
product is the safe tool here.

(a) $a_1=1,b_1=2,a_2=0,b_2=3$: $D=1(3)-0(2)=3\ne0$. **One solution:** $y=2$, then
$x=5-4=1$, so $\boxed{(1,2)}$.

(b) $b_1=b_2=0$: $D=2(0)-3(0)=0$. The lines are $x=4$ and $x=\tfrac53$, two different
vertical lines. **No solution**, $\varnothing$.

(c) $a_1=a_2=0$: $D=0$, and $r=-\tfrac52$ gives $-\tfrac52(4)=-10$ ✓. Both equations say
$y=2$. **Infinitely many:** $\{(t,2)\}$.

![Three panels. Left, labeled D = 3, exactly one solution: the slanted line x + 2y = 5 crosses the horizontal line 3y = 6 (y = 2) at the marked point (1, 2). Middle, labeled D = 0, no solution: two parallel vertical lines, 2x = 8 (x = 4) and 3x = 5 (x = 5/3). Right, labeled D = 0, infinitely many solutions: 2y = 4 and -5y = -10 are both the horizontal line y = 2, drawn as a solid line with a dashed line on top and labeled "(same line)".](./images/solution-structure-zero-coefficients.svg)

</details>

## Class Practice 4: One Family, All Three Structures

### Problem

For which values of $k$ does the system have exactly one solution, no solution, or
infinitely many solutions?

$$
\begin{cases}
x+ky=2\\
kx+4y=4
\end{cases}
$$

<details>
<summary>Solution</summary>

$$
D=1(4)-k(k)=4-k^2=0 \iff k=2 \text{ or } k=-2.
$$

- $k\ne\pm2$: $D\ne0$, **exactly one solution**.
- $k=2$: $x+2y=2$ and $2x+4y=4$. With $r=2$, $2(2)=4$ ✓. **Infinitely many.**
- $k=-2$: $x-2y=2$ and $-2x+4y=4$. With $r=-2$, $-2(2)=-4\ne4$. **No solution.**

![Three panels for the system x + ky = 2, kx + 4y = 4. Left, k = 0, D = 4: the vertical line x = 2 and the horizontal line y = 1 cross at the marked point (2, 1). Middle, k = 2, D = 0: x + 2y = 2 and 2x + 4y = 4 are the same downward-sloping line, drawn solid with a dashed line on top. Right, k = -2, D = 0: x - 2y = 2 and -2x + 4y = 4 are two parallel upward-sloping lines that never meet.](./images/solution-structure-parameter-family.svg)

</details>

**Class discussion:** $D=0$ only tells you "not exactly one." Each value that makes $D=0$
must be tested separately, and here the two values land in *different* cases.

## Class Practice 5: Two Parameters

### Problem

Find all $a$ and $b$ that give each structure.

$$
\begin{cases}
2x+ay=6\\
4x+6y=b
\end{cases}
$$

<details>
<summary>Solution</summary>

$D=2(6)-4a=12-4a$, which is $0$ only when $a=3$.

- **One solution:** $a\ne3$, with $b$ any number. The constant never affects whether the
  lines cross.
- If $a=3$, the left sides are $2x+3y$ and $4x+6y$, so $r=2$. The second constant must be
  $2(6)=12$ for the lines to match.
  - **Infinitely many:** $a=3$ and $b=12$.
  - **No solution:** $a=3$ and $b\ne12$.

</details>

## Class Practice 6: Find the Error

### Problem

A student solves the system from Class Practice 4 by substitution:

> From $x=2-ky$: $k(2-ky)+4y=4$, so $(4-k^2)y=4-2k$. Then
> $$y=\frac{2(2-k)}{(2-k)(2+k)}=\frac{2}{2+k},\qquad x=\frac{4}{2+k}.$$
> The only bad value is $k=-2$, so the system has exactly one solution whenever $k\ne-2$.

Identify and repair the error.

<details>
<summary>Solution</summary>

The student canceled the factor $2-k$, which is division by $2-k$. That step is only legal
when $k\ne2$. At $k=2$ the formula gives $\left(1,\tfrac12\right)$, which is one point
on the line $x+2y=2$, but the system actually has **infinitely many** solutions there.

Repair: before dividing by $(4-k^2)$, split into cases.

- $k=2$: the equation becomes $0\cdot y=0$, true for all $y$: infinitely many.
- $k=-2$: the equation becomes $0\cdot y=8$, never true: no solution.
- Otherwise: one solution, $\left(\dfrac{4}{k+2},\ \dfrac{2}{k+2}\right)$.

</details>

**Class discussion:** Every time you divide by an expression containing a parameter, stop
and ask what happens when that expression equals $0$.

## Partner Practice

One partner classifies with $D$; the other explains what the structure means in the story.

### Problem

A warehouse clerk ships $x$ small boxes (2 kg each) and $y$ large boxes (5 kg each). The
morning note says the boxes weighed 20 kg in total. An afternoon note says that twice as
many of each box would weigh 40 kg.

(a) Write the system and classify it. Can the clerk find $x$ and $y$?

(b) List every whole-number possibility.

(c) Suppose instead the afternoon note had said 50 kg. What does the structure tell you?

<details>
<summary>Solution</summary>

(a) $2x+5y=20$ and $4x+10y=40$. $D=20-20=0$ and $r=2$, $2(20)=40$ ✓: the same line,
**infinitely many** solutions. The afternoon note adds no new information, so $x$ and $y$
cannot be determined.

(b) $y=\dfrac{20-2x}{5}$ must be a whole number: $(10,0)$, $(5,2)$, $(0,4)$. The context
cuts the infinite line down to three points.

(c) $4x+10y=50$ gives $D=0$ but $2(20)=40\ne50$: **no solution**. The two notes contradict
each other, so at least one of them is wrong.

</details>

## Exit Ticket

Solve without notes. For which $k$ and $m$ does the system have one, none, or infinitely
many solutions?

$$
\begin{cases}
3x-ky=6\\
6x+4y=m
\end{cases}
$$

<details>
<summary>Answer</summary>

$D=3(4)-6(-k)=12+6k$, zero only at $k=-2$.

- $k\ne-2$: exactly one solution, for any $m$.
- $k=-2$: $3x+2y=6$ and $6x+4y=m$, $r=2$.
  - $m=12$: infinitely many.
  - $m\ne12$: no solution.

</details>

## Common Mistakes

### 1. Dividing by a zero coefficient

The ratio $\frac{a_1}{a_2}$ is undefined when $a_2=0$. Use $D=a_1b_2-a_2b_1$ instead.

### 2. Stopping at $D=0$

$D=0$ means "no solution **or** infinitely many." Always check the constants.

### 3. Answering "infinitely many" with no description

Give the line: $\{(t,\ 3t-2)\}$, or at least the equation every solution satisfies.

### 4. Canceling a factor that contains the parameter

Canceling $(2-k)$ quietly assumes $k\ne2$. Check that value by itself.

## Key Takeaways

- A two-variable system has exactly one, no, or infinitely many solutions: a point, the
  empty set, or a line.
- $D=a_1b_2-a_2b_1\ne0$ means exactly one solution, with no need to look at the constants.
- When $D=0$, the constants decide: matching multiplier means the same line, otherwise
  parallel lines.
- Parameter problems: solve $D=0$, then test each resulting value separately.
- In context, infinitely many solutions means the information is redundant; no solution means
  it is contradictory.

Next, the homework set
[22-homework-solution-structure-of-linear-systems.md](./22-homework-solution-structure-of-linear-systems.md)
drills each step of this routine.
