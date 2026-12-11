# Homework: Lesson 23 — Linear Equations with Inequality Conditions
*Fundamental Math / Algebra I*

This set reviews [23-linear-systems-with-inequality-conditions.md](./23-linear-systems-with-inequality-conditions.md).
For every problem, use the equation(s) to write all variables in terms of **one** free
variable $t$, turn each inequality into a bound on $t$, keep the tightest bounds, and only
then answer the question.

## Part A: One Free Variable and Its Bounds

### Problem 1

Real numbers $x$ and $y$ satisfy $x+y=8$, $x\ge2$, $y\ge3$. Find the range of $x$.

<details>
<summary>Solution</summary>

Let $x=t$, $y=8-t$.

- $x\ge2 \Rightarrow t\ge2$;
- $y\ge3 \Rightarrow 8-t\ge3 \Rightarrow t\le5$.

So $\boxed{2\le x\le5}$.

</details>

### Problem 2

Real numbers $x$ and $y$ satisfy

$$
2x+y=10,\qquad x\ge1,\qquad y\ge2,\qquad x\le y.
$$

(a) Find the range of $x$.

(b) Which condition is redundant? Explain.

<details>
<summary>Solution</summary>

(a) Let $x=t$, $y=10-2t$.

$$
\begin{aligned}
x\ge1 &\Rightarrow t\ge1,\\
y\ge2 &\Rightarrow 10-2t\ge2 \Rightarrow t\le4,\\
x\le y &\Rightarrow t\le10-2t \Rightarrow t\le\tfrac{10}{3}.
\end{aligned}
$$

The tightest upper bound is $\tfrac{10}{3}$, so $\boxed{1\le x\le\tfrac{10}{3}}$.

(b) $y\ge2$ gives $t\le4$, which is weaker than $t\le\tfrac{10}{3}$. Every point allowed by
the other conditions already has $y\ge2$, so $y\ge2$ is **redundant**.

</details>

### Problem 3

Real numbers $x$ and $y$ satisfy

$$
x+3y=12,\qquad x\ge0,\qquad y\ge1,\qquad x\ge y.
$$

(a) Which variable should be the free variable? Explain.

(b) Find the range of $y$.

<details>
<summary>Solution</summary>

(a) $x$ has coefficient $1$, so let $y=t$ and $x=12-3t$. Letting $x=t$ would give
$y=4-\tfrac{t}{3}$, with fractions.

(b)

$$
\begin{aligned}
x\ge0 &\Rightarrow 12-3t\ge0 \Rightarrow t\le4,\\
y\ge1 &\Rightarrow t\ge1,\\
x\ge y &\Rightarrow 12-3t\ge t \Rightarrow t\le3.
\end{aligned}
$$

So $\boxed{1\le y\le3}$.

</details>

## Part B: Segment, Ray, Point, or Nothing

### Problem 4

Real numbers $x$ and $y$ satisfy $x-2y=1$, $x\ge3$, $y\le4$. Describe the solution set
and give its endpoints.

<details>
<summary>Solution</summary>

Let $y=t$, $x=1+2t$.

- $x\ge3 \Rightarrow 1+2t\ge3 \Rightarrow t\ge1$;
- $y\le4 \Rightarrow t\le4$.

$1\le t\le4$: a **segment** of the line $x-2y=1$ from $(3,1)$ to $(9,4)$.

</details>

### Problem 5

Each system shares the equation $x+y=3$. Decide whether the solution set is a segment, a
ray, a single point, or empty. Give the interval for $x$.

(a) $x\ge0,\ y\le5$  (b) $x\ge2,\ y\ge1$  (c) $x\ge2,\ y\ge2$  (d) $x\ge0,\ y\ge0$

<details>
<summary>Solution</summary>

Let $x=t$, $y=3-t$.

(a) $t\ge0$; $3-t\le5 \Rightarrow t\ge-2$. Only lower bounds: $t\ge0$, a **ray**.

(b) $t\ge2$; $3-t\ge1 \Rightarrow t\le2$. So $t=2$: a **single point**, $(2,1)$.

(c) $t\ge2$; $3-t\ge2 \Rightarrow t\le1$. The bounds don't overlap: **empty**.

(d) $t\ge0$; $3-t\ge0 \Rightarrow t\le3$. So $0\le t\le3$: a **segment** from $(0,3)$ to
$(3,0)$.

</details>

### Problem 6

$$
x+2y=6,\qquad y\ge1,\qquad x\ge a.
$$

(a) For which $a$ is there at least one solution?

(b) For which $a$ is there exactly one solution? What is it?

(c) When $a=0$, find the range of $y$.

<details>
<summary>Solution</summary>

Let $y=t$, $x=6-2t$. Then $t\ge1$, and $6-2t\ge a \Rightarrow t\le\dfrac{6-a}{2}$.

(a) Nonempty when $\dfrac{6-a}{2}\ge1$, i.e. $\boxed{a\le4}$.

(b) Exactly one when $\dfrac{6-a}{2}=1$, i.e. $a=4$. The solution is $(4,1)$.

(c) $a=0$: $1\le t\le3$, so $\boxed{1\le y\le3}$.

</details>

## Part C: Ranges and Integer Solutions

### Problem 7

Given $x+y=10$, $x\ge2$, $y\ge3$, find the largest and smallest values of $S=3x+2y$.

<details>
<summary>Solution</summary>

Let $x=t$, $y=10-t$: $t\ge2$ and $10-t\ge3 \Rightarrow t\le7$.

$S=3t+2(10-t)=t+20$, increasing. Smallest $S=22$ at $(2,8)$; largest $S=27$ at $(7,3)$.

</details>

### Problem 8

Given $2x+y=12$, $x\ge1$, $y\ge2$, find the largest and smallest values of $Q=4x+3y$.

<details>
<summary>Solution</summary>

Let $x=t$, $y=12-2t$: $t\ge1$ and $12-2t\ge2 \Rightarrow t\le5$.

$Q=4t+3(12-2t)=36-2t$, which **decreases** as $t$ grows. Largest $Q=34$ at $t=1$, the
point $(1,10)$; smallest $Q=26$ at $t=5$, the point $(5,2)$.

</details>

### Problem 9

$x$ and $y$ are integers with $3x+2y=24$, $x\ge2$, $y\ge3$.

(a) List every solution. (Hint: for which $x$ is $y$ an integer?)

(b) Which solution makes $x+y$ largest?

<details>
<summary>Solution</summary>

(a) $y=\dfrac{24-3x}{2}$ is an integer only when $x$ is even. Let $x=2t$, $y=12-3t$.

- $x\ge2 \Rightarrow t\ge1$;
- $y\ge3 \Rightarrow 12-3t\ge3 \Rightarrow t\le3$.

$t=1,2,3$ gives $(2,9)$, $(4,6)$, $(6,3)$.

(b) $x+y=12-t$ is largest at $t=1$: $(2,9)$, with $x+y=11$.

</details>

### Problem 10

Nonnegative numbers $x,y,z$ satisfy

$$
\begin{cases}
x+y+z=12\\
x+2y+3z=20.
\end{cases}
$$

Find the range of $M=2x+y+3z$.

<details>
<summary>Solution</summary>

Subtract the first equation from the second: $y+2z=8$, so $y=8-2z$. Then
$x=12-y-z=4+z$.

- $z\ge0$;
- $y\ge0 \Rightarrow z\le4$;
- $x\ge0 \Rightarrow z\ge-4$ (redundant).

So $0\le z\le4$, and

$$
M=2(4+z)+(8-2z)+3z=16+3z.
$$

$\boxed{16\le M\le28}$: $M=16$ at $(4,8,0)$ and $M=28$ at $(8,0,4)$.

</details>

## Part D: Error Analysis and Context

### Problem 11

Given $x+y=6$, $1\le x\le5$, and $0\le y\le4$, a student finds the largest value of
$x+2y$:

> $x+2y$ is largest when both $x$ and $y$ are largest: $5+2(4)=13$.

(a) Explain why $13$ is wrong.

(b) Find the correct largest and smallest values of $x+2y$.

<details>
<summary>Solution</summary>

(a) The point $(5,4)$ has $x+y=9\ne6$, so it is not a solution. $x$ and $y$ cannot both be
at their maximums.

(b) Let $x=t$, $y=6-t$.

- $1\le x\le5 \Rightarrow 1\le t\le5$;
- $0\le y\le4 \Rightarrow 0\le6-t\le4 \Rightarrow 2\le t\le6$.

Overlap: $2\le t\le5$. Then $x+2y=t+2(6-t)=12-t$, decreasing.

Largest $10$ at $(2,4)$; smallest $7$ at $(5,1)$.

</details>

### Problem 12

A school play sells exactly $50$ tickets: adult tickets at \$10 and student tickets at \$6.
The organizers need revenue of at least \$400, and at least $15$ student tickets must be
sold.

(a) Let $x$ be adult tickets and $y$ student tickets. Write the equation and the
inequalities.

(b) How many different $(x,y)$ sales are possible?

(c) Find the smallest and largest possible revenue.

<details>
<summary>Solution</summary>

(a) $x+y=50$, $10x+6y\ge400$, $y\ge15$, $x\ge0$, with $x,y$ whole numbers.

(b) $y=50-x$:

- $10x+6(50-x)\ge400 \Rightarrow 4x\ge100 \Rightarrow x\ge25$;
- $50-x\ge15 \Rightarrow x\le35$;
- $x\ge0$ is redundant.

So $25\le x\le35$: $35-25+1=\mathbf{11}$ possible sales.

(c) Revenue $=10x+6(50-x)=4x+300$, increasing. Smallest \$400 at $(25,25)$; largest
\$440 at $(35,15)$.

</details>
