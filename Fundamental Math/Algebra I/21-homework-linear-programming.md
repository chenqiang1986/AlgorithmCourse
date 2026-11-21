# Homework: Lessons 11 & 21 — Linear Programming Review
*Fundamental Math / Algebra I*

This set reviews [11-linear-programming-optimization.md](./11-linear-programming-optimization.md)
and [21-practice-review-linear-programming.md](./21-practice-review-linear-programming.md).
For each optimization problem, **sketch the feasible region first**, then list the corners,
check each one against every constraint, make a value table, and state the decision as well
as the optimal value.

**How to sketch the region.** For each inequality, draw its boundary line (find the two
intercepts and connect them). Test a point not on the line, usually $(0,0)$: if it makes the
inequality true, shade that side; otherwise shade the other side. The feasible region is the
part shaded by *every* constraint, and its corners are where the boundary edges meet. Each
solution below includes a graph so you can compare it with your sketch.

## Part A: Building the Model

### Problem 1

A theater sells $x$ adult tickets and $y$ child tickets for one show. Write a constraint for
each condition. Do not solve.

- The theater has at most 200 seats.
- At least 50 child tickets are reserved for a school group.
- The number of adult tickets is at least twice the number of child tickets.

Adult tickets cost $\$15$ and child tickets cost $\$8$. Write the revenue function.

<details>
<summary>Solution</summary>

$$
x+y\le200,\qquad y\ge50,\qquad x\ge2y,\qquad x\ge0,\qquad R=15x+8y.
$$

Check the comparison: 120 adults and 60 children should be allowed, and
$120\ge2(60)$ is true. ($y\ge0$ is already implied by $y\ge50$.)

</details>

### Problem 2

Sketch the feasible region of

$$
x+y\le8,\qquad 2x+y\le12,\qquad x\ge0,\qquad y\ge0.
$$

Plot each point on your sketch and decide whether it is in the region.

(a) $(3,4)$ (b) $(5,3)$ (c) $(6,0)$ (d) $(-1,2)$

<details>
<summary>Solution</summary>

![Feasible region for $x+y\le8$, $2x+y\le12$, $x,y\ge0$, with corners $(0,0)$, $(6,0)$, $(4,4)$, $(0,8)$. The points $(3,4)$ (inside) and $(6,0)$ (on the boundary) are marked green; $(5,3)$ (just past $2x+y=12$) and $(-1,2)$ (left of the $y$-axis) are marked with red X's.](./images/lp-hw-p2-test-points.svg)

(a) $7\le8$ and $10\le12$: **feasible**.

(b) $8\le8$, but $2(5)+3=13>12$: **not feasible**.

(c) $6\le8$ and $12\le12$: **feasible** (on a boundary, which is allowed for $\le$).

(d) $x=-1<0$: **not feasible**.

</details>

## Part B: Corner Points and Maximizing

### Problem 3

Maximize $P=5x+3y$ subject to $x+y\le8$, $2x+y\le12$, $x,y\ge0$.

<details>
<summary>Solution</summary>

![Feasible region for Problem 3 with corners $(0,0)$, $(6,0)$, $(4,4)$, $(0,8)$ labeled with $P=0, 30, 32, 24$. The corner $(4,4)$ is highlighted, and the dashed line $5x+3y=32$ touches the region only there.](./images/lp-hw-p3-region.svg)

Axis corners: $(6,0)$ (tightest on the $x$-axis is $2x\le12$) and $(0,8)$ (tightest on
the $y$-axis is $y\le8$). Intersection: subtracting $x+y=8$ from $2x+y=12$ gives $x=4$,
so $y=4$.

| Vertex | $P=5x+3y$ |
| --- | ---: |
| $(0,0)$ | $0$ |
| $(6,0)$ | $30$ |
| $(4,4)$ | $32$ |
| $(0,8)$ | $24$ |

The maximum is $\boxed{32}$ at $\boxed{(4,4)}$.

</details>

### Problem 4

Use the same region as Problem 3. Find the maximum for each objective, and describe every
point that achieves it.

(a) $P=x+3y$ (b) $P=2x+2y$

<details>
<summary>Solution</summary>

![The Problem 3 region again. The dashed line $x+3y=24$ touches the region only at $(0,8)$. The edge from $(0,8)$ to $(4,4)$ on $x+y=8$ is highlighted: every point on it gives $2x+2y=16$.](./images/lp-hw-p4-objectives.svg)

| Vertex | (a) $x+3y$ | (b) $2x+2y$ |
| --- | ---: | ---: |
| $(0,0)$ | $0$ | $0$ |
| $(6,0)$ | $6$ | $12$ |
| $(4,4)$ | $16$ | $16$ |
| $(0,8)$ | $24$ | $16$ |

(a) The maximum is $\boxed{24}$ at $\boxed{(0,8)}$ only.

(b) The maximum is $\boxed{16}$, a tie at $(4,4)$ and $(0,8)$. Every point on the edge
$x+y=8$ from $(0,8)$ to $(4,4)$ also gives $16$, since $2x+2y=2(x+y)$.

</details>

### Problem 5

Maximize $P=3x+4y$ subject to

$$
x+y\le12,\qquad x+3y\le24,\qquad 2x+y\le20,\qquad x,y\ge0.
$$

<details>
<summary>Solution</summary>

![Pentagon feasible region for Problem 5 with corners $(0,0)$, $(10,0)$, $(8,4)$, $(6,6)$, $(0,8)$ labeled with $P=0, 30, 40, 42, 32$. The corner $(6,6)$ is highlighted, and the dashed line $3x+4y=42$ touches the region only there.](./images/lp-hw-p5-region.svg)

Axis corners: $(10,0)$ from $2x\le20$, and $(0,8)$ from $3y\le24$.

Intersections of neighboring lines:

$$
\begin{aligned}
2x+y=20,\ x+y=12 &\ \Longrightarrow\ x=8,\ y=4,\\
x+y=12,\ x+3y=24 &\ \Longrightarrow\ 2y=12,\ y=6,\ x=6.
\end{aligned}
$$

Filter: $(8,4)$ gives $x+3y=20\le24$ ✓; $(6,6)$ gives $2x+y=18\le20$ ✓.

| Vertex | $P=3x+4y$ |
| --- | ---: |
| $(0,0)$ | $0$ |
| $(10,0)$ | $30$ |
| $(8,4)$ | $40$ |
| $(6,6)$ | $42$ |
| $(0,8)$ | $32$ |

The maximum is $\boxed{42}$ at $\boxed{(6,6)}$.

</details>

## Part C: Minimizing and Special Cases

### Problem 6

Minimize $C=5x+2y$ subject to $x+y\ge6$, $x+2y\ge8$, $x,y\ge0$. Does $C$ have a maximum on
this region?

<details>
<summary>Solution</summary>

![Unbounded feasible region above $x+y=6$ and $x+2y=8$, with corners $(0,6)$, $(4,2)$, $(8,0)$ labeled with $C=12, 24, 40$. The corner $(0,6)$ is highlighted as the minimum, and the dashed line $5x+2y=12$ touches the region only there. The shading continues up and to the right.](./images/lp-hw-p6-unbounded.svg)

The region lies above both lines. Corners:

- $y$-axis: $y\ge6$ and $2y\ge8$, so $(0,6)$.
- $x$-axis: $x\ge6$ and $x\ge8$, so $(8,0)$.
- Intersection: subtracting $x+y=6$ from $x+2y=8$ gives $y=2$, $x=4$.

| Vertex | $C=5x+2y$ |
| --- | ---: |
| $(0,6)$ | $12$ |
| $(4,2)$ | $24$ |
| $(8,0)$ | $40$ |

The minimum is $\boxed{12}$ at $\boxed{(0,6)}$. There is **no maximum**: the region is
unbounded, and increasing $x$ or $y$ increases $C$ without limit.

</details>

### Problem 7

A student is asked to maximize $P=4x+5y$ subject to $x+y\le7$, $x+2y\le10$, $x\le5$,
$x,y\ge0$. The student writes:

> $x=5$ meets $x+2y=10$ at $(5,2.5)$, where $P=20+12.5=32.5$. That is the largest value
> I found, so the maximum is $32.5$.

Find the error and give the correct answer.

<details>
<summary>Solution</summary>

$(5,2.5)$ breaks $x+y\le7$

![Pentagon feasible region for Problem 7 with corners $(0,0)$, $(5,0)$, $(5,2)$, $(4,3)$, $(0,5)$ labeled with $P=0, 20, 30, 31, 25$. A red X marks the student's point $(5,2.5)$, which lies just outside the region beyond $x+y=7$. The corner $(4,3)$ is highlighted, and the dashed line $4x+5y=31$ touches the region only there.](./images/lp-hw-p7-student-error.svg), because $5+2.5=7.5>7$. It is not a corner of the region.

The true corners are $(0,0)$, $(5,0)$, $(5,2)$ from $x=5$ and $x+y=7$, $(4,3)$ from
$x+y=7$ and $x+2y=10$, and $(0,5)$. Checks: $(5,2)$ gives $x+2y=9\le10$ ✓; $(4,3)$ gives
$x=4\le5$ ✓.

| Vertex | $P=4x+5y$ |
| --- | ---: |
| $(0,0)$ | $0$ |
| $(5,0)$ | $20$ |
| $(5,2)$ | $30$ |
| $(4,3)$ | $31$ |
| $(0,5)$ | $25$ |

The maximum is $\boxed{31}$ at $\boxed{(4,3)}$.

</details>

### Problem 8

For each problem, find the optimal value or explain why none exists. Assume $x,y\ge0$.

(a) Maximize $x+2y$ subject to $x+y\ge4$.

(b) Minimize $x+2y$ subject to $x+y\ge4$.

(c) Maximize $x+y$ subject to $x+y\le3$ and $x+y\ge5$.

<details>
<summary>Solution</summary>

![Unbounded region above $x+y=4$ in the first quadrant, with corners $(0,4)$ and $(4,0)$ giving $x+2y=8$ and $4$. The corner $(4,0)$ is highlighted as the minimum, and the dashed line $x+2y=4$ touches the region only there.](./images/lp-hw-p8ab-unbounded.svg)

(a) **No maximum.** The region is unbounded, and points like $(0,100)$ are feasible with
large values.

(b) The corners are $(0,4)$ and $(4,0)$, giving $8$ and $4$. The minimum is $\boxed{4}$ at
$\boxed{(4,0)}$.

(c) **No feasible region.**

![Parallel lines $x+y=3$ and $x+y=5$. The side $x+y\le3$ is shaded blue below the lower line and the side $x+y\ge5$ is shaded orange above the upper line. The strip between them is unshaded, and no point is shaded twice.](./images/lp-hw-p8c-infeasible.svg) No point can have $x+y$ both at most 3 and at least 5, so there
is nothing to optimize.

</details>

## Part D: Full Word Problems

### Problem 9

A farmer plants $x$ acres of corn and $y$ acres of soybeans on at most 100 acres. Corn needs
2 hours of labor per acre and soybeans need 1 hour, with at most 160 labor hours. Soybeans
are limited to at most 60 acres. Profit is $\$120$ per acre of corn and $\$90$ per acre of
soybeans. How many acres of each should be planted to maximize profit?

<details>
<summary>Solution</summary>

$$
x+y\le100,\qquad 2x+y\le160,\qquad y\le60,\qquad x,y\ge0,\qquad P=120x+90y.
$$

Corners:

![Pentagon feasible region for the farm with corners $(0,0)$, $(80,0)$, $(60,40)$, $(40,60)$, $(0,60)$ labeled with profits $\$0$, $\$9600$, $\$10800$, $\$10200$, $\$5400$. The corner $(60,40)$ is highlighted, and the dashed line $120x+90y=10800$ touches the region only there.](./images/lp-hw-p9-farm.svg)

- $(80,0)$: on the $x$-axis, $2x\le160$ is tightest.
- $2x+y=160$ and $x+y=100$: $x=60$, $y=40$. Check $y\le60$ ✓.
- $x+y=100$ and $y=60$: $x=40$. Check $2(40)+60=140\le160$ ✓.
- $(0,60)$.

| Vertex | $P=120x+90y$ |
| --- | ---: |
| $(0,0)$ | $\$0$ |
| $(80,0)$ | $\$9600$ |
| $(60,40)$ | $\$10800$ |
| $(40,60)$ | $\$10200$ |
| $(0,60)$ | $\$5400$ |

Plant $\boxed{60}$ acres of corn and $\boxed{40}$ acres of soybeans for a maximum profit of
$\boxed{\$10800}$.

</details>

### Problem 10

A school must transport at least 240 students. A small bus holds 30 students and costs
$\$250$; a large bus holds 60 students and costs $\$400$. Only 6 drivers are available, so at
most 6 buses can be used. How many of each bus minimize the cost?

<details>
<summary>Solution</summary>

Let $x$ be small buses and $y$ be large buses.

$$
30x+60y\ge240\ \ (\text{simplify: } x+2y\ge8),\qquad x+y\le6,\qquad x,y\ge0,\qquad C=250x+400y.
$$

The region is the triangle above $x+2y=8$ and below $x+y=6$:

![Thin triangular region above $x+2y=8$ and below $x+y=6$, with corners $(0,4)$, $(0,6)$, $(4,2)$ labeled with costs $\$1600$, $\$2400$, $\$1800$. The corner $(0,4)$ is highlighted as the minimum, and the dashed line $250x+400y=1600$ touches the region only there. The region never reaches the $x$-axis.](./images/lp-hw-p10-buses.svg)

- $y$-axis: $2y\ge8$ and $y\le6$ give corners $(0,4)$ and $(0,6)$.
- Intersection: subtracting $x+y=6$ from $x+2y=8$ gives $y=2$, $x=4$.

On the $x$-axis, $x\ge8$ and $x\le6$ conflict, so no corner lies there.

| Vertex | $C=250x+400y$ |
| --- | ---: |
| $(0,4)$ | $\$1600$ |
| $(0,6)$ | $\$2400$ |
| $(4,2)$ | $\$1800$ |

The least cost is $\boxed{\$1600}$ using $\boxed{0}$ small buses and $\boxed{4}$ large
buses. Check: $60(4)=240\ge240$ ✓ and $4\le6$ ✓.

</details>
