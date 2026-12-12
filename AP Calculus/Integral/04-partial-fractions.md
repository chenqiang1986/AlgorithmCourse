# Lesson 4: Integrating Rational Functions with Partial Fractions
*AP Calculus / Integral* (AP Calculus BC topic)

A rational function is hard to integrate as one fraction but easy once it is split into a sum of small fractions. **Partial fraction decomposition** is that split: it runs "adding fractions with a common denominator" backwards, turning each piece into a $\ln$ (or, beyond the exam, an $\arctan$).

## 1. The idea: un-add the fractions

Adding fractions is easy:

$$
\frac{2}{x-2} + \frac{3}{x+1} = \frac{2(x+1) + 3(x-2)}{(x-2)(x+1)} = \frac{5x-4}{x^2-x-2}.
$$

Integrating the right side directly is hard: it is not a u-sub, because $5x-4$ is not a multiple of $(x^2-x-2)' = 2x-1$. Integrating the left side is easy:

$$
\int \left(\frac{2}{x-2} + \frac{3}{x+1}\right) dx = 2\ln|x-2| + 3\ln|x+1| + C.
$$

So the whole skill is: **given the combined fraction, recover the pieces.**

### Vocabulary

| Term | Meaning | Example |
|---|---|---|
| Rational function | $\dfrac{N(x)}{D(x)}$, both polynomials | $\dfrac{5x-4}{x^2-x-2}$ |
| **Proper** | $\deg N < \deg D$ | $\dfrac{x+7}{x^2-x-6}$ |
| **Improper** | $\deg N \ge \deg D$: divide first | $\dfrac{x^2+1}{x^2-1}$ |
| Linear factor | $(ax+b)$ | $(x-2)$, $(2x+1)$ |
| Irreducible quadratic | $ax^2+bx+c$ with $b^2-4ac<0$ | $x^2+1$, $x^2+2x+5$ |

> **AP scope.** The AP Calculus BC exam tests partial fractions with **distinct (non-repeated) linear factors** only. Section 7 shows repeated and quadratic factors for completeness; they are not on the exam.

## 2. The building blocks

Every piece of a decomposition integrates with one of these:

| Piece | Antiderivative | How |
|---|---|---|
| $\dfrac{A}{x-a}$ | $A\ln\lvert x-a\rvert + C$ | basic $\int \tfrac1u\,du$ |
| $\dfrac{A}{ax+b}$ | $\dfrac{A}{a}\ln\lvert ax+b\rvert + C$ | u-sub; **divide by $a$** |
| $\dfrac{A}{(x-a)^n},\ n\ge2$ | $\dfrac{-A}{(n-1)(x-a)^{n-1}} + C$ | power rule |
| $\dfrac{1}{x^2+k^2}$ | $\dfrac1k\arctan\dfrac{x}{k} + C$ | arctan rule |
| $\dfrac{x}{x^2+k^2}$ | $\tfrac12\ln(x^2+k^2) + C$ | u-sub ($x\,dx = \tfrac12\,d(x^2)$) |

Useful log rule for tidying answers: $\ln|P| - \ln|Q| = \ln\left|\dfrac{P}{Q}\right|$.

## 3. Before you decompose: is it really a partial-fraction problem?

Partial fractions is the **slow** method. Check the fast ones first.

| Integral | Faster method | Result |
|---|---|---|
| $\displaystyle\int \frac{2x-1}{x^2-x-2}\,dx$ | numerator $=$ derivative of denominator: u-sub | $\ln\lvert x^2-x-2\rvert + C$ |
| $\displaystyle\int \frac{1}{x^2+4}\,dx$ | denominator doesn't factor: arctan | $\tfrac12\arctan\tfrac{x}{2} + C$ |
| $\displaystyle\int \frac{1}{x^2+2x+5}\,dx$ | complete the square: $(x+1)^2+4$ | $\tfrac12\arctan\tfrac{x+1}{2} + C$ |
| $\displaystyle\int \frac{1}{(x-3)^2}\,dx$ | single power: power rule | $-\dfrac{1}{x-3} + C$ |
| $\displaystyle\int \frac{5x-4}{x^2-x-2}\,dx$ | none: **partial fractions** | $2\ln\lvert x-2\rvert + 3\ln\lvert x+1\rvert + C$ |

> **Rule of thumb:** use partial fractions when the denominator **factors into different linear factors** and the numerator is **not** a multiple of the denominator's derivative.

## 4. The procedure

1. **Divide if improper.** If $\deg N \ge \deg D$, long-divide: $\dfrac{N}{D} = Q(x) + \dfrac{R(x)}{D(x)}$ with $\deg R < \deg D$.
2. **Factor the denominator** completely.
3. **Set up** one unknown fraction per factor:
   $$
   \frac{R(x)}{(x-a)(x-b)(x-c)} = \frac{A}{x-a} + \frac{B}{x-b} + \frac{C}{x-c}.
   $$
4. **Solve for the constants** (cover-up method below, or match coefficients).
5. **Integrate each piece** using Section 2; combine logs if asked.

### 4.1 Solving for the constants: the cover-up method (fastest)

For a distinct linear factor $(x-a)$: **cover** that factor in the original fraction, then **plug in $x = a$** into what is left. The number you get is its coefficient.

![Two side-by-side panels showing the cover-up method on the fraction 5x minus 4 over the product of x minus 2 and x plus 1, which equals A over x minus 2 plus B over x plus 1. The left blue panel, titled find A, hides the factor x minus 2 under a box labeled covered and plugs x equals 2 into what remains, giving 5 times 2 minus 4 over 2 plus 1, which is 6 over 3, so A equals 2. The right orange panel, titled find B, hides the factor x plus 1 and plugs in x equals negative 1, giving negative 9 over negative 3, so B equals 3. Arrows from both panels point down to a green result box: the integral equals 2 ln of absolute value of x minus 2 plus 3 ln of absolute value of x plus 1 plus C.](images/partial-fraction-cover-up.svg)

**Why it works.** Multiply both sides by $(x-2)$:

$$
\frac{5x-4}{x+1} = A + \frac{B(x-2)}{x+1}.
$$

At $x = 2$ the $B$ term vanishes, leaving $A = \dfrac{5(2)-4}{2+1} = 2$. Covering is just a shortcut for this multiply-then-plug-in step.

### 4.2 Solving for the constants: clear denominators (always works)

Multiply through by the full denominator, then either plug in convenient $x$ values or match coefficients:

$$
5x - 4 = A(x+1) + B(x-2).
$$

- **Plug in:** $x=2 \Rightarrow 6 = 3A \Rightarrow A = 2$; $\ x=-1 \Rightarrow -9 = -3B \Rightarrow B = 3$.
- **Match coefficients:** $x$: $A + B = 5$; constant: $A - 2B = -4$. Same answer.

**Always check** by re-adding the pieces, or by plugging one extra $x$ value (e.g. $x=0$: left $\tfrac{-4}{-2} = 2$; right $\tfrac{2}{-2} + \tfrac{3}{1} = 2$ ✓).

## 5. Worked examples

### Example 1: the classic $\dfrac{1}{x^2-1}$

$$
\frac{1}{(x-1)(x+1)} = \frac{A}{x-1} + \frac{B}{x+1}
$$

Cover-up: $A = \dfrac{1}{1+1} = \tfrac12$, $\;B = \dfrac{1}{-1-1} = -\tfrac12$.

$$
\int \frac{dx}{x^2-1} = \tfrac12\ln|x-1| - \tfrac12\ln|x+1| + C = \tfrac12\ln\left|\frac{x-1}{x+1}\right| + C
$$

### Example 2: three linear factors

$\displaystyle\int \frac{x^2+2x-1}{x^3-x}\,dx$. Factor: $x^3 - x = x(x-1)(x+1)$.

| Factor | Plug in | Coefficient |
|---|---|---|
| $x$ | $x=0$ | $A = \dfrac{-1}{(-1)(1)} = 1$ |
| $x-1$ | $x=1$ | $B = \dfrac{1+2-1}{(1)(2)} = 1$ |
| $x+1$ | $x=-1$ | $C = \dfrac{1-2-1}{(-1)(-2)} = -1$ |

$$
\int \left(\frac1x + \frac{1}{x-1} - \frac{1}{x+1}\right) dx = \ln|x| + \ln|x-1| - \ln|x+1| + C
$$

### Example 3: improper fraction, divide first

$\displaystyle\int \frac{x^2+1}{x^2-1}\,dx$. Degrees are equal, so divide:

$$
\frac{x^2+1}{x^2-1} = 1 + \frac{2}{x^2-1} = 1 + \frac{1}{x-1} - \frac{1}{x+1}
$$

(the last step is Example 1 times $2$).

$$
\int \frac{x^2+1}{x^2-1}\,dx = x + \ln|x-1| - \ln|x+1| + C
$$

**Gotcha:** skipping the division and writing $\dfrac{x^2+1}{x^2-1} = \dfrac{A}{x-1} + \dfrac{B}{x+1}$ gives wrong constants: the right side is always proper, so it can never equal an improper fraction.

### Example 4: a definite integral

$\displaystyle\int_2^3 \frac{dx}{x^2-x}$. Factor $x(x-1)$; cover-up gives $A = \tfrac{1}{0-1} = -1$ (for $x$) and $B = \tfrac11 = 1$ (for $x-1$).

$$
\begin{aligned}
\int_2^3 \left(\frac{1}{x-1} - \frac1x\right) dx
&= \Big[\ln|x-1| - \ln|x|\Big]_2^3 \\
&= (\ln 2 - \ln 3) - (\ln 1 - \ln 2) \\
&= 2\ln 2 - \ln 3 = \ln\tfrac43.
\end{aligned}
$$

### Example 5: the logistic equation (AP BC favorite)

Solve $\dfrac{dP}{dt} = kP(L-P)$. Separate: $\displaystyle\int \frac{dP}{P(L-P)} = \int k\,dt$.

Cover-up on $\dfrac{1}{P(L-P)}$: at $P=0$, $A = \tfrac1L$; at $P=L$, $B = \tfrac1L$.

$$
\begin{aligned}
\frac1L\int \left(\frac1P + \frac{1}{L-P}\right) dP &= kt + C \\
\frac1L\Big(\ln|P| - \ln|L-P|\Big) &= kt + C \qquad \text{(note the } -\text{ from } \tfrac{d}{dP}(L-P) = -1\text{)} \\
\frac{P}{L-P} &= M e^{Lkt} \\
P &= \frac{L}{1 + Be^{-Lkt}}.
\end{aligned}
$$

This is where the familiar logistic formula comes from: $P \to L$ as $t \to \infty$.

## 6. Common mistakes

| Mistake | Why it fails | Fix |
|---|---|---|
| Decomposing an improper fraction | a proper sum can't equal it | long-divide first |
| $\int \tfrac{1}{2x+1}\,dx = \ln\lvert 2x+1\rvert$ | missing chain-rule factor | $\tfrac12\ln\lvert 2x+1\rvert$ |
| $\int \tfrac{1}{3-x}\,dx = \ln\lvert 3-x\rvert$ | inside derivative is $-1$ | $-\ln\lvert 3-x\rvert$ |
| Dropping absolute values | $\ln$ needs a positive argument | keep $\lvert\ \rvert$ (except on $x^2+k^2$) |
| Using partial fractions on $\tfrac{2x-1}{x^2-x-2}$ | works, but u-sub is one line | check u-sub first |
| Using $\tfrac{A}{x^2+1}$ for a quadratic factor | quadratics need $\tfrac{Bx+C}{x^2+1}$ | see Section 7 |
| Cover-up on a repeated factor's lower power | cover-up only finds the top power | match coefficients for the rest |
| Not factoring completely | $x^3 - x$ has three factors, not two | factor out $x$ first |

## 7. Beyond the AP exam: repeated and quadratic factors

**Setup rules.** Each factor contributes:

| Factor in denominator | Terms in the decomposition |
|---|---|
| $(x-a)$ | $\dfrac{A}{x-a}$ |
| $(x-a)^n$ | $\dfrac{A_1}{x-a} + \dfrac{A_2}{(x-a)^2} + \cdots + \dfrac{A_n}{(x-a)^n}$ |
| $x^2+bx+c$ (irreducible) | $\dfrac{Bx + C}{x^2+bx+c}$ |

**Repeated linear:** $\displaystyle\int \frac{dx}{x^2(x+1)}$, with $\dfrac{1}{x^2(x+1)} = \dfrac{A}{x} + \dfrac{B}{x^2} + \dfrac{C}{x+1}$.

- Cover-up for the **top power** $x^2$ at $x=0$: $B = 1$. Cover $(x+1)$ at $x=-1$: $C = 1$.
- $A$ by matching the $x^2$ coefficient in $1 = Ax(x+1) + B(x+1) + Cx^2$: $\ A + C = 0 \Rightarrow A = -1$.

$$
\int \left(-\frac1x + \frac{1}{x^2} + \frac{1}{x+1}\right) dx = -\ln|x| - \frac1x + \ln|x+1| + C
$$

**Irreducible quadratic:** $\displaystyle\int \frac{dx}{x(x^2+1)}$, with $\dfrac{1}{x(x^2+1)} = \dfrac{A}{x} + \dfrac{Bx+C}{x^2+1}$.

- Cover $x$ at $x=0$: $A = 1$. Then $1 = (x^2+1) + (Bx+C)x$: $\ x^2$: $1 + B = 0 \Rightarrow B=-1$; $\ x$: $C = 0$.

$$
\int \left(\frac1x - \frac{x}{x^2+1}\right) dx = \ln|x| - \tfrac12\ln(x^2+1) + C
$$

## 8. Class Practice

### Class Practice 1

Evaluate $\displaystyle\int \frac{dx}{x^2-4}$.

<details>
<summary>Solution</summary>

$\dfrac{1}{(x-2)(x+2)}$: cover-up gives $A = \tfrac{1}{4}$ (at $x=2$) and $B = -\tfrac14$ (at $x=-2$).

$$
\int \frac{dx}{x^2-4} = \tfrac14\ln|x-2| - \tfrac14\ln|x+2| + C = \tfrac14\ln\left|\frac{x-2}{x+2}\right| + C
$$

</details>

### Class Practice 2

Evaluate $\displaystyle\int \frac{x+7}{x^2-x-6}\,dx$.

<details>
<summary>Solution</summary>

$x^2 - x - 6 = (x-3)(x+2)$. Cover-up: $A = \dfrac{3+7}{3+2} = 2$; $\ B = \dfrac{-2+7}{-2-3} = -1$.

Check: $2(x+2) - (x-3) = x + 7$ ✓.

$$
\int \frac{x+7}{x^2-x-6}\,dx = 2\ln|x-3| - \ln|x+2| + C
$$

</details>

### Class Practice 3

Evaluate $\displaystyle\int_0^1 \frac{2}{(x+1)(x+2)}\,dx$.

<details>
<summary>Solution</summary>

Cover-up: $A = \dfrac{2}{-1+2} = 2$; $\ B = \dfrac{2}{-2+1} = -2$.

$$
\Big[2\ln|x+1| - 2\ln|x+2|\Big]_0^1 = (2\ln 2 - 2\ln 3) - (0 - 2\ln 2) = 4\ln 2 - 2\ln 3 = 2\ln\tfrac43
$$

The answer is $\mathbf{2\ln\tfrac43}$.

</details>

### Class Practice 4

Evaluate $\displaystyle\int \frac{x^3+x}{x^2-1}\,dx$.

<details>
<summary>Solution</summary>

Improper, so divide: $x^3 + x = x(x^2-1) + 2x$, so

$$
\frac{x^3+x}{x^2-1} = x + \frac{2x}{x^2-1}.
$$

The remainder is $\dfrac{(x^2-1)'}{x^2-1}$, a u-sub, so no decomposition is needed:

$$
\int \frac{x^3+x}{x^2-1}\,dx = \frac{x^2}{2} + \ln|x^2-1| + C
$$

(Partial fractions would also work: $\tfrac{2x}{x^2-1} = \tfrac{1}{x-1} + \tfrac{1}{x+1}$, giving the same answer.)

</details>

### Class Practice 5

What is the fastest method for $\displaystyle\int \frac{2x+3}{x^2+3x}\,dx$?

(A) Partial fractions $\qquad$ (B) u-substitution $\qquad$ (C) Integration by parts $\qquad$ (D) Long division first

<details>
<summary>Solution</summary>

$(x^2+3x)' = 2x + 3$, exactly the numerator. So $\int \dfrac{2x+3}{x^2+3x}\,dx = \ln|x^2+3x| + C$ in one line. Partial fractions also works but takes longer; long division doesn't apply because the fraction is already proper.

The answer is **(B) u-substitution**.

</details>

### Class Practice 6 (with [Lesson 3](./03-improper-integrals-cheatsheet.md))

Evaluate $\displaystyle\int_2^\infty \frac{dx}{x^2-1}$, or show it diverges.

<details>
<summary>Solution</summary>

From Example 1, an antiderivative is $\tfrac12\ln\left|\dfrac{x-1}{x+1}\right|$. The infinite bound needs a limit:

$$
\lim_{b\to\infty} \tfrac12\ln\left|\frac{b-1}{b+1}\right| - \tfrac12\ln\frac{1}{3} = \tfrac12\ln 1 + \tfrac12\ln 3 = \tfrac12\ln 3
$$

It converges; the answer is $\mathbf{\tfrac12\ln 3}$. (Combining the logs first matters: $\ln(b-1)$ and $\ln(b+1)$ each go to $\infty$, and $\infty - \infty$ tells you nothing.)

</details>

### Class Practice 7 (AP-style logistic)

Solve $\dfrac{dy}{dt} = 2y(3-y)$ with $y(0) = 1$.

<details>
<summary>Solution</summary>

Separate and decompose: $\dfrac{1}{y(3-y)} = \dfrac{1/3}{y} + \dfrac{1/3}{3-y}$.

$$
\begin{aligned}
\tfrac13\Big(\ln|y| - \ln|3-y|\Big) &= 2t + C \\
\ln\frac{y}{3-y} &= 6t + C' \qquad (0<y<3) \\
y(0)=1:\quad C' &= \ln\tfrac12 \\
\frac{y}{3-y} &= \tfrac12 e^{6t} \\
y &= \frac{3}{1 + 2e^{-6t}}.
\end{aligned}
$$

Check: $y(0) = \tfrac33 = 1$ ✓, and $y \to 3$ as $t\to\infty$ ✓.

</details>

## 9. Key Takeaways

- Partial fractions **un-adds** a rational function into simple pieces that integrate to $\ln$'s.
- Check faster methods first: **u-sub** (numerator is the denominator's derivative), **arctan** (denominator doesn't factor), **power rule** (single power).
- **Improper? Divide first.** Then factor the denominator completely.
- Distinct linear factors (the AP case): **cover up and plug in** to get each coefficient in seconds.
- Watch chain-rule factors: $\int \tfrac{1}{ax+b}\,dx = \tfrac1a\ln|ax+b|$, and $\int \tfrac{1}{L-P}\,dP = -\ln|L-P|$.
- Combine logs before taking limits in improper integrals.
- Partial fractions is how the **logistic** solution $P = \dfrac{L}{1+Be^{-Lkt}}$ is derived.
