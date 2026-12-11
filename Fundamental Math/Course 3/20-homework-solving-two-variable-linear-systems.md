# Homework: Solving Two-Variable Linear Systems
*Fundamental Math / Course 3*

This homework is a focused review of solving two-variable systems, from
[10-two-variable-linear-equations.md](./10-two-variable-linear-equations.md) (substitution
and elimination) and
[14-intersections-of-two-lines-on-the-xy-plane.md](./14-intersections-of-two-lines-on-the-xy-plane.md)
(systems with no solution or infinitely many solutions). Attempt each problem before
revealing its solution, and always check your answer in **both** original equations.

## Part A: Checking Solutions

### Problem 1

Is $(2, -1)$ a solution of the system below? Explain.

$$
\begin{cases}
3x + 2y = 4 \\
x - 4y = 6
\end{cases}
$$

<details>
<summary>Solution</summary>

Substitute $x = 2$, $y = -1$ into each equation:

$$3(2) + 2(-1) = 6 - 2 = 4 \quad \checkmark \qquad 2 - 4(-1) = 2 + 4 = 6 \quad \checkmark$$

Both equations hold, so **yes**, $(2, -1)$ is a solution.

</details>

### Problem 2

Which of the points $(1, 3)$, $(3, 1)$, $(-1, 5)$ is a solution of the system?

$$
\begin{cases}
x + y = 4 \\
2x - y = 5
\end{cases}
$$

<details>
<summary>Solution</summary>

All three points satisfy $x + y = 4$, so the second equation decides:

- $(1, 3)$: $2(1) - 3 = -1 \ne 5$ ✗
- $(3, 1)$: $2(3) - 1 = 5$ ✓
- $(-1, 5)$: $2(-1) - 5 = -7 \ne 5$ ✗

The answer is **$(3, 1)$**.

</details>

## Part B: Substitution

### Problem 3

Solve for $(x, y)$:

$$
\begin{cases}
y = x + 4 \\
3x + y = 16
\end{cases}
$$

<details>
<summary>Solution</summary>

Substitute $x + 4$ for $y$ in the second equation:

$$3x + (x + 4) = 16 \implies 4x = 12 \implies x = 3$$

Then $y = 3 + 4 = 7$.

Check: $7 = 3 + 4$ ✓, and $3(3) + 7 = 16$ ✓.

The answer is **$(3, 7)$**.

</details>

### Problem 4

Solve for $(x, y)$:

$$
\begin{cases}
x = 2y - 5 \\
3x - 4y = -7
\end{cases}
$$

<details>
<summary>Solution</summary>

Substitute $2y - 5$ for $x$ in the second equation:

$$
\begin{aligned}
3(2y - 5) - 4y &= -7 \\
6y - 15 - 4y &= -7 \\
2y &= 8 \\
y &= 4
\end{aligned}
$$

Then $x = 2(4) - 5 = 3$.

Check: $3 = 2(4) - 5$ ✓, and $3(3) - 4(4) = 9 - 16 = -7$ ✓.

The answer is **$(3, 4)$**.

</details>

### Problem 5

Solve for $(x, y)$ by substitution:

$$
\begin{cases}
2x + y = 1 \\
5x + 3y = 4
\end{cases}
$$

<details>
<summary>Solution</summary>

The first equation has a coefficient of $1$ on $y$, so solve it for $y$: $y = 1 - 2x$.
Substitute into the second equation:

$$
\begin{aligned}
5x + 3(1 - 2x) &= 4 \\
5x + 3 - 6x &= 4 \\
-x &= 1 \\
x &= -1
\end{aligned}
$$

Then $y = 1 - 2(-1) = 3$.

Check: $2(-1) + 3 = 1$ ✓, and $5(-1) + 3(3) = -5 + 9 = 4$ ✓.

The answer is **$(-1, 3)$**.

</details>

### Problem 6

Solve for $(x, y)$ by substitution:

$$
\begin{cases}
4x - 3y = 15 \\
x + 2y = 1
\end{cases}
$$

<details>
<summary>Solution</summary>

The second equation has a coefficient of $1$ on $x$, so solve it for $x$: $x = 1 - 2y$.
Substitute into the first equation:

$$
\begin{aligned}
4(1 - 2y) - 3y &= 15 \\
4 - 8y - 3y &= 15 \\
-11y &= 11 \\
y &= -1
\end{aligned}
$$

Then $x = 1 - 2(-1) = 3$.

Check: $4(3) - 3(-1) = 12 + 3 = 15$ ✓, and $3 + 2(-1) = 1$ ✓.

The answer is **$(3, -1)$**.

</details>

## Part C: Elimination

### Problem 7

Solve for $(x, y)$:

$$
\begin{cases}
3x + y = 11 \\
5x - y = 13
\end{cases}
$$

<details>
<summary>Solution</summary>

The $y$-coefficients are opposites, so add the equations:

$$8x = 24 \implies x = 3$$

Back-substitute into $3x + y = 11$: $9 + y = 11 \implies y = 2$.

Check: $3(3) + 2 = 11$ ✓, and $5(3) - 2 = 13$ ✓.

The answer is **$(3, 2)$**.

</details>

### Problem 8

Solve for $(x, y)$:

$$
\begin{cases}
2x + 5y = 1 \\
2x + 3y = -1
\end{cases}
$$

<details>
<summary>Solution</summary>

The $x$-coefficients are equal, so subtract the second equation from the first:

$$(2x + 5y) - (2x + 3y) = 1 - (-1) \implies 2y = 2 \implies y = 1$$

Back-substitute into $2x + 3y = -1$: $2x + 3 = -1 \implies x = -2$.

Check: $2(-2) + 5(1) = 1$ ✓, and $2(-2) + 3(1) = -1$ ✓.

The answer is **$(-2, 1)$**.

</details>

### Problem 9

Solve for $(x, y)$ by elimination:

$$
\begin{cases}
x + 3y = 10 \\
4x - 2y = 12
\end{cases}
$$

<details>
<summary>Solution</summary>

Multiply the first equation by $4$ so the $x$-coefficients match:

$$4x + 12y = 40$$

Subtract the second equation:

$$(4x + 12y) - (4x - 2y) = 40 - 12 \implies 14y = 28 \implies y = 2$$

Back-substitute into $x + 3y = 10$: $x + 6 = 10 \implies x = 4$.

Check: $4 + 3(2) = 10$ ✓, and $4(4) - 2(2) = 16 - 4 = 12$ ✓.

The answer is **$(4, 2)$**.

</details>

### Problem 10

Solve for $(x, y)$ by elimination:

$$
\begin{cases}
5x + 2y = 4 \\
3x - 7y = 27
\end{cases}
$$

<details>
<summary>Solution</summary>

The $y$-coefficients are $2$ and $-7$. Multiply the first equation by $7$ and the second by
$2$ to make them opposites:

$$
\begin{aligned}
35x + 14y &= 28 \\
6x - 14y &= 54
\end{aligned}
$$

Add: $41x = 82 \implies x = 2$.

Back-substitute into $5x + 2y = 4$: $10 + 2y = 4 \implies y = -3$.

Check: $5(2) + 2(-3) = 4$ ✓, and $3(2) - 7(-3) = 6 + 21 = 27$ ✓.

The answer is **$(2, -3)$**.

</details>

## Part D: Clean Up First, Then Solve

Each system is not yet in the form $ax + by = c$. Rewrite both equations in that form
(clear fractions, decimals, and parentheses; move variables to one side) before solving.

### Problem 11

Solve for $(x, y)$:

$$
\begin{cases}
3x = 2y + 7 \\
4y = 5x - 13
\end{cases}
$$

<details>
<summary>Solution</summary>

Move the variables to the left side:

$$
\begin{cases}
3x - 2y = 7 \\
5x - 4y = 13
\end{cases}
$$

Multiply the first equation by $2$: $6x - 4y = 14$. Subtract the second equation:

$$(6x - 4y) - (5x - 4y) = 14 - 13 \implies x = 1$$

Back-substitute into $3x - 2y = 7$: $3 - 2y = 7 \implies y = -2$.

Check in the original equations: $3(1) = 2(-2) + 7 = 3$ ✓, and
$4(-2) = -8 = 5(1) - 13$ ✓.

The answer is **$(1, -2)$**.

</details>

### Problem 12

Solve for $(x, y)$:

$$
\begin{cases}
\dfrac{x}{2} + \dfrac{y}{3} = 4 \\[2mm]
\dfrac{x}{4} - \dfrac{y}{6} = 0
\end{cases}
$$

<details>
<summary>Solution</summary>

Multiply the first equation by $6$ and the second by $12$ (the least common denominators):

$$
\begin{cases}
3x + 2y = 24 \\
3x - 2y = 0
\end{cases}
$$

Add: $6x = 24 \implies x = 4$. Then $3(4) + 2y = 24 \implies y = 6$.

Check: $\tfrac{4}{2} + \tfrac{6}{3} = 2 + 2 = 4$ ✓, and $\tfrac{4}{4} - \tfrac{6}{6} = 0$ ✓.

The answer is **$(4, 6)$**.

</details>

### Problem 13

Solve for $(x, y)$:

$$
\begin{cases}
2(x + y) - 3y = 1 \\
3(x - 1) + 2y = 9
\end{cases}
$$

<details>
<summary>Solution</summary>

Distribute and combine like terms:

$$
\begin{aligned}
2x + 2y - 3y = 1 &\implies 2x - y = 1 \\
3x - 3 + 2y = 9 &\implies 3x + 2y = 12
\end{aligned}
$$

Multiply the first by $2$: $4x - 2y = 2$. Add to the second: $7x = 14 \implies x = 2$.
Then $2(2) - y = 1 \implies y = 3$.

Check in the originals: $2(2 + 3) - 3(3) = 10 - 9 = 1$ ✓, and
$3(2 - 1) + 2(3) = 3 + 6 = 9$ ✓.

The answer is **$(2, 3)$**.

</details>

### Problem 14

Solve for $(x, y)$:

$$
\begin{cases}
0.3x + 0.2y = 1.3 \\
0.4x - 0.1y = -0.1
\end{cases}
$$

<details>
<summary>Solution</summary>

Multiply both equations by $10$ to clear the decimals:

$$
\begin{cases}
3x + 2y = 13 \\
4x - y = -1
\end{cases}
$$

Solve the second for $y$: $y = 4x + 1$. Substitute into the first:

$$3x + 2(4x + 1) = 13 \implies 11x + 2 = 13 \implies x = 1$$

Then $y = 4(1) + 1 = 5$.

Check: $0.3(1) + 0.2(5) = 0.3 + 1.0 = 1.3$ ✓, and $0.4(1) - 0.1(5) = 0.4 - 0.5 = -0.1$ ✓.

The answer is **$(1, 5)$**.

</details>

## Part E: Special Systems

Solve each system, or explain why it has no solution or infinitely many solutions.

### Problem 15

$$
\begin{cases}
2x - 4y = 6 \\
x - 2y = 5
\end{cases}
$$

<details>
<summary>Solution</summary>

Multiply the second equation by $2$: $2x - 4y = 10$. Subtract it from the first:

$$(2x - 4y) - (2x - 4y) = 6 - 10 \implies 0 = -4$$

This is false no matter what $x$ and $y$ are, so the system has **no solution**.
Geometrically, both lines have slope $\tfrac{1}{2}$ but different $y$-intercepts
($-\tfrac{3}{2}$ and $-\tfrac{5}{2}$): they are parallel and never meet.

</details>

### Problem 16

$$
\begin{cases}
3x + 6y = 9 \\
x + 2y = 3
\end{cases}
$$

<details>
<summary>Solution</summary>

Multiply the second equation by $3$: $3x + 6y = 9$, which is exactly the first equation.
Subtracting gives $0 = 0$, which is always true.

The two equations describe the **same line**, so the system has **infinitely many
solutions** — every point on $x + 2y = 3$, i.e. every pair $\left(x, \tfrac{3 - x}{2}\right)$.
For example, $(3, 0)$, $(1, 1)$, and $(-1, 2)$ all work.

</details>

## Part F: Word Problems

Name your variables, write a system, solve it, and answer in words.

### Problem 17

A school play sells adult tickets for $\$12$ and child tickets for $\$7$. One evening
$40$ tickets were sold for a total of $\$395$. How many of each type were sold?

<details>
<summary>Solution</summary>

Let $a$ be the number of adult tickets and $c$ the number of child tickets:

$$
\begin{cases}
a + c = 40 \\
12a + 7c = 395
\end{cases}
$$

From the first equation, $c = 40 - a$. Substitute:

$$12a + 7(40 - a) = 395 \implies 5a + 280 = 395 \implies 5a = 115 \implies a = 23$$

Then $c = 40 - 23 = 17$.

Check: $23 + 17 = 40$ ✓, and $12(23) + 7(17) = 276 + 119 = 395$ ✓.

They sold **$23$ adult tickets and $17$ child tickets**.

</details>

### Problem 18

The difference of two numbers is $7$. Three times the smaller number plus twice the larger
number is $54$. Find the two numbers.

<details>
<summary>Solution</summary>

Let $x$ be the larger number and $y$ the smaller:

$$
\begin{cases}
x - y = 7 \\
2x + 3y = 54
\end{cases}
$$

From the first equation, $x = y + 7$. Substitute:

$$2(y + 7) + 3y = 54 \implies 5y + 14 = 54 \implies y = 8$$

Then $x = 8 + 7 = 15$.

Check: $15 - 8 = 7$ ✓, and $3(8) + 2(15) = 24 + 30 = 54$ ✓.

The two numbers are **$15$ and $8$**.

</details>
