# Integration by Parts Cheatsheet
*AP Calculus / Integral* (AP Calculus BC topic)

Integration by parts undoes the **product rule**. The whole skill is one decision: **which factor is $g'$**, the part you integrate, and which is $f$, the part you differentiate. This sheet is built around making that choice fast for the functions the AP exam tests most.

## 1. The formula

$$
\boxed{\;\int f\,g'\,dx = f\,g - \int f'\,g\,dx\;}
\qquad\qquad
\boxed{\;\int_a^b f\,g'\,dx = \Big[f\,g\Big]_a^b - \int_a^b f'\,g\,dx\;}
$$

| Symbol | Role | What you do to it |
|---|---|---|
| $f$ | the factor you **differentiate** | $f \to f'$ (should get **simpler**) |
| $g'$ | the factor you **integrate** | $g' \to g$ (must be **easy** and **not get worse**) |

**Same thing in other notations:**

- Textbook / AP: $\displaystyle\int u\,dv = uv - \int v\,du$, with $u = f$ and $dv = g'\,dx$.
- D-part notation (from [Lesson 1](./01-u-substitution.md)): $\displaystyle\int f\,d(g) = fg - \int g\,d(f)$. **Choosing $g'$ means choosing what to absorb into the $d$.** For example, $x\,e^x\,dx = x\,d(e^x)$.

Where it comes from: $(fg)' = f'g + fg'$, so $fg' = (fg)' - f'g$. Integrate both sides.

## 2. The core strategy: how to pick $g'$

Two tests, in order:

1. **$g'$ must be something you can integrate right away.** If you can't find $g$, the choice is wrong.
2. **The new integral $\int f'\,g\,dx$ must be easier than the original.** Usually this means $f$ gets simpler when differentiated (a polynomial drops a degree, $\ln x$ turns into $\tfrac1x$, $\arctan x$ turns into a fraction).

### The priority list: LIATE

Pick $f$ (the part to differentiate) as whichever type comes **first** in this list. The **other** factor is $g'$.

| Priority | Type | Examples | Why it makes a good $f$ |
|---|---|---|---|
| 1 | **L**ogarithmic | $\ln x$, $\ln(x+1)$ | derivative is algebraic ($\tfrac1x$); hard to integrate on its own |
| 2 | **I**nverse trig | $\arctan x$, $\arcsin x$ | derivative is algebraic ($\tfrac{1}{1+x^2}$); hard to integrate on its own |
| 3 | **A**lgebraic | $x$, $x^2$, $3x+1$ | polynomial drops a degree each time, eventually to a constant |
| 4 | **T**rig | $\sin x$, $\cos x$ | cycles forever; never gets simpler, never gets harder |
| 5 | **E**xponential | $e^x$, $e^{2x}$ | its integral is itself: the **ideal $g'$** |

Read it the other way for $g'$: **the later in LIATE, the better it is as $g'$.** So $g'$ priority is **E > T > A > I > L**.

> **One-line rule:** $f$ = the one that is **L**, **I**, or a **polynomial**; $g'$ = the $e$, the trig, or whatever is left that you can integrate.

### Quick decision flow

1. **Check u-substitution first.** If one factor is (a constant times) the derivative of the inside of the other, use u-sub, not parts. Example: $\int x\,e^{x^2}\,dx$ is u-sub.
2. **Is there a $\ln$ or inverse trig?** It is $f$. Everything else (even just $1$) is $g'$.
3. **Polynomial times $e^{ax}$, $\sin(ax)$, or $\cos(ax)$?** Polynomial is $f$; $e$ / trig is $g'$. Repeat once per power of $x$ (use the tabular method, Section 4).
4. **$e^{ax}$ times $\sin(bx)$ or $\cos(bx)$?** Either choice works, but **keep the same type as $g'$ both times**. Integrate twice and solve for the integral (Section 5).
5. **Only one function, like $\int \ln x\,dx$ or $\int \arctan x\,dx$?** Use $g' = 1$.

## 3. The master table: frequently tested forms

| Integral form | $f$ (differentiate) | $g'$ (integrate) | Result / note |
|---|---|---|---|
| $\int x\,e^{ax}\,dx$ | $x$ | $e^{ax}$ | $\dfrac{x\,e^{ax}}{a} - \dfrac{e^{ax}}{a^2} + C$ |
| $\int x^n e^{ax}\,dx$ | $x^n$ | $e^{ax}$ | repeat $n$ times, tabular method |
| $\int x\sin(ax)\,dx$ | $x$ | $\sin(ax)$ | $-\dfrac{x\cos(ax)}{a} + \dfrac{\sin(ax)}{a^2} + C$ |
| $\int x\cos(ax)\,dx$ | $x$ | $\cos(ax)$ | $\dfrac{x\sin(ax)}{a} + \dfrac{\cos(ax)}{a^2} + C$ |
| $\int x^n \ln x\,dx$ $(n\ne -1)$ | $\ln x$ | $x^n$ | $\dfrac{x^{n+1}\ln x}{n+1} - \dfrac{x^{n+1}}{(n+1)^2} + C$ |
| $\int \ln x\,dx$ | $\ln x$ | $1$ | $x\ln x - x + C$ |
| $\int (\ln x)^2\,dx$ | $(\ln x)^2$ | $1$ | $x(\ln x)^2 - 2x\ln x + 2x + C$ |
| $\int \dfrac{\ln x}{x^2}\,dx$ | $\ln x$ | $x^{-2}$ | $-\dfrac{\ln x}{x} - \dfrac1x + C$ |
| $\int \arctan x\,dx$ | $\arctan x$ | $1$ | $x\arctan x - \tfrac12\ln(1+x^2) + C$ |
| $\int \arcsin x\,dx$ | $\arcsin x$ | $1$ | $x\arcsin x + \sqrt{1-x^2} + C$ |
| $\int x\arctan x\,dx$ | $\arctan x$ | $x$ | $\dfrac{x^2+1}{2}\arctan x - \dfrac{x}{2} + C$ |
| $\int x\sec^2 x\,dx$ | $x$ | $\sec^2 x$ | $x\tan x + \ln\lvert\cos x\rvert + C$ |
| $\int e^{x}\sin x\,dx$ | either | either (stay consistent) | $\tfrac12 e^{x}(\sin x - \cos x) + C$ |
| $\int e^{x}\cos x\,dx$ | either | either (stay consistent) | $\tfrac12 e^{x}(\sin x + \cos x) + C$ |
| $\int x^3 e^{x^2}\,dx$ | $x^2$ | $x\,e^{x^2}$ | $\tfrac12 x^2 e^{x^2} - \tfrac12 e^{x^2} + C$ (split so $g'$ is u-sub-able) |
| $\int x\,f'(x)\,dx$ (here $f$ is a given function) | $x$ | $f'(x)$ | $x\,f(x) - \int f(x)\,dx$ |
| $\int x\,f''(x)\,dx$ | $x$ | $f''(x)$ | $x\,f'(x) - f(x) + C$ |

### Notes on the trickier rows

- **$g' = 1$ trick.** When $\ln x$ or an inverse trig function stands alone, write it as $\ln x \cdot 1$. Then $f = \ln x$, $g' = 1$, $g = x$.
- **$\int x^3 e^{x^2}\,dx$.** $e^{x^2}$ alone has no elementary antiderivative, so $g' = e^{x^2}$ fails test 1. Instead borrow one $x$: $g' = x\,e^{x^2}$ (integrates by u-sub to $\tfrac12 e^{x^2}$), and $f = x^2$.
- **Unknown $f$ with a table of values (very common on AP BC FRQ / MC).** The polynomial is always $f$, and the "mystery" derivative is $g'$, because integrating $f''$ just gives $f'$. Then plug values from the table.

## 4. Tabular method: polynomial × ($e$ or $\sin$ or $\cos$)

Use when $f$ is a polynomial that reaches $0$ after a few derivatives.

1. **D column:** differentiate $f$ until you hit $0$.
2. **I column:** integrate $g'$ the same number of times.
3. Multiply **diagonally** (D in row $k$ with I in row $k+1$), with signs $+,-,+,-,\dots$
4. Add the products.

**Example:** $\displaystyle\int x^2 e^{x}\,dx$

| Sign | D ($f$) | I ($g'$) |
|---|---|---|
| $+$ | $x^2$ | $e^x$ |
| $-$ | $2x$ | $e^x$ |
| $+$ | $2$ | $e^x$ |
|  | $0$ | $e^x$ |

$$
\int x^2 e^{x}\,dx = x^2 e^x - 2x\,e^x + 2e^x + C = e^x\left(x^2 - 2x + 2\right) + C
$$

**Example:** $\displaystyle\int x^2 \sin x\,dx$

| Sign | D | I |
|---|---|---|
| $+$ | $x^2$ | $\sin x$ |
| $-$ | $2x$ | $-\cos x$ |
| $+$ | $2$ | $-\sin x$ |
|  | $0$ | $\cos x$ |

$$
\int x^2\sin x\,dx = -x^2\cos x + 2x\sin x + 2\cos x + C
$$

## 5. The cyclic case: $e^{ax}$ times $\sin$ / $\cos$

Neither factor ever gets simpler, so integrate by parts **twice** until the original integral shows up again, then solve for it like an algebra unknown.

**Example:** Let $I = \displaystyle\int e^{x}\sin x\,dx$. Choose $g' = e^x$ **both times**.

1. $f = \sin x,\ g = e^x$: $\quad I = e^x\sin x - \displaystyle\int e^x\cos x\,dx$
2. $f = \cos x,\ g = e^x$: $\quad \displaystyle\int e^x\cos x\,dx = e^x\cos x + \int e^x\sin x\,dx = e^x\cos x + I$
3. Substitute: $I = e^x\sin x - e^x\cos x - I$
4. Solve: $2I = e^x(\sin x - \cos x)$, so $I = \tfrac12 e^x(\sin x - \cos x) + C$.

**Trap:** if you switch the choice in step 2 (making $g' = \cos x$), you just undo step 1 and get $I = I$.

## 6. Definite integrals and AP table problems

Evaluate the boundary term $\big[fg\big]_a^b$ right away, then keep going with the remaining integral.

**Example:** $\displaystyle\int_0^1 x\,e^{x}\,dx$, with $f = x,\ g' = e^x$:

$$
\Big[x\,e^x\Big]_0^1 - \int_0^1 e^x\,dx = e - (e - 1) = 1
$$

**AP-style table example.** $f$ is twice differentiable with

| $x$ | $f(x)$ | $f'(x)$ |
|---|---|---|
| $1$ | $4$ | $2$ |
| $3$ | $7$ | $5$ |

Find $\displaystyle\int_1^3 x\,f''(x)\,dx$.

Here the letter $f$ is already taken by the given function, so think in roles: the part to **differentiate** is $x$ (becomes $1$), and $g' = f''(x)$ (integrates to $f'(x)$):

$$
\int_1^3 x\,f''(x)\,dx = \Big[x\,f'(x)\Big]_1^3 - \int_1^3 f'(x)\,dx = \big(3\cdot5 - 1\cdot2\big) - \big(f(3) - f(1)\big) = 13 - 3 = 10
$$

## 7. Common mistakes

| Mistake | Why it fails | Fix |
|---|---|---|
| $g' = \ln x$ in $\int x\ln x\,dx$ | you don't know $\int \ln x\,dx$ offhand; the new integral is worse | $\ln x$ is always $f$ |
| $g' = x$ in $\int x\,e^x\,dx$ | new integral $\int \tfrac{x^2}{2}e^x\,dx$ is harder | polynomial is $f$, $e^x$ is $g'$ |
| using parts on $\int x\,e^{x^2}\,dx$ | it is a u-sub ($x\,dx = \tfrac12\,d(x^2)$) | check u-sub first |
| switching choices in the cyclic case | gives $I = I$ | keep the same type as $g'$ both times |
| sign error in the tabular method | signs alternate $+,-,+,\dots$ starting with $+$ | write the sign column first |
| dropping the boundary term in a definite integral | $\big[fg\big]_a^b$ is part of the answer | evaluate $\big[fg\big]_a^b$ immediately |
| forgetting the chain-rule factor in $g$ | $\int e^{2x}\,dx = \tfrac12 e^{2x}$, not $e^{2x}$ | divide by the inside coefficient |

## 8. Class Practice

### Class Practice 1

Evaluate $\displaystyle\int x\cos(3x)\,dx$.

<details>
<summary>Solution</summary>

Polynomial × trig, so $f = x$, $g' = \cos(3x)$, $g = \tfrac13\sin(3x)$.

$$
\int x\cos(3x)\,dx = \frac{x\sin(3x)}{3} - \int \frac{\sin(3x)}{3}\,dx = \frac{x\sin(3x)}{3} + \frac{\cos(3x)}{9} + C
$$

</details>

### Class Practice 2

Evaluate $\displaystyle\int x^4\ln x\,dx$.

<details>
<summary>Solution</summary>

$\ln$ is always $f$. So $f = \ln x$, $g' = x^4$, $g = \tfrac{x^5}{5}$.

$$
\int x^4\ln x\,dx = \frac{x^5\ln x}{5} - \int \frac{x^5}{5}\cdot\frac1x\,dx = \frac{x^5\ln x}{5} - \frac{x^5}{25} + C
$$

</details>

### Class Practice 3

Evaluate $\displaystyle\int_1^e \ln x\,dx$.

<details>
<summary>Solution</summary>

$g' = 1$ trick: $f = \ln x$, $g = x$.

$$
\Big[x\ln x\Big]_1^e - \int_1^e 1\,dx = (e - 0) - (e - 1) = 1
$$

</details>

### Class Practice 4

Evaluate $\displaystyle\int x\,e^{-x}\,dx$.

<details>
<summary>Solution</summary>

$f = x$, $g' = e^{-x}$, $g = -e^{-x}$.

$$
\int x\,e^{-x}\,dx = -x\,e^{-x} + \int e^{-x}\,dx = -x\,e^{-x} - e^{-x} + C = -e^{-x}(x+1) + C
$$

</details>

### Class Practice 5

Which choice is correct for $\displaystyle\int x\,e^{x^2}\,dx$?

(A) $f = x,\ g' = e^{x^2}$ $\qquad$ (B) $f = e^{x^2},\ g' = x$ $\qquad$ (C) Not parts: use u-substitution $\qquad$ (D) Tabular method

<details>
<summary>Solution</summary>

**(C).** $x\,dx = \tfrac12\,d(x^2)$, so $\int x\,e^{x^2}\,dx = \tfrac12 e^{x^2} + C$. Choice (A) fails because $e^{x^2}$ cannot be integrated; (B) makes the new integral harder.

</details>

### Class Practice 6

Evaluate $\displaystyle\int x^3 e^{x^2}\,dx$.

<details>
<summary>Solution</summary>

Split so $g'$ is integrable by u-sub: $f = x^2$, $g' = x\,e^{x^2}$, $g = \tfrac12 e^{x^2}$, $f' = 2x$.

$$
\int x^3 e^{x^2}\,dx = \tfrac12 x^2 e^{x^2} - \int x\,e^{x^2}\,dx = \tfrac12 x^2 e^{x^2} - \tfrac12 e^{x^2} + C
$$

</details>

### Class Practice 7 (AP-style)

$f$ is twice differentiable with $f(0) = 1$, $f(2) = 5$, $f'(0) = 3$, $f'(2) = 4$. Find $\displaystyle\int_0^2 x\,f''(x)\,dx$.

<details>
<summary>Solution</summary>

$x$ is the part to differentiate; $f''(x)$ is $g'$, so $g = f'(x)$.

$$
\Big[x\,f'(x)\Big]_0^2 - \int_0^2 f'(x)\,dx = (2\cdot4 - 0) - \big(f(2) - f(0)\big) = 8 - 4 = 4
$$

</details>

## 9. Key Takeaways

- $\displaystyle\int f\,g'\,dx = fg - \int f'g\,dx$. The only real decision is which factor is $g'$.
- $g'$ must be **integrable now**, and the new integral must be **simpler**.
- **LIATE** picks $f$ (the part to differentiate); $g'$ priority is the reverse: **$e$ > trig > algebraic**.
- $\ln$ and inverse trig are **always $f$**. Alone, pair them with $g' = 1$.
- Polynomial × $e$/trig: polynomial is $f$, and the tabular method handles high powers.
- $e$ × trig: parts twice with the same choice, then solve for $I$.
- Unknown-function problems ($\int x\,f''(x)\,dx$): $x$ is $f$, the mystery derivative is $g'$.
- Always check u-substitution first.
