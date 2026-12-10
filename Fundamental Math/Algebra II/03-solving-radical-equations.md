# Lesson 3: Solving Radical Equations
*Fundamental Math / Algebra II*

This lesson is part of Unit 4 (Radical Functions & Rational Exponents) in the
[syllabus](./00-syllabus.md). We solve equations in which the variable is under a radical
by removing the radical with a power. Then we check for **extraneous solutions**, which
are values the algebra produces that do not work in the original equation.

## 1. What Is a Radical Equation?

A **radical equation** has the variable inside a radical, such as a square root or a
cube root. The same is true when the variable is raised to a rational exponent.

| Radical equation | Not a radical equation |
| --- | --- |
| $\sqrt{x+3}=5$ | $x+\sqrt{3}=5$ (the variable is not under the radical) |
| $\sqrt[3]{2x-1}=-3$ | $x^2=7$ (no radical in the equation itself) |
| $(x+1)^{2/3}=4$ | $\sqrt{2}\,x=6$ |

**Big idea:** a radical and a power undo each other.

$$\left(\sqrt{u}\right)^2=u \qquad\qquad \left(\sqrt[3]{u}\right)^3=u.$$

So we isolate the radical and raise both sides to the matching power. That removes the
radical and leaves an equation we already know how to solve, either linear or quadratic.

## 2. Two Facts About Square Roots

Before solving, remember what $\sqrt{u}$ means in the real numbers:

1. **The radicand cannot be negative:** $\sqrt{u}$ is defined only when $u\ge 0$.
2. **The result is never negative:** $\sqrt{u}\ge 0$. The symbol always means the
   *principal* (nonnegative) root.

Fact 2 gives an instant shortcut. If an isolated square root equals a negative number,
the equation has no solution, and you don't need to do any algebra:

$$\sqrt{x-4}=-2 \quad\Longrightarrow\quad \text{no real solution.}$$

## 3. Why Squaring Can Create Extra Solutions

Squaring is **not** a reversible step:

$$a=b \;\Longrightarrow\; a^2=b^2, \qquad\text{but}\qquad a^2=b^2 \;\not\Longrightarrow\; a=b.$$

For example $3^2=(-3)^2$, but $3\ne-3$. When we square both sides, the new equation
accepts every value where $a=b$, and also every value where $a=-b$. The values that
satisfy only $a=-b$ are **extraneous solutions**. They solve the squared equation but
not the original one.

The graph shows this for $\sqrt{x+2}=x$. Squaring gives $x+2=x^2$. That equation
describes where the line $y=x$ meets **both** branches $y=\pm\sqrt{x+2}$, but the original
equation only uses the upper branch.

![A coordinate plane with three graphs. A solid blue curve y equals the square root of x plus 2 starts at (-2, 0) and rises slowly to the right; this is the left side of the original equation. A dashed purple curve y equals negative square root of x plus 2 is its mirror image below the x-axis, labeled as the branch added by squaring. A solid orange line y equals x passes through the origin. The line meets the blue curve at the green point (2, 2), labeled real solution, with the check square root of 4 equals 2. The line meets the dashed purple curve at the red point (-1, -1), labeled extraneous, with the check square root of 1 equals 1, which is not equal to -1. A legend explains that the squared equation x plus 2 equals x squared finds where y equals x meets either branch, but only the blue branch belongs to the real equation.](./images/extraneous-solution-branches.svg)

**Odd roots are safe.** Cubing *is* reversible: $a^3=b^3$ forces $a=b$. Cube-root
equations therefore never create extraneous solutions. A cube root may also equal a
negative number, because $\sqrt[3]{-8}=-2$.

## 4. Core Template: Solving a Radical Equation

1. **Isolate** one radical on one side of the equation.
2. **Quick screen** (square roots only): if the isolated root equals a negative number,
   stop, because there is no solution.
3. **Raise** both sides to the index of the root: square for $\sqrt{\ }$, cube for
   $\sqrt[3]{\ }$.
4. **Solve** the resulting equation, which is usually linear or quadratic.
5. **Repeat** steps 1–4 if a radical remains.
6. **Check every candidate in the original equation.** Reject the ones that fail. For an
   even root, this step is required.

$$
\sqrt{\text{(expression)}}=\text{(other side)}
\;\xrightarrow{\text{square}}\;
\text{expression}=(\text{other side})^2
\;\xrightarrow{\text{solve}}\;
\text{candidates}
\;\xrightarrow{\text{check}}\;
\text{solutions}
$$

### Reading Example: One Square Root

Solve $\sqrt{2x+3}=5$.

$$
\begin{aligned}
\sqrt{2x+3}&=5\\
2x+3&=25\\
2x&=22\\
x&=11.
\end{aligned}
$$

**Check:** $\sqrt{2(11)+3}=\sqrt{25}=5$ ✓. The solution is $\boxed{x=11}$.

The radical was already isolated, so we could square right away. The right side was a
constant, so squaring gave a linear equation.

### Reading Example: Catching an Extraneous Solution

Solve $\sqrt{x+2}=x$. This is the equation in the graph above.

$$
\begin{aligned}
x+2&=x^2\\
0&=x^2-x-2\\
0&=(x-2)(x+1)\\
x&=2 \quad\text{or}\quad x=-1.
\end{aligned}
$$

**Check both candidates:**

- $x=2$: $\sqrt{4}=2$ and the right side is $2$ ✓.
- $x=-1$: $\sqrt{1}=1$ but the right side is $-1$ ✗.

So $x=-1$ is extraneous, and the only solution is $\boxed{x=2}$.

Notice that $x=-1$ makes the radicand positive, so a domain check alone would not
catch it. It fails because the right side is negative, and a square root cannot equal a
negative number. **Always substitute into the original equation.**

## 5. Isolate Before You Square

Solve $\sqrt{x+7}+5=x$.

If you square right away, the left side becomes
$(\sqrt{x+7}+5)^2=x+7+10\sqrt{x+7}+25$. The radical is still there. Instead, isolate the
radical first:

$$
\begin{aligned}
\sqrt{x+7}&=x-5\\
x+7&=(x-5)^2=x^2-10x+25\\
0&=x^2-11x+18\\
0&=(x-9)(x-2)\\
x&=9 \quad\text{or}\quad x=2.
\end{aligned}
$$

**Check:**

- $x=9$: $\sqrt{16}+5=9$ ✓.
- $x=2$: $\sqrt{9}+5=8\ne 2$ ✗. This is extraneous, because the right side $x-5=-3$ is
  negative.

The solution is $\boxed{x=9}$.

Squaring $x-5$ gives the trinomial $x^2-10x+25$, **not** $x^2+25$. Square the whole
binomial.

## 6. Cube-Root Equations

The steps are the same, but you **cube** both sides and you don't need to reject anything.

### Reading Example: A Cube Root Equal to a Negative Number

Solve $\sqrt[3]{2x-5}+7=4$.

$$
\begin{aligned}
\sqrt[3]{2x-5}&=-3\\
2x-5&=(-3)^3=-27\\
2x&=-22\\
x&=-11.
\end{aligned}
$$

**Check:** $\sqrt[3]{-27}+7=-3+7=4$ ✓. The solution is $\boxed{x=-11}$.

For a square root, an isolated value of $-3$ would mean there is no solution. For a cube
root it is fine. The quick screen in step 2 applies to **even** roots only.

## 7. Equations With Two Radicals

If one radical is on each side, square once:

$$\sqrt{x+5}=\sqrt{3x-1}\;\Longrightarrow\; x+5=3x-1\;\Longrightarrow\; x=3.$$

Check: both radicands equal $8$ ✓.

If both radicals are on the **same** side, move one of them across first. Squaring then
leaves a single radical, so isolate it and square a second time.

### Reading Example: Square Twice

Solve $\sqrt{2x+1}-\sqrt{x}=1$.

Move $\sqrt{x}$ to the right, then square. The right side is a binomial:

$$
\begin{aligned}
\sqrt{2x+1}&=1+\sqrt{x}\\
2x+1&=1+2\sqrt{x}+x\\
x&=2\sqrt{x}.
\end{aligned}
$$

One radical remains, and it is already isolated. Square again:

$$
\begin{aligned}
x^2&=4x\\
x(x-4)&=0\\
x&=0 \quad\text{or}\quad x=4.
\end{aligned}
$$

**Check:**

- $x=0$: $\sqrt{1}-\sqrt{0}=1$ ✓.
- $x=4$: $\sqrt{9}-\sqrt{4}=3-2=1$ ✓.

Both work, so the solutions are $\boxed{x=0\text{ or }x=4}$. Checking doesn't *always*
reject a candidate, but you can't know that until you check.

In the second line, $(1+\sqrt{x})^2=1+2\sqrt{x}+x$. The middle term $2\sqrt{x}$ is the
reason a radical survives the first squaring.

## 8. Rational-Exponent Equations

A rational exponent is a radical in disguise: $x^{m/n}=\left(\sqrt[n]{x}\right)^m$. To
solve $u^{m/n}=k$, undo the exponent in two parts. Undo the power $m$ first, and then
undo the root $n$.

### Reading Example: An Even Numerator Gives $\pm$

Solve $(x+1)^{2/3}=4$.

$$
\begin{aligned}
\left(\sqrt[3]{x+1}\right)^2&=4\\
\sqrt[3]{x+1}&=\pm 2 &&\text{(undo the square: both signs)}\\
x+1&=\pm 8 &&\text{(cube)}\\
x&=7 \quad\text{or}\quad x=-9.
\end{aligned}
$$

**Check:** $8^{2/3}=(\sqrt[3]{8})^2=4$ ✓ and $(-8)^{2/3}=(\sqrt[3]{-8})^2=(-2)^2=4$ ✓.
The solutions are $\boxed{x=7\text{ or }x=-9}$.

If the **denominator** is even, as in $x^{3/2}=8$, the base must be nonnegative. In that
case keep only $x\ge 0$: $\sqrt{x}=8^{1/3}=2$, so $x=4$.

## Class Practice 1: Isolate, Then Square

### Problem

Solve $3\sqrt{x-2}+1=13$.

<details>
<summary>Solution</summary>

Isolate the radical: $3\sqrt{x-2}=12$, so $\sqrt{x-2}=4$.

Square: $x-2=16$, so $x=18$.

Check: $3\sqrt{16}+1=13$ ✓.

The answer is $\boxed{x=18}$.

</details>

## Class Practice 2: Check for Extraneous Solutions

### Problem

Solve $\sqrt{x+10}=x-2$.

<details>
<summary>Solution</summary>

$$
\begin{aligned}
x+10&=x^2-4x+4\\
0&=x^2-5x-6\\
0&=(x-6)(x+1).
\end{aligned}
$$

The candidates are $x=6$ and $x=-1$.

- $x=6$: $\sqrt{16}=4$ and $6-2=4$ ✓.
- $x=-1$: $\sqrt{9}=3$ but $-1-2=-3$ ✗ (extraneous).

The answer is $\boxed{x=6}$.

</details>

## Class Practice 3: A Cube Root

### Problem

Solve $\sqrt[3]{5-x}+4=1$.

<details>
<summary>Solution</summary>

Isolate: $\sqrt[3]{5-x}=-3$. Cube: $5-x=-27$, so $x=32$.

Check: $\sqrt[3]{-27}+4=-3+4=1$ ✓.

The answer is $\boxed{x=32}$.

</details>

## Class Practice 4: Two Radicals on One Side

### Problem

Solve $\sqrt{x}+\sqrt{x-5}=5$.

<details>
<summary>Solution</summary>

Isolate one radical: $\sqrt{x-5}=5-\sqrt{x}$. Square:

$$x-5=25-10\sqrt{x}+x \;\Longrightarrow\; 10\sqrt{x}=30 \;\Longrightarrow\; \sqrt{x}=3.$$

So $x=9$. Check: $\sqrt{9}+\sqrt{4}=3+2=5$ ✓.

The answer is $\boxed{x=9}$.

</details>

## Class Practice 5: A Rational Exponent

### Problem

Solve $x^{2/3}=16$.

<details>
<summary>Solution</summary>

$(\sqrt[3]{x})^2=16$, so $\sqrt[3]{x}=\pm4$. Cubing gives $x=\pm64$.

Check: $64^{2/3}=4^2=16$ ✓ and $(-64)^{2/3}=(-4)^2=16$ ✓.

The answer is $\boxed{x=64\text{ or }x=-64}$.

</details>

## Common Mistakes

### 1. Squaring before isolating

Squaring $\sqrt{x+7}+5=x$ as it stands keeps a radical in the middle term. Isolate the
radical first so that squaring removes it.

### 2. Squaring term by term

$(x-5)^2\ne x^2+25$ and $(1+\sqrt{x})^2\ne 1+x$. Square the whole side:
$(a+b)^2=a^2+2ab+b^2$.

### 3. Skipping the check

Every candidate from a square-root equation must be substituted into the **original**
equation. A candidate can make the radicand nonnegative and still fail, as in
$\sqrt{x+2}=x$ at $x=-1$.

### 4. Rejecting negative cube-root values

$\sqrt[3]{u}=-3$ is perfectly valid. The rule "a root can't be negative" applies only to
even roots.

### 5. Forgetting $\pm$ with an even exponent numerator

In $(x+1)^{2/3}=4$, undoing the square gives $\sqrt[3]{x+1}=\pm2$. Dropping the minus
sign loses the solution $x=-9$.

## Key Takeaways

- Isolate the radical, raise both sides to the index, solve, then **check**.
- Squaring can introduce extraneous solutions, because $a^2=b^2$ also allows $a=-b$.
  Cubing cannot introduce them.
- An isolated square root that equals a negative number means there is no solution.
- With two radicals on one side, move one radical across, square, isolate the remaining
  radical, and square again.
- $u^{m/n}=k$: undo the power $m$ (use $\pm$ if $m$ is even), then undo the root $n$.

Next, we will graph square root and cube root functions and see why their shapes explain
the domain restrictions used in this lesson.
