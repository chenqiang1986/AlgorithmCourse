# Homework: Lessons 12–17 — Comprehensive Line Equations
*Fundamental Math / Course 3*

This homework reviews everything we have done with lines:
[Lesson 12](./12-line-equations-on-the-xy-plane.md) (slope, intercepts, and forms),
[Lesson 14](./14-intersections-of-two-lines-on-the-xy-plane.md) (intersections),
[Lessons 15–16](./15-practice-review-line-equations.md) (writing equations and systems),
and [Lesson 17](./17-parallel-lines-in-coordinate-geometry.md) (parallel lines). Show the
work that supports every answer, keep fractions exact, and write intercepts and
intersections as ordered pairs. Try each problem before opening its solution.

## Part A: Points and Slope

### Problem 1

Which of these points lie on the line $5x-2y=4$?

$$(2,3),\quad (0,-2),\quad (-2,-7),\quad (4,9),\quad (6,13).$$

<details><summary>Solution</summary>

$$\begin{aligned}
(2,3)&:\quad 5(2)-2(3)=4 &&\text{yes},\\
(0,-2)&:\quad 5(0)-2(-2)=4 &&\text{yes},\\
(-2,-7)&:\quad 5(-2)-2(-7)=4 &&\text{yes},\\
(4,9)&:\quad 5(4)-2(9)=2\ne4 &&\text{no},\\
(6,13)&:\quad 5(6)-2(13)=4 &&\text{yes}.
\end{aligned}$$

Every point except $\boxed{(4,9)}$ lies on the line.

</details>

### Problem 2

The points $(a,7)$ and $(4,b)$ both lie on $y=-2x+3$. Find $a$ and $b$.

<details><summary>Solution</summary>

For $(a,7)$: $7=-2a+3$, so $-2a=4$ and $\boxed{a=-2}$.

For $(4,b)$: $b=-2(4)+3$, so $\boxed{b=-5}$.

</details>

### Problem 3

Find the slope of the line through $(-3,-5)$ and $(6,1)$.

<details><summary>Solution</summary>

$$m=\frac{1-(-5)}{6-(-3)}=\frac{6}{9}=\frac23.$$

The slope is $\boxed{\frac23}$.

</details>

### Problem 4

Find the slope of the line through $(2,-4)$ and $(-6,-4)$. Then write its equation.

<details><summary>Solution</summary>

$$m=\frac{-4-(-4)}{-6-2}=\frac{0}{-8}=0.$$

A slope of $0$ means the line is horizontal. Every point has $y=-4$, so the equation is
$\boxed{y=-4}$.

</details>

### Problem 5

The line through $(2,k)$ and $(5,11)$ has slope $3$. Find $k$.

<details><summary>Solution</summary>

$$\frac{11-k}{5-2}=3\quad\Longrightarrow\quad 11-k=9\quad\Longrightarrow\quad k=2.$$

So $\boxed{k=2}$.

</details>

## Part B: Forms and Intercepts

### Problem 6

Rewrite $y=\frac34x-2$ in standard form $Ax+By=C$, where $A$, $B$, and $C$ are integers
and $A>0$.

<details><summary>Solution</summary>

Multiply both sides by $4$ to clear the fraction:

$$4y=3x-8\quad\Longrightarrow\quad -3x+4y=-8.$$

Multiply by $-1$ so that $A>0$: $\boxed{3x-4y=8}$.

</details>

### Problem 7

For $5x-3y=15$, find the slope, the $y$-intercept, and the $x$-intercept.

<details><summary>Solution</summary>

Solve for $y$:

$$-3y=-5x+15\quad\Longrightarrow\quad y=\frac53x-5.$$

The slope is $\boxed{\frac53}$ and the $y$-intercept is $\boxed{(0,-5)}$. Setting
$y=0$ gives $5x=15$, so the $x$-intercept is $\boxed{(3,0)}$.

</details>

### Problem 8

A line has $x$-intercept $(-4,0)$ and $y$-intercept $(0,6)$. Write its equation in
slope-intercept form and in standard form.

<details><summary>Solution</summary>

$$m=\frac{6-0}{0-(-4)}=\frac64=\frac32.$$

The $y$-intercept is $6$, so $\boxed{y=\frac32x+6}$. Multiplying by $2$ gives
$2y=3x+12$, or $\boxed{3x-2y=-12}$.

Check $(-4,0)$: $3(-4)-2(0)=-12$.

</details>

### Problem 9

The line $2x+5y=20$ and the two coordinate axes form a triangle. Find its area.

<details><summary>Solution</summary>

Set $y=0$: $2x=20$, so the $x$-intercept is $(10,0)$. Set $x=0$: $5y=20$, so the
$y$-intercept is $(0,4)$.

The triangle is a right triangle with legs $10$ and $4$:

$$\text{Area}=\frac12(10)(4)=20.$$

The area is $\boxed{20}$ square units.

</details>

## Part C: Write Equations of Lines

Write each answer in slope-intercept form unless the line is vertical.

### Problem 10

Write the equation of the line through $(-2,7)$ and $(4,-5)$.

<details><summary>Solution</summary>

$$m=\frac{-5-7}{4-(-2)}=\frac{-12}{6}=-2.$$

Using $(-2,7)$: $y-7=-2(x+2)$, so $y-7=-2x-4$ and $\boxed{y=-2x+3}$.

Check $(4,-5)$: $-2(4)+3=-5$.

</details>

### Problem 11

Write the equation of the line through $(-3,1)$ and $(6,7)$.

<details><summary>Solution</summary>

$$m=\frac{7-1}{6-(-3)}=\frac69=\frac23.$$

Using $(-3,1)$: $y-1=\frac23(x+3)$, so $y-1=\frac23x+2$ and
$\boxed{y=\frac23x+3}$.

Check $(6,7)$: $\frac23(6)+3=7$.

</details>

### Problem 12

Write the equation of the line through $(3,-8)$ and $(3,5)$.

<details><summary>Solution</summary>

Both points have $x=3$, so the slope $\frac{13}{0}$ is undefined and the line is
vertical: $\boxed{x=3}$.

</details>

### Problem 13

Write the equation of the line through $(6,-1)$ parallel to $2x-3y=7$. Give it in both
slope-intercept form and standard form.

<details><summary>Solution</summary>

Rewrite the given line: $-3y=-2x+7$, so $y=\frac23x-\frac73$. The slope is $\frac23$.

Using $(6,-1)$:

$$y+1=\frac23(x-6)\quad\Longrightarrow\quad y+1=\frac23x-4\quad\Longrightarrow\quad
y=\frac23x-5.$$

So $\boxed{y=\frac23x-5}$. Multiplying by $3$: $3y=2x-15$, or $\boxed{2x-3y=15}$.

Check: $2(6)-3(-1)=15$, and $15\ne7$, so the line is distinct from the given one.

</details>

### Problem 14

Write the equation of the line through $(-4,2)$ that is parallel to the line through
$(1,5)$ and $(3,-1)$.

<details><summary>Solution</summary>

The slope of the given line is

$$m=\frac{-1-5}{3-1}=\frac{-6}{2}=-3.$$

Using $(-4,2)$: $y-2=-3(x+4)$, so $y-2=-3x-12$ and $\boxed{y=-3x-10}$.

</details>

### Problem 15

A line has the same $y$-intercept as $4x+y=-6$ and is parallel to $y=\frac12x+9$. Write
its equation.

<details><summary>Solution</summary>

$4x+y=-6$ becomes $y=-4x-6$, so the $y$-intercept is $-6$. The slope must match
$y=\frac12x+9$, so it is $\frac12$. The line is $\boxed{y=\frac12x-6}$.

</details>

## Part D: Read Lines From a Graph

Use the graph below for Problems 16–17.

![Coordinate grid from x equals negative 2 to 6 and y equals negative 3 to 6. A blue line labeled l1 passes through the marked lattice points (0, negative 2), (1, 0), (2, 2), and (3, 4), rising steeply. An orange line labeled l2 passes through the marked lattice points (0, 5), (2, 3), and (5, 0), falling to the right. The two lines cross somewhere between x equals 2 and x equals 3, at a point that does not land on a grid intersection.](./images/lesson-18-read-two-lines.svg)

### Problem 16

Write the equation of each line, $\ell_1$ and $\ell_2$.

<details><summary>Solution</summary>

$\ell_1$ passes through $(0,-2)$ and $(1,0)$:

$$m=\frac{0-(-2)}{1-0}=2,\qquad b=-2.$$

So $\boxed{\ell_1:\ y=2x-2}$.

$\ell_2$ passes through $(0,5)$ and $(5,0)$:

$$m=\frac{0-5}{5-0}=-1,\qquad b=5.$$

So $\boxed{\ell_2:\ y=-x+5}$.

</details>

### Problem 17

Estimate the intersection of $\ell_1$ and $\ell_2$ from the graph. Then find it exactly.
Why is the graph alone not enough here?

<details><summary>Solution</summary>

From the graph, the lines seem to cross near $(2.3,\,2.7)$.

Set the two expressions for $y$ equal:

$$2x-2=-x+5\quad\Longrightarrow\quad 3x=7\quad\Longrightarrow\quad x=\frac73.$$

Then $y=-\frac73+5=\frac83$. The exact intersection is
$\boxed{\left(\frac73,\frac83\right)}$.

Check in $\ell_1$: $2\cdot\frac73-2=\frac{14}{3}-\frac63=\frac83$.

The crossing point is not on a grid intersection, so a graph can only estimate it.
Algebra gives the exact coordinates.

</details>

## Part E: Relationships and Intersections

### Problem 18

Find the intersection of $y=\frac12x+1$ and $3x-2y=10$.

<details><summary>Solution</summary>

Substitute the first equation into the second:

$$3x-2\left(\frac12x+1\right)=10\quad\Longrightarrow\quad 3x-x-2=10
\quad\Longrightarrow\quad x=6.$$

Then $y=\frac12(6)+1=4$. The intersection is $\boxed{(6,4)}$.

Check: $3(6)-2(4)=10$.

</details>

### Problem 19

Classify each pair as **parallel**, **the same line**, or **intersecting**. If the lines
intersect, give the intersection point.

(a) $3x-6y=9$ and $y=\frac12x-\frac32$

(b) $4x+2y=6$ and $y=-2x+1$

(c) $x=4$ and $y=-3$

<details><summary>Solution</summary>

(a) $3x-6y=9$ becomes $-6y=-3x+9$, so $y=\frac12x-\frac32$. This is exactly the
second equation: $\boxed{\text{the same line}}$.

(b) $4x+2y=6$ becomes $y=-2x+3$. Both slopes are $-2$, but the intercepts are $3$ and
$1$: $\boxed{\text{parallel}}$.

(c) One line is vertical and the other is horizontal, so they cross. The point has
$x=4$ and $y=-3$: $\boxed{\text{intersecting at }(4,-3)}$.

</details>

### Problem 20

Consider the lines $ax+2y=8$ and $3x-y=b$.

(a) Find $a$ and $b$ so that the equations describe the same line.

(b) For which values of $a$ and $b$ are the lines parallel?

(c) For which values are they intersecting?

<details><summary>Solution</summary>

Rewrite both equations in slope-intercept form:

$$ax+2y=8\Longrightarrow y=-\frac a2x+4,\qquad 3x-y=b\Longrightarrow y=3x-b.$$

(a) Same line means same slope and same intercept:

$$-\frac a2=3\Longrightarrow a=-6,\qquad 4=-b\Longrightarrow b=-4.$$

So $\boxed{a=-6,\ b=-4}$. Check: dividing $-6x+2y=8$ by $-2$ gives $3x-y=-4$.

(b) Parallel means same slope but different intercepts: $\boxed{a=-6\text{ and }b\ne-4}$.

(c) Intersecting means different slopes: $\boxed{a\ne-6}$, with any value of $b$.

</details>

### Problem 21

(a) Are the points $(-1,4)$, $(2,-2)$, and $(5,-8)$ on one line?

(b) Find $k$ so that $(1,1)$, $(3,7)$, and $(5,k)$ are on one line.

<details><summary>Solution</summary>

(a) Compare the slopes between consecutive points:

$$\frac{-2-4}{2-(-1)}=\frac{-6}{3}=-2,\qquad \frac{-8-(-2)}{5-2}=\frac{-6}{3}=-2.$$

The slopes match and the two segments share the point $(2,-2)$, so $\boxed{\text{yes}}$,
the points lie on one line.

(b) The slope from $(1,1)$ to $(3,7)$ is $\frac{6}{2}=3$. The slope from $(3,7)$ to
$(5,k)$ must also be $3$:

$$\frac{k-7}{5-3}=3\quad\Longrightarrow\quad k-7=6\quad\Longrightarrow\quad k=13.$$

So $\boxed{k=13}$.

</details>

### Problem 22

The lines $y=2x+1$ and $y=-x+7$ and the $x$-axis form a triangle. Find the three
vertices and the area of the triangle.

<details><summary>Solution</summary>

Intersection of the two lines:

$$2x+1=-x+7\quad\Longrightarrow\quad x=2,\qquad y=5.$$

$x$-intercepts (set $y=0$):

$$2x+1=0\Longrightarrow x=-\frac12,\qquad -x+7=0\Longrightarrow x=7.$$

The vertices are $\boxed{(2,5),\ \left(-\frac12,0\right),\ (7,0)}$.

The base along the $x$-axis has length $7-\left(-\frac12\right)=\frac{15}{2}$, and the
height is the $y$-coordinate of the top vertex, $5$:

$$\text{Area}=\frac12\cdot\frac{15}{2}\cdot5=\frac{75}{4}.$$

The area is $\boxed{\frac{75}{4}}$ square units.

</details>

## Part F: Constant-Rate Models

### Problem 23

A taxi charges a $\$3.50$ pickup fee plus $\$2.25$ per mile.

(a) Write an equation for the cost $C$ of an $m$-mile ride.

(b) What does a trip of $8$ miles cost?

(c) A ride costs $\$30.50$. How long was it?

(d) What do the slope and the $C$-intercept mean in this situation?

<details><summary>Solution</summary>

(a) $\boxed{C=2.25m+3.50}$.

(b) $C=2.25(8)+3.50=18+3.50=\boxed{\$21.50}$.

(c) $30.50=2.25m+3.50$, so $2.25m=27$ and $\boxed{m=12\text{ miles}}$.

(d) The slope $2.25$ is the cost per mile. The intercept $3.50$ is the cost of a
$0$-mile ride: the pickup fee.

</details>

### Problem 24

A candle burns at a constant rate. After $2$ hours it is $26$ cm tall, and after $5$
hours it is $20$ cm tall.

(a) Write an equation for its height $h$ after $t$ hours.

(b) How tall was the candle before it was lit?

(c) When will the candle burn out?

<details><summary>Solution</summary>

(a) Use the points $(2,26)$ and $(5,20)$:

$$m=\frac{20-26}{5-2}=\frac{-6}{3}=-2.$$

Then $h-26=-2(t-2)$, so $\boxed{h=-2t+30}$.

(b) At $t=0$, $h=30$. The candle was $\boxed{30\text{ cm}}$ tall.

(c) Set $h=0$: $-2t+30=0$, so $\boxed{t=15\text{ hours}}$.

</details>

### Problem 25

Phone Plan A costs $\$20$ per month plus $\$0.10$ per minute. Plan B costs $\$5$ per
month plus $\$0.25$ per minute.

(a) Write an equation for each plan's monthly cost $C$ for $x$ minutes.

(b) For how many minutes do the plans cost the same? What is that cost?

(c) Which plan is cheaper for $150$ minutes?

<details><summary>Solution</summary>

(a) $\boxed{\text{A: }C=0.10x+20}$ and $\boxed{\text{B: }C=0.25x+5}$.

(b) Set the costs equal:

$$0.10x+20=0.25x+5\quad\Longrightarrow\quad 15=0.15x\quad\Longrightarrow\quad x=100.$$

Both cost $0.10(100)+20=30$. The plans match at $\boxed{100\text{ minutes, }\$30}$.

(c) Plan A: $0.10(150)+20=35$. Plan B: $0.25(150)+5=42.50$. $\boxed{\text{Plan A}}$
is cheaper.

</details>

### Problem 26

Gym X charges a $\$50$ sign-up fee plus $\$35$ per month. Gym Y charges an $\$80$
sign-up fee plus $\$35$ per month. Will the total costs of the two gyms ever be equal?
Explain using the graphs of the cost equations.

<details><summary>Solution</summary>

The cost equations are $C=35n+50$ and $C=35n+80$, where $n$ is the number of months.
Both lines have slope $35$ but different intercepts, so they are **parallel** and never
meet.

$\boxed{\text{No}}$ — Gym Y always costs exactly $\$30$ more than Gym X, no matter how
many months pass.

</details>
