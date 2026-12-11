# Lesson 23: Linear Equations with Inequality Conditions
*Fundamental Math / Algebra I*

[Lesson 22](./22-practice-review-solution-structure-of-linear-systems.md) showed that an
equation with two unknowns has a whole line of solutions, and
[Lesson 10](./10-two-variable-inequalities-graphing-area.md) described regions with
inequalities. This lesson puts them together: equations **and** inequalities in the same
problem, and the range of an expression under those conditions.

## Learning Targets

By the end of class, you should be able to:

- write every variable in terms of one free variable using the equation(s);
- turn each inequality into a bound on that free variable and intersect the bounds;
- recognize when the solution set is a segment, a ray, a single point, or empty;
- list the integer solutions in the allowed range; and
- find the largest and smallest values of a linear expression under the conditions.

## 1. A Line Trimmed by Inequalities

When there are fewer equations than unknowns, the equations do not pin down one point.
One equation in $x$ and $y$ leaves a whole line of solutions. Adding inequalities then
keeps only part of that line.

$$
x+y=6,\qquad x\ge1,\quad y\ge2,\quad x-y\le1.
$$

Geometrically, the equation is a line and each inequality is a half-plane. A line meets a
set of half-planes in one of four shapes:

| Shape | Interval for the free variable |
| --- | --- |
| a segment | $p\le t\le q$ |
| a ray | $t\ge p$ or $t\le q$ |
| a single point | $p=q$ |
| nothing | the bounds don't overlap |

![Two panels. Left, "In the plane": coordinate axes with the blue line x + y = 6 running from (0, 6) to (6, 0). Three dashed boundaries are drawn: the purple vertical line x = 1, the green horizontal line y = 2, and the red line x − y = 1. Only the orange piece of the blue line from (1, 5) to (3.5, 2.5) satisfies all the inequalities; both endpoints are marked with dots. A note says y = 2 never touches the segment, so that condition is redundant. Right, "On one number line": with x = t and y = 6 − t, three colored bars show t ≥ 1 (purple, from x ≥ 1), t ≤ 4 (green, from y ≥ 2), and t ≤ 3.5 (red, from x − y ≤ 1). Their overlap, 1 ≤ t ≤ 3.5, is highlighted in orange on the t number line. Below, S = 2x + y = t + 6 increases with t, so the minimum S = 7 is at t = 1 and the maximum S = 9.5 is at t = 3.5.](./images/mixed-system-segment.svg)

The right panel is the key idea: a two-dimensional problem becomes a one-dimensional
interval problem.

## 2. The Routine

1. **One free variable.** Use the equation(s) to write every variable in terms of one
   variable $t$. Pick the variable whose coefficient is $\pm1$ to avoid fractions.
2. **Translate.** Substitute into each inequality and solve it for $t$. Flip the sign when
   multiplying or dividing by a negative number.
3. **Intersect.** Keep the tightest lower bound and the tightest upper bound:
   $p\le t\le q$. A bound weaker than another is redundant.
4. **Evaluate.** Write the target expression in terms of $t$. A linear expression
   $mt+c$ is increasing if $m>0$ and decreasing if $m<0$, so its extremes are at the
   endpoints $t=p$ and $t=q$.

## Reading Example 1: A Segment

Find the range of $S=2x+y$ given $x+y=6$, $x\ge1$, $y\ge2$, $x-y\le1$. (This is the
picture above.)

Let $x=t$, so $y=6-t$.

$$
\begin{aligned}
x\ge1 &\Rightarrow t\ge1,\\
y\ge2 &\Rightarrow 6-t\ge2 \Rightarrow t\le4,\\
x-y\le1 &\Rightarrow t-(6-t)\le1 \Rightarrow t\le3.5.
\end{aligned}
$$

So $1\le t\le3.5$. Then $S=2t+(6-t)=t+6$, which increases with $t$:

$$
7\le S\le 9.5.
$$

The minimum is at $(1,5)$ and the maximum at $(3.5,2.5)$.

**Detail:** $t\le4$ is weaker than $t\le3.5$, so $y\ge2$ is redundant here. Always take the
**tightest** bound on each side.

## Reading Example 2: A Ray, Then Nothing

(a) Given $x-y=2$, $x\ge0$, $y\ge-1$, find the range of $S=x+y$.

Let $x=t$, so $y=t-2$.

$$
\begin{aligned}
x\ge0 &\Rightarrow t\ge0,\\
y\ge-1 &\Rightarrow t-2\ge-1 \Rightarrow t\ge1.
\end{aligned}
$$

Only lower bounds: $t\ge1$, a **ray**. $S=t+(t-2)=2t-2\ge0$. The minimum is $S=0$ at
$(1,-1)$, and there is **no maximum**.

(b) Add the condition $x+y\le-1$.

$2t-2\le-1 \Rightarrow t\le0.5$, but we already need $t\ge1$. The bounds don't overlap:
**no solution**.

**Detail:** an expression can only have a maximum if $t$ has an upper bound (or the
expression doesn't depend on $t$). Check for an empty interval before computing any range.

## Class Practice 1: Range of One Variable, Extremes of Another

### Problem

Real numbers $x$ and $y$ satisfy

$$
2x+y=8,\qquad x\ge1,\qquad y\ge0,\qquad x+y\le7.
$$

(a) Find the range of $x$.

(b) Find the largest and smallest values of $P=x-y$.

<details>
<summary>Solution</summary>

(a) $y$ has coefficient $1$, so let $x=t$, $y=8-2t$.

$$
\begin{aligned}
x\ge1 &\Rightarrow t\ge1,\\
y\ge0 &\Rightarrow 8-2t\ge0 \Rightarrow t\le4,\\
x+y\le7 &\Rightarrow 8-t\le7 \Rightarrow t\ge1.
\end{aligned}
$$

So $1\le x\le4$.

(b) $P=t-(8-2t)=3t-8$, increasing in $t$. Smallest $P=-5$ at $(1,6)$; largest $P=4$ at
$(4,0)$.

</details>

## Class Practice 2: Choosing the Free Variable and Integer Solutions

### Problem

Real numbers $x$ and $y$ satisfy

$$
x+2y=10,\qquad x\ge2,\qquad y\ge1,\qquad x\le3y.
$$

(a) Find the range of $y$.

(b) List every solution in which $x$ and $y$ are both integers.

(c) Find the range of $Q=x+3y$.

<details>
<summary>Solution</summary>

$x$ has coefficient $1$, so let $y=t$ and $x=10-2t$. (Letting $x=t$ would give
$y=5-\tfrac{t}{2}$, with fractions.)

(a)

$$
\begin{aligned}
x\ge2 &\Rightarrow 10-2t\ge2 \Rightarrow t\le4,\\
y\ge1 &\Rightarrow t\ge1,\\
x\le3y &\Rightarrow 10-2t\le3t \Rightarrow t\ge2.
\end{aligned}
$$

The tightest lower bound is $t\ge2$, so $2\le y\le4$.

(b) $x=10-2t$ is an integer whenever $t$ is, so $t=2,3,4$:
$(6,2)$, $(4,3)$, $(2,4)$.

(c) $Q=(10-2t)+3t=10+t$, so $12\le Q\le14$.

</details>

**Class discussion:** $y\ge1$ and $y\ge2$ are both lower bounds; only the larger one
matters.

## Class Practice 3: Three Variables, Nonnegative

### Problem

Nonnegative numbers $x,y,z$ satisfy

$$
\begin{cases}
x+y+z=30\\
3x+y-z=50.
\end{cases}
$$

Find the range of $M=5x+4y+2z$.

<details>
<summary>Solution</summary>

Two equations, three unknowns: one variable stays free. Add the equations to remove $z$:

$$
4x+2y=80 \Rightarrow y=40-2x.
$$

Then $z=30-x-y=x-10$. Now apply $x,y,z\ge0$:

$$
\begin{aligned}
y\ge0 &\Rightarrow x\le20,\\
z\ge0 &\Rightarrow x\ge10,
\end{aligned}
$$

so $10\le x\le20$ ($x\ge0$ is redundant). Substitute:

$$
M=5x+4(40-2x)+2(x-10)=140-x.
$$

$M$ decreases as $x$ grows: $\boxed{120\le M\le130}$, with $M=130$ at $(10,20,0)$ and
$M=120$ at $(20,0,10)$.

</details>

**Class discussion:** The routine is the same with three variables: two equations leave
one free variable, and every condition becomes a bound on it.

## Class Practice 4: Find the Error

### Problem

Given $x+y=5$, $0\le x\le3$, and $1\le y\le4$, find the range of $2x-y$. A student writes:

> $2x-y$ is largest when $x$ is largest and $y$ is smallest: $2(3)-1=5$.
> It is smallest when $x$ is smallest and $y$ is largest: $2(0)-4=-4$.
> So $-4\le 2x-y\le5$.

Find and repair the error.

<details>
<summary>Solution</summary>

The student bounded $x$ and $y$ separately, but they are linked by $x+y=5$. The point
$(3,1)$ has $x+y=4$, and $(0,4)$ has $x+y=4$: neither is on the line.

Repair: let $x=t$, $y=5-t$.

$$
\begin{aligned}
0\le x\le3 &\Rightarrow 0\le t\le3,\\
1\le y\le4 &\Rightarrow 1\le 5-t\le4 \Rightarrow 1\le t\le4.
\end{aligned}
$$

Overlap: $1\le t\le3$. Then $2x-y=2t-(5-t)=3t-5$, so $\boxed{-2\le 2x-y\le4}$, at $(1,4)$
and $(3,2)$.

</details>

**Class discussion:** Reduce to **one** free variable before finding a range. Pushing each
variable to its own extreme usually lands on a point that breaks the equation.

## Class Practice 5: A Parameter in the Inequality

### Problem

$$
x+y=4,\qquad x\ge1,\qquad y\ge a.
$$

(a) For which $a$ does this have at least one solution?

(b) For which $a$ does it have exactly one solution? What is it?

(c) When $a=1$, find the range of $x$.

<details>
<summary>Solution</summary>

Let $x=t$, $y=4-t$. Then $t\ge1$, and $4-t\ge a \Rightarrow t\le4-a$.

(a) The interval $1\le t\le4-a$ is nonempty when $1\le4-a$, i.e. $a\le3$.

(b) It shrinks to one point when $4-a=1$, i.e. $a=3$. The solution is $(1,3)$.

(c) $a=1$: $1\le t\le3$, so $1\le x\le3$.

</details>

**Class discussion:** As $a$ grows, the upper bound $4-a$ slides left. The segment shrinks
to a point at $a=3$ and disappears for $a>3$.

## Partner Practice

### Problem

A club buys $20$ items in total: notebooks at \$3 each and pens at \$2 each. The budget is
at most \$52. They want at least $8$ notebooks and at least $5$ pens.

(a) Let $x$ be notebooks and $y$ pens. Write the equation and the inequalities.

(b) How many purchase plans are possible?

(c) Which plan is cheapest, and what does it cost?

<details>
<summary>Solution</summary>

(a) $x+y=20$, $3x+2y\le52$, $x\ge8$, $y\ge5$, with $x,y$ whole numbers.

(b) $y=20-x$:

- $3x+2(20-x)\le52 \Rightarrow x\le12$;
- $y\ge5 \Rightarrow x\le15$ (redundant);
- $x\ge8$.

So $8\le x\le12$: $x=8,9,10,11,12$, **5 plans**.

(c) Cost $=3x+2(20-x)=x+40$, smallest at $x=8$: **8 notebooks and 12 pens, \$48.**

</details>

## Exit Ticket

Given $3x+y=12$, $x\ge1$, $y\ge3$, find the range of $x+y$.

<details>
<summary>Answer</summary>

Let $x=t$, $y=12-3t$.

- $x\ge1 \Rightarrow t\ge1$;
- $y\ge3 \Rightarrow 12-3t\ge3 \Rightarrow t\le3$.

$x+y=12-2t$, decreasing: $6\le x+y\le10$ (max $10$ at $(1,9)$, min $6$ at $(3,3)$).

</details>

## Common Mistakes

### 1. Bounding each variable separately

The variables move together. Reduce to one free variable, then take the range.

### 2. Keeping the wrong bound

With $t\ge1$ and $t\ge2$, the answer is $t\ge2$. Take the larger lower bound and the
smaller upper bound.

### 3. Forgetting to flip the inequality

$8-2t\ge0$ becomes $t\le4$: dividing by $-2$ reverses the sign.

### 4. Assuming a maximum always exists

If $t$ has only a lower bound, the solution set is a ray and an increasing expression has
no maximum.

### 5. Skipping the empty check

If the lower bound exceeds the upper bound, there is no solution, so there is no range to
compute.

## Key Takeaways

- Fewer equations than unknowns leaves a free variable; the inequalities cut it to an
  interval.
- Pick the free variable that avoids fractions, then translate every inequality into a
  bound on it.
- Keep the tightest bounds; the result is a segment, ray, point, or nothing.
- A linear expression in $t$ is largest and smallest at the interval's endpoints.
- Integer solutions are the integer values of $t$ in the interval that make every variable
  an integer.

Next, the homework set
[23-homework-linear-systems-with-inequality-conditions.md](./23-homework-linear-systems-with-inequality-conditions.md)
drills this routine, including integer-solution and range problems.
