# Improper Integrals Cheatsheet
*AP Calculus / Integral* (AP Calculus BC topic)

The Fundamental Theorem of Calculus, $\int_a^b f\,dx = F(b) - F(a)$, comes with a condition that is easy to forget: **$f$ must be continuous on the whole interval $[a,b]$**. An improper integral is one where that condition breaks, because a bound is infinite or because $f$ blows up somewhere in $[a,b]$.

The whole skill is one habit: **before you plug in any bounds, find every vertical asymptote in $[a,b]$, split the integral there, and replace each bad spot with a limit.** Plugging in the bounds blindly can give a finite, confident, completely wrong answer.

## 1. The trap: blind FTC

![A graph of y equals 1 over x squared from x equals negative 1 to 1, with a red dashed vertical asymptote at x equals 0. The area under both halves is shaded and labeled as going to infinity. A red box on the right shows the blind FTC calculation, negative 1 over x evaluated from negative 1 to 1, which gives negative 2, and notes that a positive graph cannot have negative area because FTC needs f continuous on the interval. A green box shows the correct method: split at x equals 0, the left piece is the limit as b goes to 0 from the left of negative 1 over b minus 1, which is positive infinity, so the whole integral diverges.](images/improper-blind-ftc-trap.svg)

$$
\int_{-1}^{1}\frac{1}{x^2}\,dx \;\overset{\text{blind}}{=}\; \Big[-\tfrac1x\Big]_{-1}^{1} = -1 - 1 = -2 \qquad \textbf{WRONG}
$$

$\tfrac{1}{x^2} > 0$ everywhere, so a negative answer is impossible. The problem is $x = 0$, a vertical asymptote **inside** $[-1, 1]$. Split there:

$$
\int_{-1}^{0}\frac{1}{x^2}\,dx = \lim_{b\to 0^-}\Big[-\tfrac1x\Big]_{-1}^{b} = \lim_{b\to 0^-}\left(-\tfrac1b - 1\right) = +\infty
$$

One piece diverges, so **the whole integral diverges**.

More examples of blind FTC producing nonsense:

| Integral | Blind FTC says | Hidden asymptote | Truth |
|---|---|---|---|
| $\int_{-1}^{1}\frac1x\,dx$ | $\ln 1 - \ln 1 = 0$ | $x = 0$ | diverges (each half is infinite; they do **not** cancel) |
| $\int_{0}^{\pi}\sec^2 x\,dx$ | $\tan\pi - \tan 0 = 0$ | $x = \tfrac\pi2$ | diverges |
| $\int_{0}^{4}\frac{1}{x-2}\,dx$ | $\ln 2 - \ln 2 = 0$ | $x = 2$ | diverges |
| $\int_{0}^{2}\frac{1}{x^2-1}\,dx$ | $-\tfrac12\ln 3$ | $x = 1$ (only visible after factoring) | diverges |

## 2. The procedure

$$
\boxed{\;\text{Scan} \;\to\; \text{Split} \;\to\; \text{Limit} \;\to\; \text{Judge}\;}
$$

1. **Scan.** List every "bad point":
   - an infinite bound, $\pm\infty$;
   - every vertical asymptote of $f$ that lies in $[a,b]$, **including the endpoints $a$ and $b$**.
2. **Split.** Cut $[a,b]$ so that **each piece has exactly one bad point, and it sits at an end of the piece**. Two bad points next to each other (like an asymptote at $0$ and a bound of $\infty$) need a cut between them; any convenient number works.
3. **Limit.** In each piece, replace the bad end with a variable and take a one-sided limit toward it:

   | Bad spot | Rewrite as |
   |---|---|
   | upper bound $\infty$ | $\displaystyle\int_a^\infty f\,dx = \lim_{b\to\infty}\int_a^b f\,dx$ |
   | lower bound $-\infty$ | $\displaystyle\int_{-\infty}^b f\,dx = \lim_{a\to-\infty}\int_a^b f\,dx$ |
   | asymptote at the right end $c$ | $\displaystyle\int_a^c f\,dx = \lim_{t\to c^-}\int_a^t f\,dx$ |
   | asymptote at the left end $c$ | $\displaystyle\int_c^b f\,dx = \lim_{t\to c^+}\int_t^b f\,dx$ |

4. **Judge.** Each piece **converges** (finite limit) or **diverges** (infinite or no limit).
   - **All** pieces converge: the integral converges, and its value is the sum.
   - **Any** piece diverges: the integral diverges. Stop. You never get to cancel $\infty - \infty$.

> **AP scoring note:** writing $\lim$ is required. On a free-response question, $\int_1^\infty \tfrac1{x^2}\,dx = \big[-\tfrac1x\big]_1^\infty$ with "$\tfrac1\infty = 0$" loses the point. Write $\lim_{b\to\infty}\big[-\tfrac1x\big]_1^b$.

## 3. How to find the vertical asymptotes

Look for places where the integrand is **undefined and blows up**. These are the usual suspects:

| Integrand contains | Blows up where | Example inside an interval |
|---|---|---|
| $\dfrac{1}{(x-c)^p}$, $p > 0$ (includes $\tfrac{1}{\sqrt{x-c}}$, $\tfrac{1}{\sqrt[3]{x-c}}$) | $x = c$ | $\int_0^3 \frac{dx}{(x-1)^{2/3}}$: $x = 1$ |
| a rational function | zeros of the denominator **after canceling common factors** | $\frac{1}{x^2-3x+2} = \frac{1}{(x-1)(x-2)}$: $x = 1, 2$ |
| $\ln(g(x))$ | where $g(x) = 0$ | $\int_0^1 \ln x\,dx$: $x = 0$ |
| $\tan x$, $\sec x$ | $x = \tfrac\pi2 + k\pi$ | $\int_0^\pi \sec^2 x\,dx$: $x = \tfrac\pi2$ |
| $\cot x$, $\csc x$ | $x = k\pi$ | $\int_0^{\pi/2}\cot x\,dx$: $x = 0$ |
| $\dfrac{1}{\sqrt{1-x^2}}$ | $x = \pm 1$ | $\int_0^1 \frac{dx}{\sqrt{1-x^2}}$: $x = 1$ |

**Not a problem:**

- **Asymptotes outside $[a,b]$.** $\int_2^3 \frac{dx}{(x-1)^2}$ is a normal integral: $x = 1$ is not in $[2, 3]$. Blind FTC is fine: $\big[-\tfrac{1}{x-1}\big]_2^3 = \tfrac12$.
- **Holes (removable discontinuities).** $\frac{x^2-1}{x-1} = x + 1$ for $x \neq 1$. The graph has a missing point, not an asymptote, and the area is unaffected: $\int_0^2 \frac{x^2-1}{x-1}\,dx = \int_0^2 (x+1)\,dx = 4$.

> **Habit:** before integrating any rational function, **factor the denominator** and check each zero against $[a,b]$.

## 4. The p-integrals: memorize these

| Integral | Converges when | Value | Diverges when |
|---|---|---|---|
| $\displaystyle\int_1^\infty \frac{1}{x^p}\,dx$ (tail at $\infty$) | $p > 1$ | $\dfrac{1}{p-1}$ | $p \le 1$ |
| $\displaystyle\int_0^1 \frac{1}{x^p}\,dx$ (asymptote at $0$) | $p < 1$ | $\dfrac{1}{1-p}$ | $p \ge 1$ |
| $\displaystyle\int_0^\infty \frac{1}{x^p}\,dx$ | never | | always (one of the two pieces fails) |

The same rule holds for an asymptote at any point $c$: $\int_c^{c+1}\frac{dx}{(x-c)^p}$ converges exactly when $p < 1$.

**Memory hook:** at $\infty$ you need the graph to fall **fast** ($p > 1$); near an asymptote you need it to rise **slowly** ($p < 1$). $p = 1$ (that is, $\tfrac1x$) fails both.

## 5. Limit facts you will need

| Limit | Value | Why |
|---|---|---|
| $\lim_{b\to\infty} e^{-b}$ | $0$ | |
| $\lim_{b\to\infty} b^n e^{-b}$ | $0$ | exponentials beat polynomials (L'Hôpital) |
| $\lim_{b\to\infty} \ln b$ | $\infty$ | slow, but unbounded |
| $\lim_{b\to\infty} \frac{\ln b}{b}$ | $0$ | polynomials beat logs |
| $\lim_{b\to\infty} \arctan b$ | $\tfrac\pi2$ | ($-\tfrac\pi2$ as $b\to-\infty$) |
| $\lim_{t\to 0^+} \ln t$ | $-\infty$ | |
| $\lim_{t\to 0^+} t\ln t$ | $0$ | write as $\frac{\ln t}{1/t}$, then L'Hôpital |
| $\lim_{t\to(\pi/2)^-} \tan t$ | $+\infty$ | |

## 6. Worked examples

### Example 1: infinite bound

$$
\int_0^\infty x\,e^{-x}\,dx = \lim_{b\to\infty}\Big[-x\,e^{-x} - e^{-x}\Big]_0^b = \lim_{b\to\infty}\left(-b\,e^{-b} - e^{-b}\right) - (0 - 1) = 0 + 1 = 1
$$

(Antiderivative by parts, see [the integration by parts cheatsheet](./02-integration-by-parts-cheatsheet.md).)

### Example 2: asymptote at an endpoint, converges

$x = 0$ is a bad point because $\ln 0$ is undefined.

$$
\int_0^1 \ln x\,dx = \lim_{t\to 0^+}\Big[x\ln x - x\Big]_t^1 = (0 - 1) - \lim_{t\to 0^+}\left(t\ln t - t\right) = -1 - 0 = -1
$$

### Example 3: asymptote inside, converges

$\displaystyle\int_0^3 \frac{dx}{(x-1)^{2/3}}$. Scan: $x = 1$ is inside $[0,3]$. Split there. Antiderivative: $3(x-1)^{1/3}$.

$$
\int_0^1 = \lim_{t\to1^-}\Big[3(x-1)^{1/3}\Big]_0^t = 0 - 3(-1) = 3
\qquad
\int_1^3 = \lim_{t\to1^+}\Big[3(x-1)^{1/3}\Big]_t^3 = 3\sqrt[3]{2} - 0
$$

Both converge, so $\displaystyle\int_0^3 \frac{dx}{(x-1)^{2/3}} = 3 + 3\sqrt[3]{2}$.

> **Why blind FTC sometimes "works":** here $F(x) = 3(x-1)^{1/3}$ is continuous at $x = 1$, so plugging in $0$ and $3$ happens to give the right number. In Section 1, $F(x) = -\tfrac1x$ itself blows up at $0$, and the answer was garbage. You can't tell which case you're in without taking the limits, and the AP exam requires them anyway.

### Example 4: two asymptotes inside

$\displaystyle\int_0^3 \frac{dx}{x^2-3x+2}$. Factor: $\frac{1}{(x-1)(x-2)}$, so $x = 1$ and $x = 2$ are both inside $[0, 3]$.

Split so each piece has **one** bad point at **one** end:

$$
\int_0^3 = \int_0^1 + \int_1^{1.5} + \int_{1.5}^2 + \int_2^3
$$

Partial fractions: $\frac{1}{(x-1)(x-2)} = \frac{1}{x-2} - \frac{1}{x-1}$, so $F(x) = \ln\left|\frac{x-2}{x-1}\right|$.

$$
\int_0^1 = \lim_{t\to1^-}\left(\ln\left|\tfrac{t-2}{t-1}\right| - \ln 2\right) = +\infty
$$

The first piece diverges, so the whole integral **diverges**. No need to check the other three.

### Example 5: both bounds infinite

$\displaystyle\int_{-\infty}^{\infty}\frac{dx}{1+x^2}$. Two bad points ($-\infty$ and $\infty$); cut at any number, say $0$.

$$
\int_{-\infty}^{0} = \lim_{a\to-\infty}\big(\arctan 0 - \arctan a\big) = \tfrac\pi2
\qquad
\int_{0}^{\infty} = \lim_{b\to\infty}\big(\arctan b - \arctan 0\big) = \tfrac\pi2
$$

Total: $\pi$.

**Trap:** $\displaystyle\int_{-\infty}^{\infty}\frac{x}{1+x^2}\,dx$ is **not** $0$ even though the integrand is odd. Each half is $\pm\lim \tfrac12\ln(1+b^2) = \pm\infty$, so it diverges. Never use a single $\lim_{b\to\infty}\int_{-b}^{b}$: the two ends need **separate** limits.

### Example 6: an asymptote and an infinite bound

$\displaystyle\int_0^\infty \frac{dx}{x^2}$. Bad points: $x = 0$ (asymptote) and $\infty$. Cut between them at $1$:

$$
\int_0^1 \frac{dx}{x^2} \;\text{diverges } (p = 2 \ge 1), \qquad \int_1^\infty \frac{dx}{x^2} = 1
$$

One piece diverges, so the integral **diverges**.

## 7. Common mistakes

| Mistake | Example | Fix |
|---|---|---|
| plugging in bounds without scanning | $\int_{-1}^1 \frac{dx}{x^2} = -2$ | scan $[a,b]$ for asymptotes **first** |
| only checking the endpoints, missing an interior asymptote | $\int_0^\pi \sec^2 x\,dx = 0$ | check every point in $[a,b]$, not just $a$ and $b$ |
| not factoring the denominator | $\int_0^2 \frac{dx}{x^2-1}$ looks harmless | factor, then test each zero |
| letting $\infty - \infty = 0$ | $\int_{-1}^1 \frac{dx}{x} = 0$ | each piece must converge **on its own** |
| using one symmetric limit for $(-\infty, \infty)$ | $\lim_{b\to\infty}\int_{-b}^b x\,dx = 0$ | split, use two independent limits |
| a piece with two bad points | $\int_0^\infty \frac{dx}{x^2}$ as one limit | cut between the bad points |
| writing $\tfrac1\infty$ or $F(\infty)$ | $\big[-\tfrac1x\big]_1^\infty$ | write $\lim_{b\to\infty}$ |
| mixing up the p-test directions | "$\int_0^1 \frac{dx}{x^2}$ converges because $p > 1$" | $p > 1$ is for $\infty$; $p < 1$ is for asymptotes |
| treating a hole as an asymptote | $\int_0^2 \frac{x^2-1}{x-1}\,dx$ "improper" | cancel first; a hole doesn't change the area |

## 8. Class Practice

### Class Practice 1

Evaluate $\displaystyle\int_1^\infty \frac{dx}{x^3}$.

<details>
<summary>Solution</summary>

One bad point: $\infty$.

$$
\lim_{b\to\infty}\Big[-\tfrac{1}{2x^2}\Big]_1^b = \lim_{b\to\infty}\left(-\tfrac{1}{2b^2} + \tfrac12\right) = \tfrac12
$$

Matches the p-integral formula: $\frac{1}{p-1} = \frac12$.

</details>

### Class Practice 2

Evaluate $\displaystyle\int_0^8 \frac{dx}{\sqrt[3]{x}}$.

<details>
<summary>Solution</summary>

Scan: $x = 0$ is an asymptote at the left end. Antiderivative of $x^{-1/3}$ is $\tfrac32 x^{2/3}$.

$$
\lim_{t\to0^+}\Big[\tfrac32 x^{2/3}\Big]_t^8 = \tfrac32\cdot 4 - 0 = 6
$$

</details>

### Class Practice 3

A student writes $\displaystyle\int_{-1}^{2}\frac{dx}{x^3} = \Big[-\frac{1}{2x^2}\Big]_{-1}^{2} = -\frac18 + \frac12 = \frac38$. What is wrong, and what is the correct answer?

<details>
<summary>Solution</summary>

$x = 0$ is a vertical asymptote inside $[-1, 2]$, so FTC does not apply. Split at $0$:

$$
\int_0^2 \frac{dx}{x^3} = \lim_{t\to0^+}\Big[-\tfrac{1}{2x^2}\Big]_t^2 = -\tfrac18 + \lim_{t\to0^+}\tfrac{1}{2t^2} = +\infty
$$

That piece diverges, so the integral **diverges**.

</details>

### Class Practice 4

$\displaystyle\int_0^2 \frac{dx}{x^2-1}$ equals

(A) $-\tfrac12\ln 3$ $\qquad$ (B) $\tfrac12\ln 3$ $\qquad$ (C) $0$ $\qquad$ (D) The integral diverges.

<details>
<summary>Solution</summary>

**(D).** Factor: $x^2 - 1 = (x-1)(x+1)$, so $x = 1$ is an asymptote inside $[0,2]$. With $F(x) = \tfrac12\ln\left|\frac{x-1}{x+1}\right|$,

$$
\int_0^1 = \lim_{t\to1^-}\tfrac12\ln\left|\tfrac{t-1}{t+1}\right| - 0 = -\infty
$$

(A) is the blind-FTC answer.

</details>

### Class Practice 5

Evaluate $\displaystyle\int_{-2}^{2}\frac{dx}{(x+1)^{2/3}}$.

<details>
<summary>Solution</summary>

Scan: $x = -1$ is inside $[-2, 2]$. Antiderivative: $3(x+1)^{1/3}$.

$$
\int_{-2}^{-1} = \lim_{t\to-1^-}\Big[3(x+1)^{1/3}\Big]_{-2}^{t} = 0 - 3(-1) = 3
\qquad
\int_{-1}^{2} = \lim_{t\to-1^+}\Big[3(x+1)^{1/3}\Big]_{t}^{2} = 3\sqrt[3]{3}
$$

Both converge: the answer is $3 + 3\sqrt[3]{3}$.

</details>

### Class Practice 6

Evaluate $\displaystyle\int_0^\infty x\,e^{-x^2}\,dx$.

<details>
<summary>Solution</summary>

u-sub (or $x\,dx = \tfrac12\,d(x^2)$): antiderivative is $-\tfrac12 e^{-x^2}$.

$$
\lim_{b\to\infty}\Big[-\tfrac12 e^{-x^2}\Big]_0^b = \lim_{b\to\infty}\left(-\tfrac12 e^{-b^2}\right) + \tfrac12 = \tfrac12
$$

</details>

### Class Practice 7

Evaluate $\displaystyle\int_{-\infty}^{\infty}\frac{dx}{x^2+4}$.

<details>
<summary>Solution</summary>

Antiderivative: $\tfrac12\arctan\tfrac x2$. Split at $0$:

$$
\int_{-\infty}^{0} = \lim_{a\to-\infty}\left(0 - \tfrac12\arctan\tfrac a2\right) = \tfrac\pi4,
\qquad
\int_{0}^{\infty} = \lim_{b\to\infty}\tfrac12\arctan\tfrac b2 = \tfrac\pi4
$$

Total: $\tfrac\pi2$.

</details>

### Class Practice 8

Evaluate $\displaystyle\int_0^\infty \frac{dx}{\sqrt{x}\,(1+x)}$.

<details>
<summary>Solution</summary>

Scan: $x = 0$ (asymptote) **and** $\infty$. Cut between them at $1$.

Antiderivative: let $u = \sqrt x$, $du = \frac{dx}{2\sqrt x}$, so the integrand becomes $\frac{2\,du}{1+u^2}$, giving $2\arctan\sqrt x$.

$$
\int_0^1 = \lim_{t\to0^+}\Big[2\arctan\sqrt x\Big]_t^1 = 2\cdot\tfrac\pi4 - 0 = \tfrac\pi2
\qquad
\int_1^\infty = \lim_{b\to\infty}\Big[2\arctan\sqrt x\Big]_1^b = \pi - \tfrac\pi2 = \tfrac\pi2
$$

Both converge: the answer is $\pi$.

</details>

## 9. Key Takeaways

- FTC needs $f$ **continuous on all of $[a,b]$**. An infinite bound or a vertical asymptote anywhere in $[a,b]$ breaks it.
- **Scan → Split → Limit → Judge.** Find every bad point first, including interior ones hidden in a denominator, a $\ln$, or a $\tan$/$\sec$.
- Each piece gets **one** bad point at **one** end, and its own limit.
- **Any** divergent piece makes the whole integral diverge. $\infty - \infty$ never cancels, even for odd functions.
- Asymptotes outside $[a,b]$ and holes don't matter.
- p-integrals: at $\infty$ converge iff $p > 1$; at an asymptote converge iff $p < 1$; $\tfrac1x$ always diverges.
- Always write $\lim$ on the AP exam; never write $F(\infty)$.
