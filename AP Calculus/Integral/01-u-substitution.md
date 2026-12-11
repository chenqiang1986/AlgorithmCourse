# Lesson 1: U-Substitution
*AP Calculus / Integral*

U-substitution undoes the chain rule. This lesson teaches it two ways: the **standard method** (rename the inside function as $u$), and the **insert-into-the-d-part method** (move part of the integrand into the $d$ and keep working in $x$). Every example is worked both ways, side by side.

## 1. The idea: the chain rule backwards

The chain rule says

$$
\frac{d}{dx}\Big[F\big(g(x)\big)\Big] = F'\big(g(x)\big)\cdot g'(x) = f\big(g(x)\big)\cdot g'(x), \qquad \text{where } F' = f.
$$

Read it backwards and you get an antiderivative:

$$
\int f\big(g(x)\big)\, g'(x)\, dx = F\big(g(x)\big) + C.
$$

So the pattern to look for is:

- an **inside function** $g(x)$, sitting inside some outer function $f$, and
- its **derivative** $g'(x)$ multiplied next to it, possibly off by a constant factor.

| Integral | Inside $g(x)$ | Derivative $g'(x)$ is there? |
|---|---|---|
| $\int 2x\cos(x^2)\,dx$ | $x^2$ | $2x$ ✓ |
| $\int x\,e^{x^2}\,dx$ | $x^2$ | $x$, off by a factor of $2$ ✓ |
| $\int \dfrac{(\ln x)^3}{x}\,dx$ | $\ln x$ | $\dfrac{1}{x}$ ✓ |
| $\int \cos(x^2)\,dx$ | $x^2$ | no $x$ factor, so u-sub does not apply ✗ |

## 2. The key fact behind both methods: the differential

For any differentiable function $g$, its **differential** is

$$
d\big(g(x)\big) = g'(x)\,dx.
$$

Examples: $d(x^2) = 2x\,dx$, $\;d(\sin x) = \cos x\,dx$, $\;d(\ln x) = \dfrac{1}{x}\,dx$.

Both methods use this one equation, just in opposite directions:

- **Standard method:** name the inside $u = g(x)$, then *compute* $du = g'(x)\,dx$ and swap it in.
- **D-part method:** *spot* $g'(x)\,dx$ in the integrand and fold it into $d\big(g(x)\big)$. The inside function $g(x)$ stays and simply plays the role of the variable.

![Two side-by-side flowcharts that start from the same integral, the integral of f of g of x times g prime of x dx. The left panel, in blue, is the standard u-substitution: let u equal g of x so du equals g prime of x dx, rewrite as the integral of f of u du, integrate to F of u plus C, then back-substitute to get F of g of x plus C, which takes five steps. The right panel, in orange, is the insert-into-the-d-part method: absorb g prime of x dx into d of g of x, giving the integral of f of g of x d of g of x, then integrate directly to F of g of x plus C, which takes four steps. A dashed note says g of x plays the role of the variable, so there is nothing to rename back.](images/u-sub-vs-d-part.svg)

## 3. The two templates

### 3.1 Standard u-substitution

1. Choose $u = g(x)$, the inside function.
2. Differentiate: $du = g'(x)\,dx$. Solve for whatever piece you need (for example $x\,dx = \tfrac12\,du$).
3. Rewrite the **entire** integral in $u$. No $x$ may remain.
4. Integrate in $u$.
5. Substitute $u = g(x)$ back.

### 3.2 Inserting into the d-part

1. Spot a factor that is the derivative of the inside function, possibly off by a constant.
2. Move it into the $d$: $\;g'(x)\,dx \to d\big(g(x)\big)$. Then use the two rules in 3.3 to pull constant factors out and add constants in, until the $d$ holds exactly the inside function.
3. Read the integral as $\int f(\square)\,d\square$ with $\square = g(x)$, and integrate directly with the basic rules.
4. Done. The answer is already written in $x$.

### 3.3 Toolkit: two rules for adjusting the d-part

Moving a factor into the $d$ is just an antiderivative: $g'(x)\,dx = d\big(g(x)\big)$, using the derivative formulas you already know. What makes the method work in practice are two rules for **reshaping what is inside the $d$** so it matches the inside function. For constants $A$ and $c$:

$$
\boxed{\;d\big(A\,g(x)\big) = A\,d\big(g(x)\big)\;}
\qquad\qquad
\boxed{\;d\big(g(x)\big) = d\big(g(x) + c\big)\;}
$$

- **Rule 1: a constant factor can move in or out of the $d$.** Both sides equal $A\,g'(x)\,dx$.
- **Rule 2: a constant can be added inside the $d$ for free.** Both sides equal $g'(x)\,dx$, because the derivative of $c$ is $0$.

The usual sequence is: **absorb → pull the constant out → add the constant in.**

$$
x\,dx \;=\; d\!\left(\tfrac12 x^2\right) \;\overset{\text{Rule 1}}{=}\; \tfrac12\,d(x^2) \;\overset{\text{Rule 2}}{=}\; \tfrac12\,d(x^2+1)
$$

$$
dx \;=\; d(x) \;\overset{\text{Rule 1}}{=}\; \tfrac{1}{2}\,d(2x) \;\overset{\text{Rule 2}}{=}\; \tfrac12\,d(2x+1)
$$

Rule 1 fixes the **constant factor**. Rule 2 makes the $d$ match the **exact inside function**.

## 4. Reading Example 1: $\int 2x\cos(x^2)\,dx$

| Step | Standard u-substitution | Insert into the d-part |
|---|---|---|
| Spot | inside $x^2$, derivative $2x$ is present | inside $x^2$, derivative $2x$ is present |
| Set up | $u = x^2,\ du = 2x\,dx$ | $2x\,dx = d(x^2)$ |
| Rewrite | $\int \cos u\,du$ | $\int \cos(x^2)\,d(x^2)$ |
| Integrate | $\sin u + C$ | $\sin(x^2) + C$ |
| Back-sub | $\sin(x^2) + C$ | not needed |

**What to notice:** the middle lines are the same integral. $\int \cos(x^2)\,d(x^2)$ is $\int \cos u\,du$ with $u$ written out in full. The d-part method just never gives $x^2$ a new name.

## 5. Reading Example 2: fixing a constant, $\int x\,e^{x^2}\,dx$

The derivative of $x^2$ is $2x$, but the integrand only has $x$. Both methods fix this with a factor of $\tfrac12$.

| Step | Standard u-substitution | Insert into the d-part |
|---|---|---|
| Set up | $u = x^2,\ du = 2x\,dx \Rightarrow x\,dx = \tfrac12\,du$ | $x\,dx = d\!\left(\tfrac12 x^2\right) = \tfrac12\,d(x^2)$ |
| Rewrite | $\tfrac12\int e^u\,du$ | $\tfrac12\int e^{x^2}\,d(x^2)$ |
| Integrate | $\tfrac12 e^u + C$ | $\tfrac12 e^{x^2} + C$ |
| Back-sub | $\tfrac12 e^{x^2} + C$ | not needed |

**Gotcha:** only a **constant** can be fixed this way. If the integrand were $e^{x^2}\,dx$ with no $x$, you cannot write $dx = \tfrac{1}{2x}\,d(x^2)$ and pull the $\tfrac{1}{2x}$ outside, because it is not a constant.

## 6. Reading Example 3: a hidden derivative, $\int \tan x\,dx$

Nothing looks like a composite at first. Rewrite $\tan x = \dfrac{\sin x}{\cos x}$ and notice $\sin x$ is, up to sign, the derivative of $\cos x$.

| Step | Standard u-substitution | Insert into the d-part |
|---|---|---|
| Rewrite | $\int \dfrac{\sin x}{\cos x}\,dx$ | $\int \dfrac{\sin x}{\cos x}\,dx$ |
| Set up | $u = \cos x,\ du = -\sin x\,dx$ | $\sin x\,dx = d(-\cos x) = -\,d(\cos x)$ |
| Rewrite | $-\int \dfrac{1}{u}\,du$ | $-\int \dfrac{1}{\cos x}\,d(\cos x)$ |
| Integrate | $-\ln\lvert u\rvert + C$ | $-\ln\lvert\cos x\rvert + C$ |
| Back-sub | $-\ln\lvert\cos x\rvert + C$ | not needed |

## 7. Reading Example 4: definite integral, $\int_0^1 x\,(x^2+1)^3\,dx$

This is where the two methods differ most in bookkeeping.

| Step | Standard u-substitution | Insert into the d-part |
|---|---|---|
| Set up | $u = x^2+1,\ x\,dx = \tfrac12\,du$ | $x\,dx = d\!\left(\tfrac12 x^2\right) = \tfrac12\,d(x^2) = \tfrac12\,d(x^2+1)$ |
| Bounds | **must change:** $x=0 \Rightarrow u=1$, $x=1 \Rightarrow u=2$ | **stay the same:** still $x$ from $0$ to $1$ |
| Rewrite | $\tfrac12\int_1^2 u^3\,du$ | $\tfrac12\int_0^1 (x^2+1)^3\,d(x^2+1)$ |
| Antiderivative | $\tfrac12\cdot\dfrac{u^4}{4}\Big\vert_1^2$ | $\tfrac12\cdot\dfrac{(x^2+1)^4}{4}\Big\vert_0^1$ |
| Evaluate | $\tfrac18(16 - 1) = \tfrac{15}{8}$ | $\tfrac18(16 - 1) = \tfrac{15}{8}$ |

**Why the bounds behave differently:**

- In the standard method, the variable *changed* from $x$ to $u$, so the limits must be $u$-values. A very common error is keeping $0$ and $1$ on a $u$-integral.
- In the d-part method, the variable is still $x$; $(x^2+1)$ is only a grouping. The original $x$-limits remain correct, and you plug $x$-values into the antiderivative.

## 8. Reading Example 5: when the standard method is clearer, $\int x\sqrt{x+1}\,dx$

Here the inside is $x+1$ with derivative $1$, but an **extra $x$** is left over. It has to be written in terms of the inside function: $x = (x+1) - 1$.

| Step | Standard u-substitution | Insert into the d-part |
|---|---|---|
| Set up | $u = x+1,\ du = dx,\ x = u - 1$ | $dx = d(x) = d(x+1),\ x = (x+1) - 1$ |
| Rewrite | $\int (u-1)\,u^{1/2}\,du$ | $\int \big[(x+1)-1\big](x+1)^{1/2}\,d(x+1)$ |
| Expand | $\int \big(u^{3/2} - u^{1/2}\big)\,du$ | $\int \big[(x+1)^{3/2} - (x+1)^{1/2}\big]\,d(x+1)$ |
| Integrate | $\tfrac25 u^{5/2} - \tfrac23 u^{3/2} + C$ | $\tfrac25 (x+1)^{5/2} - \tfrac23 (x+1)^{3/2} + C$ |
| Back-sub | $\tfrac25 (x+1)^{5/2} - \tfrac23 (x+1)^{3/2} + C$ | not needed |

Both work, but carrying $(x+1)$ through every line is clumsy. A short name like $u$ makes the algebra easier to read.

## 9. Which method should I use?

| | Standard u-substitution | Insert into the d-part |
|---|---|---|
| Best for | messy integrands, leftover $x$ terms, long algebra | quick one-step patterns like $\int f(g(x))\,g'(x)\,dx$ |
| Writing | more lines (set $u$, find $du$, rewrite, back-sub) | fewer lines, often done mentally |
| Definite integrals | change the bounds to $u$-values | keep the original $x$-bounds |
| Back-substitution | required for indefinite integrals | never needed |
| Main risk | leaving an $x$ in a $u$-integral; forgetting to change bounds | missing a constant factor when absorbing into $d$ |
| On the AP exam | always clear to a grader; recommended in free response | great for multiple choice and for checking work |

Rule of thumb: **if you can see the answer after one "insert into d" move, use the d-part method. If you need to solve for $x$ or expand, name it $u$.**

## 10. Class Practice

Try each problem both ways.

### Class Practice 1: Powers of sine

#### Problem

Evaluate $\displaystyle\int \sin^3 x\cos x\,dx$.

<details>
<summary>Solution</summary>

| Standard | D-part |
|---|---|
| $u = \sin x,\ du = \cos x\,dx$ | $\cos x\,dx = d(\sin x)$ |
| $\int u^3\,du = \dfrac{u^4}{4} + C$ | $\int \sin^3 x\,d(\sin x) = \dfrac{\sin^4 x}{4} + C$ |

The answer is $\dfrac{\sin^4 x}{4} + C$.

</details>

### Class Practice 2: A root in the exponent

#### Problem

Evaluate $\displaystyle\int \frac{e^{\sqrt{x}}}{\sqrt{x}}\,dx$.

<details>
<summary>Solution</summary>

| Standard | D-part |
|---|---|
| $u = \sqrt x,\ du = \dfrac{1}{2\sqrt x}\,dx \Rightarrow \dfrac{dx}{\sqrt x} = 2\,du$ | $\dfrac{dx}{\sqrt x} = d(2\sqrt x) = 2\,d(\sqrt x)$ |
| $2\int e^u\,du = 2e^u + C$ | $2\int e^{\sqrt x}\,d(\sqrt x) = 2e^{\sqrt x} + C$ |

The answer is $2e^{\sqrt{x}} + C$.

</details>

### Class Practice 3: A log inside a log

#### Problem

Evaluate $\displaystyle\int \frac{1}{x\ln x}\,dx$ for $x > 1$.

<details>
<summary>Solution</summary>

| Standard | D-part |
|---|---|
| $u = \ln x,\ du = \dfrac1x\,dx$ | $\dfrac1x\,dx = d(\ln x)$ |
| $\int \dfrac1u\,du = \ln\lvert u\rvert + C$ | $\int \dfrac{1}{\ln x}\,d(\ln x) = \ln\lvert\ln x\rvert + C$ |

The answer is $\ln\lvert\ln x\rvert + C$, which is $\ln(\ln x) + C$ for $x > 1$.

</details>

### Class Practice 4: Spot the arctangent

#### Problem

Evaluate $\displaystyle\int \frac{x}{1+x^4}\,dx$.

<details>
<summary>Solution</summary>

Notice $x^4 = (x^2)^2$, and $x\,dx$ is half of $d(x^2)$.

| Standard | D-part |
|---|---|
| $u = x^2,\ x\,dx = \tfrac12\,du$ | $x\,dx = d\!\left(\tfrac12 x^2\right) = \tfrac12\,d(x^2)$ |
| $\tfrac12\int \dfrac{1}{1+u^2}\,du = \tfrac12\arctan u + C$ | $\tfrac12\int \dfrac{1}{1+(x^2)^2}\,d(x^2) = \tfrac12\arctan(x^2) + C$ |

The answer is $\tfrac12\arctan(x^2) + C$.

</details>

### Class Practice 5: Definite integral with tangent

#### Problem

Evaluate $\displaystyle\int_0^{\pi/4} \tan x\,\sec^2 x\,dx$.

<details>
<summary>Solution</summary>

| Standard | D-part |
|---|---|
| $u = \tan x,\ du = \sec^2 x\,dx$ | $\sec^2 x\,dx = d(\tan x)$ |
| Bounds: $x=0 \Rightarrow u=0$; $x=\tfrac{\pi}{4} \Rightarrow u=1$ | Bounds stay $0$ to $\tfrac{\pi}{4}$ |
| $\int_0^1 u\,du = \dfrac{u^2}{2}\Big\vert_0^1 = \tfrac12$ | $\int_0^{\pi/4} \tan x\,d(\tan x) = \dfrac{\tan^2 x}{2}\Big\vert_0^{\pi/4} = \tfrac12$ |

The answer is $\tfrac12$.

</details>

### Class Practice 6: AP-style, no formula given

#### Problem

If $\displaystyle\int_1^3 f(x)\,dx = 6$, what is $\displaystyle\int_0^1 f(2x+1)\,dx$?

#### Answer Choices

(A) $2$ $\qquad$ (B) $3$ $\qquad$ (C) $6$ $\qquad$ (D) $12$

<details>
<summary>Solution</summary>

| Standard | D-part |
|---|---|
| $u = 2x+1,\ dx = \tfrac12\,du$ | $dx = \tfrac12\,d(2x) = \tfrac12\,d(2x+1)$ |
| Bounds: $x=0 \Rightarrow u=1$; $x=1 \Rightarrow u=3$ | As $x$ goes $0 \to 1$, the grouped variable $2x+1$ goes $1 \to 3$ |
| $\tfrac12\int_1^3 f(u)\,du = \tfrac12\cdot 6 = 3$ | $\tfrac12\int f(2x+1)\,d(2x+1) = \tfrac12\cdot 6 = 3$ |

Since $f$ has no formula, we can't find an antiderivative in $x$. To use the given value, the d-part method still has to read off where the grouped variable runs. When the only information is a number like $\int_1^3 f$, the standard method is more direct.

The answer is **(B) $3$**.

</details>

### Class Practice 7: Constant factor with a higher power

#### Problem

Evaluate $\displaystyle\int x^2\,(x^3+1)^5\,dx$.

<details>
<summary>Solution</summary>

| Standard | D-part |
|---|---|
| $u = x^3+1,\ x^2\,dx = \tfrac13\,du$ | $x^2\,dx = d\!\left(\tfrac13 x^3\right) = \tfrac13\,d(x^3) = \tfrac13\,d(x^3+1)$ |
| $\tfrac13\int u^5\,du = \dfrac{u^6}{18} + C$ | $\tfrac13\int (x^3+1)^5\,d(x^3+1) = \dfrac{(x^3+1)^6}{18} + C$ |

The answer is $\dfrac{(x^3+1)^6}{18} + C$.

</details>

## 11. Common Mistakes

### 11.1 Dropping the constant factor

$x\,dx \ne d(x^2)$. Correct: $x\,dx = d\!\left(\tfrac12 x^2\right) = \tfrac12\,d(x^2)$. Write the absorb step with its constant first, then use Rule 1 to pull the constant out.

### 11.2 Pulling a non-constant out of the integral

From $\int e^{x^2}\,dx$ you **cannot** write $\tfrac{1}{2x}\int e^{x^2}\,d(x^2)$. Only constants may move outside the integral sign.

### 11.3 Mixing variables (standard method)

$\int x\,u^{1/2}\,du$ is not finished. Every $x$ must be rewritten in terms of $u$ before you integrate.

### 11.4 Mismatched bounds

- Standard method: $u$-integral with the old $x$-bounds. ✗
- D-part method: changing the bounds **and** plugging $x$-values into the antiderivative. ✗

Pick one consistent bookkeeping system per problem.

### 11.5 Forgetting $+C$ or absolute value

$\int \dfrac{1}{u}\,du = \ln\lvert u\rvert + C$, not $\ln u$.

## 12. Key Takeaways

- U-substitution is the chain rule run backwards: look for an inside function and its derivative.
- The single fact behind it: $d\big(g(x)\big) = g'(x)\,dx$.
- **Standard method:** rename $u = g(x)$, convert everything to $u$, integrate, substitute back.
- **D-part method:** fold $g'(x)\,dx$ into $d\big(g(x)\big)$ and integrate with $g(x)$ as the variable. No renaming, no back-substitution, and $x$-bounds stay.
- Two rules reshape the d-part: $d\big(A\,g(x)\big) = A\,d\big(g(x)\big)$ and $d\big(g(x)\big) = d\big(g(x)+c\big)$, for constants $A$ and $c$. Non-constants can never be pulled out.
- Use the d-part method for quick patterns; switch to $u$ when the algebra gets messy or when the integral is given only as a number.
