# Homework: Lesson 3 — Solving Radical Equations
*Fundamental Math / Algebra II*

This homework covers [Lesson 3](./03-solving-radical-equations.md). It includes isolating
and removing a radical, rejecting extraneous solutions, cube-root and rational-exponent
equations, and equations with two radicals. Show every step, and check every candidate in
the **original** equation before you reveal a solution.

## Part A: One Radical, Linear Result

### Problem 1

Solve $\sqrt{x-3}=4$.

<details>
<summary>Solution</summary>

Square: $x-3=16$, so $x=19$.

Check: $\sqrt{16}=4$ ✓.

The answer is $\boxed{x=19}$.

</details>

### Problem 2

Solve $2\sqrt{x+1}-3=7$.

<details>
<summary>Solution</summary>

Isolate: $2\sqrt{x+1}=10$, so $\sqrt{x+1}=5$.

Square: $x+1=25$, so $x=24$.

Check: $2\sqrt{25}-3=10-3=7$ ✓.

The answer is $\boxed{x=24}$.

</details>

### Problem 3

Solve $\sqrt{5x-4}+6=2$.

<details>
<summary>Solution</summary>

Isolate: $\sqrt{5x-4}=-4$.

A square root is never negative, so you can stop here without squaring.

The answer is $\boxed{\text{no real solution}}$.

If you square anyway, you get $5x-4=16$ and $x=4$. But
$\sqrt{16}+6=10\ne 2$, so the check rejects $x=4$.

</details>

## Part B: Quadratic Result and Extraneous Solutions

### Problem 4

Solve $\sqrt{3x+10}=x+2$.

<details>
<summary>Solution</summary>

$$
\begin{aligned}
3x+10&=x^2+4x+4\\
0&=x^2+x-6\\
0&=(x+3)(x-2).
\end{aligned}
$$

The candidates are $x=2$ and $x=-3$.

- $x=2$: $\sqrt{16}=4$ and $2+2=4$ ✓.
- $x=-3$: $\sqrt{1}=1$ but $-3+2=-1$ ✗ (extraneous).

The answer is $\boxed{x=2}$.

</details>

### Problem 5

Solve $x+\sqrt{x-1}=7$.

<details>
<summary>Solution</summary>

Isolate: $\sqrt{x-1}=7-x$. Square:

$$
\begin{aligned}
x-1&=49-14x+x^2\\
0&=x^2-15x+50\\
0&=(x-5)(x-10).
\end{aligned}
$$

- $x=5$: $5+\sqrt{4}=7$ ✓.
- $x=10$: $10+\sqrt{9}=13\ne7$ ✗ (extraneous; here $7-x=-3<0$).

The answer is $\boxed{x=5}$.

</details>

### Problem 6

Solve $\sqrt{4x+5}=x+2$. Do any candidates turn out to be extraneous?

<details>
<summary>Solution</summary>

$$
\begin{aligned}
4x+5&=x^2+4x+4\\
1&=x^2\\
x&=\pm1.
\end{aligned}
$$

- $x=1$: $\sqrt{9}=3$ and $1+2=3$ ✓.
- $x=-1$: $\sqrt{1}=1$ and $-1+2=1$ ✓.

Neither candidate is extraneous. Both make $x+2\ge 0$.

The answer is $\boxed{x=1\text{ or }x=-1}$.

</details>

## Part C: Cube Roots and Rational Exponents

### Problem 7

Solve $\sqrt[3]{4x+3}=3$.

<details>
<summary>Solution</summary>

Cube: $4x+3=27$, so $x=6$.

Check: $\sqrt[3]{27}=3$ ✓.

The answer is $\boxed{x=6}$.

</details>

### Problem 8

Solve $\sqrt[3]{x^2+7}=2$.

<details>
<summary>Solution</summary>

Cube: $x^2+7=8$, so $x^2=1$ and $x=\pm1$.

Check: for both values, $\sqrt[3]{1+7}=\sqrt[3]{8}=2$ ✓. Cubing is reversible, so
neither candidate can be extraneous.

The answer is $\boxed{x=1\text{ or }x=-1}$.

</details>

### Problem 9

Solve $(x-2)^{3/2}=27$.

<details>
<summary>Solution</summary>

The denominator $2$ means a square root, so we need $x-2\ge0$. Undo the cube first, and
then the square root:

$$
\begin{aligned}
\left(\sqrt{x-2}\right)^3&=27\\
\sqrt{x-2}&=3\\
x-2&=9\\
x&=11.
\end{aligned}
$$

Check: $9^{3/2}=(\sqrt9)^3=27$ ✓.

The answer is $\boxed{x=11}$.

</details>

### Problem 10

Solve $2(x+3)^{2/3}=18$.

<details>
<summary>Solution</summary>

Divide by $2$: $(x+3)^{2/3}=9$. Undo the square with $\pm$, then cube:

$$
\sqrt[3]{x+3}=\pm3 \;\Longrightarrow\; x+3=\pm27 \;\Longrightarrow\; x=24\ \text{or}\ x=-30.
$$

Check: $2\cdot 27^{2/3}=2\cdot9=18$ ✓ and $2\cdot(-27)^{2/3}=2\cdot(-3)^2=18$ ✓.

The answer is $\boxed{x=24\text{ or }x=-30}$.

</details>

## Part D: Two Radicals

### Problem 11

Solve $\sqrt{x+7}=\sqrt{2x-1}$.

<details>
<summary>Solution</summary>

Square: $x+7=2x-1$, so $x=8$.

Check: both radicands equal $15$, so both sides are $\sqrt{15}$ ✓.

The answer is $\boxed{x=8}$.

</details>

### Problem 12

Solve $\sqrt{x+9}-\sqrt{x}=1$.

<details>
<summary>Solution</summary>

Isolate: $\sqrt{x+9}=1+\sqrt{x}$. Square:

$$x+9=1+2\sqrt{x}+x \;\Longrightarrow\; 8=2\sqrt{x} \;\Longrightarrow\; \sqrt{x}=4.$$

So $x=16$. Check: $\sqrt{25}-\sqrt{16}=5-4=1$ ✓.

The answer is $\boxed{x=16}$.

</details>

### Problem 13

Solve $\sqrt{3x+1}-\sqrt{x-1}=2$.

<details>
<summary>Solution</summary>

Isolate: $\sqrt{3x+1}=2+\sqrt{x-1}$. Square:

$$
\begin{aligned}
3x+1&=4+4\sqrt{x-1}+(x-1)\\
2x-2&=4\sqrt{x-1}\\
x-1&=2\sqrt{x-1}.
\end{aligned}
$$

Square again: $(x-1)^2=4(x-1)$, so $(x-1)(x-1-4)=0$. This gives $x=1$ or $x=5$.

- $x=1$: $\sqrt4-\sqrt0=2$ ✓.
- $x=5$: $\sqrt{16}-\sqrt4=4-2=2$ ✓.

The answer is $\boxed{x=1\text{ or }x=5}$.

Do not divide $x-1=2\sqrt{x-1}$ by $\sqrt{x-1}$. That step would lose $x=1$, because
there $\sqrt{x-1}=0$.

</details>

## Part E: Error Analysis and Application

### Problem 14

A student solves $\sqrt{x-1}+3=x$ like this:

$$(x-1)+9=x^2 \;\Longrightarrow\; x^2-x-8=0.$$

Explain the error. Then solve the equation correctly.

<details>
<summary>Solution</summary>

The student squared term by term. $(\sqrt{x-1}+3)^2$ is **not** $(x-1)+9$, because
the middle term $6\sqrt{x-1}$ is missing. Isolate the radical first instead:

$$
\begin{aligned}
\sqrt{x-1}&=x-3\\
x-1&=x^2-6x+9\\
0&=x^2-7x+10\\
0&=(x-2)(x-5).
\end{aligned}
$$

- $x=5$: $\sqrt4+3=5$ ✓.
- $x=2$: $\sqrt1+3=4\ne2$ ✗ (extraneous).

The answer is $\boxed{x=5}$.

</details>

### Problem 15

Accident investigators estimate a car's speed $s$ (in mph) from the length $d$ (in feet)
of its skid marks with the formula

$$s=\sqrt{30fd},$$

where $f$ is the road's friction coefficient. On a dry road with $f=0.75$, a car was
travelling at $45$ mph. How long were its skid marks?

<details>
<summary>Solution</summary>

Substitute the known values and square:

$$
\begin{aligned}
45&=\sqrt{30(0.75)d}=\sqrt{22.5d}\\
2025&=22.5d\\
d&=90.
\end{aligned}
$$

Check: $\sqrt{22.5\cdot 90}=\sqrt{2025}=45$ ✓.

The skid marks were $\boxed{90\text{ feet}}$ long.

</details>
