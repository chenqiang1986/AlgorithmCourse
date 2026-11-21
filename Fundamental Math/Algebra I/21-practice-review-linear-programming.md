# Lesson 21: Practice Review — Linear Programming
*Fundamental Math / Algebra I*

Today is a practice-focused review of [Lesson 11](./11-linear-programming-optimization.md).
The goal is a reliable routine: translate the context, find **only the feasible** corners,
evaluate the objective, and answer in words.

## Learning Targets

By the end of class, you should be able to:

- translate context phrases into linear constraints and an objective function;
- find every vertex of a feasible region, including regions with three or more
  constraint lines;
- reject line intersections that break another constraint;
- recognize ties, unbounded regions, and infeasible systems; and
- state the optimal decision $(x,y)$ as well as the optimal value.

## The Review Routine

1. **Define** $x$ and $y$ in words, with units.
2. **Translate** each limit into an inequality. Add $x\ge0$, $y\ge0$ for counts.
3. **Graph** the boundaries and shade the overlap ([Lesson 10](./10-two-variable-inequalities-graphing-area.md)).
4. **List corners**: axis intercepts and intersections of boundary lines.
5. **Filter**: substitute each candidate into *every* constraint; discard failures.
6. **Evaluate** the objective at each surviving corner, in a table.
7. **Answer** in context: the decision and the value.

Translation reference:

| Phrase | Inequality |
| --- | --- |
| at most 20, no more than 20 | $\le 20$ |
| at least 4, no fewer than 4 | $\ge 4$ |
| a total of at most 20 sessions | $x+y\le20$ |
| $x$ is at least twice $y$ | $x\ge 2y$ |
| each $x$ uses 2 hours, each $y$ uses 1; 30 hours available | $2x+y\le30$ |

## Class Practice 1: Translate Before You Graph

**Example (Writing Constraints).** A tutoring center schedules $x$ group sessions and $y$
private sessions each week.

- It runs at most 20 sessions in total.
- It runs at least 4 private sessions.
- The number of group sessions is at least twice the number of private sessions.
- Each group session takes 2 tutor hours, each private session takes 1 tutor hour, and
  there are at most 30 tutor hours.

Group sessions earn $\$90$ and private sessions earn $\$50$. Write the full model.

**Solution:**

$$
\begin{cases}
x+y\le20 & \text{(total sessions)}\\
y\ge4 & \text{(private minimum)}\\
x\ge2y & \text{(group at least twice private)}\\
2x+y\le30 & \text{(tutor hours)}\\
x\ge0,\ y\ge0
\end{cases}
\qquad R=90x+50y.
$$

Check the "twice" direction with numbers: 10 group and 5 private sessions should satisfy
the condition. $10\ge2(5)$ is true, so $x\ge2y$ is right. The reversed form $y\ge2x$ would
reject this valid schedule.

$\square$

**Class discussion:** Whenever a constraint compares the two variables, test it with one
small pair of numbers before graphing.

## Class Practice 2: Three Constraints, Five Corners

**Example (Maximize Profit).** A bakery makes $x$ trays of muffins and $y$ trays of cookies.

- Each tray uses 1 oven hour; there are at most 10 oven hours.
- A muffin tray uses 1 kg of flour, a cookie tray 2 kg; there are at most 16 kg.
- A muffin tray uses 3 cups of sugar, a cookie tray 1 cup; there are at most 24 cups.

Profit is $\$40$ per muffin tray and $\$30$ per cookie tray. Find the maximum profit.

**Solution:**

$$
x+y\le10,\qquad x+2y\le16,\qquad 3x+y\le24,\qquad x,y\ge0,\qquad P=40x+30y.
$$

Axis corners: on the $x$-axis, the tightest limit is sugar, $3x\le24$, so $(8,0)$. On the
$y$-axis, the tightest limit is flour, $2y\le16$, so $(0,8)$.

Interior corners come from neighboring boundary lines:

$$
\begin{aligned}
x+y=10,\ 3x+y=24 &\ \Longrightarrow\ 2x=14,\ x=7,\ y=3,\\
x+y=10,\ x+2y=16 &\ \Longrightarrow\ y=6,\ x=4.
\end{aligned}
$$

Filter: $(7,3)$ gives $x+2y=13\le16$ ✓; $(4,6)$ gives $3x+y=18\le24$ ✓.

![Coordinate plane for the bakery model. The shaded pentagon has corners $(0,0)$, $(8,0)$, $(7,3)$, $(4,6)$, and $(0,8)$, labeled with profits 0, 320, 370, 340, and 240. The corner $(7,3)$ is highlighted as the maximum, and a dashed purple line $40x+30y=370$ touches the region only at that corner. A red X marks $(6.4,4.8)$, where the sugar and flour lines cross outside the region because $x+y=11.2>10$.](./images/linear-programming-five-corners.svg)

| Vertex $(x,y)$ | $P=40x+30y$ |
| --- | ---: |
| $(0,0)$ | $\$0$ |
| $(8,0)$ | $\$320$ |
| $(7,3)$ | $\$370$ |
| $(4,6)$ | $\$340$ |
| $(0,8)$ | $\$240$ |

The maximum profit is $\boxed{\$370}$ from $\boxed{7}$ muffin trays and $\boxed{3}$ cookie
trays.

$\square$

## Class Practice 3: Same Region, New Objective

**Example (The Objective Decides the Winner).** Keep the bakery region from Class
Practice 2. Find the best plan for each objective.

(a) $P=20x+50y$ (cookies become much more profitable).

(b) $P=30x+30y$ (both trays earn the same).

**Solution:**

The corners do not change; only the table does.

| Vertex | (a) $20x+50y$ | (b) $30x+30y$ |
| --- | ---: | ---: |
| $(0,0)$ | $0$ | $0$ |
| $(8,0)$ | $160$ | $240$ |
| $(7,3)$ | $290$ | $300$ |
| $(4,6)$ | $380$ | $300$ |
| $(0,8)$ | $400$ | $240$ |

(a) The maximum is $\boxed{\$400}$ at $\boxed{(0,8)}$: make only cookies.

(b) The maximum $\boxed{\$300}$ is a **tie** at $(7,3)$ and $(4,6)$. Every point on the edge
between them, on $x+y=10$, also earns $\$300$, because $30x+30y=30(x+y)$. Any whole-number
plan on that edge, such as $(5,5)$ or $(6,4)$, is optimal.

$\square$

**Class discussion:** A tie along an edge happens when the objective's equal-value lines are
parallel to that edge. Here both have slope $-1$.

## Class Practice 4: Minimize Over an Unbounded Region

**Example (Least-Cost Feed).** A farmer mixes $x$ bags of Feed A and $y$ bags of Feed B. The
mix needs at least 10 units of protein and at least 15 units of fiber. Feed A has 2 protein
and 1 fiber per bag and costs $\$4$. Feed B has 1 protein and 3 fiber per bag and costs
$\$3$. Find the least cost. Is there a greatest cost?

**Solution:**

$$
2x+y\ge10,\qquad x+3y\ge15,\qquad x,y\ge0,\qquad C=4x+3y.
$$

The region lies **above** both lines and has no upper boundary. Its corners are the axis
points and the boundary intersection:

- On the $y$-axis, the protein line needs $y\ge10$: $(0,10)$. Fiber: $3(10)=30\ge15$ ✓.
- On the $x$-axis, the fiber line needs $x\ge15$: $(15,0)$. Protein: $30\ge10$ ✓.
- Intersection: $y=10-2x$, so $x+3(10-2x)=15$, giving $x=3$, $y=4$.

| Vertex $(x,y)$ | $C=4x+3y$ |
| --- | ---: |
| $(0,10)$ | $\$30$ |
| $(3,4)$ | $\$24$ |
| $(15,0)$ | $\$60$ |

The least cost is $\boxed{\$24}$ using $\boxed{3}$ bags of A and $\boxed{4}$ bags of B.

There is **no** greatest cost: buying more bags always stays feasible and costs more. An
unbounded region can still have a minimum, but not a maximum here.

$\square$

## Class Practice 5: Find the Error

**Example (Error Analysis).** For the bakery model of Class Practice 2, a student writes:

> The sugar and flour lines meet where $3x+y=24$ and $x+2y=16$, giving $(6.4,4.8)$.
> $P=40(6.4)+30(4.8)=400$, so the maximum profit is $\$400$.

Identify and repair the error.

**Solution:**

The arithmetic is correct, but the point is **not feasible**:

$$
x+y=6.4+4.8=11.2>10.
$$

It breaks the oven constraint, so it is not a corner of the feasible region (the red X in
the figure). Intersecting two boundary lines produces a *candidate*; it becomes a corner
only after passing every constraint. Comparing only feasible corners gives the correct
maximum, $\boxed{\$370}$ at $(7,3)$.

$\square$

## Partner Practice

One partner lists the corners; the other checks each one against every constraint. Then
build the profit table together.

**Example (Partner Problem).** Maximize $P=2x+5y$ subject to

$$
x+y\le9,\qquad y\le6,\qquad x\le7,\qquad x,y\ge0.
$$

**Solution:**

Corners: $(0,0)$, $(7,0)$, $(7,2)$ from $x=7$ and $x+y=9$, $(3,6)$ from $y=6$ and $x+y=9$,
and $(0,6)$. All pass every constraint.

Values: $0$, $14$, $24$, $36$, $30$. The maximum is $\boxed{36}$ at $\boxed{(3,6)}$.

$\square$

## Exit Ticket

Solve without notes. Show your corner table.

Maximize $P=3x+2y$ subject to $x+y\le6$, $x\le4$, $y\le5$, $x,y\ge0$.

<details>
<summary>Answer</summary>

Corners $(0,0)$, $(4,0)$, $(4,2)$, $(1,5)$, $(0,5)$ give $0$, $12$, $16$, $13$, $10$.
The maximum is $\boxed{16}$ at $\boxed{(4,2)}$.

</details>

## Before You Leave

- Did each "at most" become $\le$ and each "at least" become $\ge$?
- Did you test any variable-comparison constraint, like $x\ge2y$, with numbers?
- Did every corner pass **every** constraint before you evaluated it?
- Did you report both the decision $(x,y)$ and the optimal value?
- For an unbounded region, did you ask whether the requested optimum exists?

Next, the homework set
[21-homework-linear-programming.md](./21-homework-linear-programming.md) drills each step
of this routine.
