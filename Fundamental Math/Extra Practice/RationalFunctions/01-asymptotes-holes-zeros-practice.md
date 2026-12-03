# Practice: Rational Functions (Asymptotes, Holes, and Zeros)
*Fundamental Math / Extra Practice / RationalFunctions*

Find the key features of a rational function $f(x)=\dfrac{P(x)}{Q(x)}$: holes, vertical asymptotes, horizontal or slant asymptotes, zeros, intercepts, and domain.

## Strategies

**Step 1: Factor first.** Factor the numerator and the denominator completely. Write down the domain now: every $x$ that makes the **original** denominator $0$ is excluded.

**Step 2: Cancel common factors.**

| What you see | Feature |
|---|---|
| A factor $(x-a)$ cancels completely | **Hole** at $x=a$. Plug $a$ into the **simplified** function to get the $y$-value. |
| A factor $(x-a)$ is left in the denominator | **Vertical asymptote** $x=a$ |
| A factor $(x-a)$ is left in the numerator | **Zero** ($x$-intercept) at $x=a$ |

If a factor appears more times on the bottom than on the top, it is **not** fully cancelled. Example: $\dfrac{(x+1)}{(x+1)^2}=\dfrac{1}{x+1}$ still has a vertical asymptote at $x=-1$.

**Step 3: End behavior.** Let $n=\deg P$ (top) and $m=\deg Q$ (bottom).

| Degrees | Asymptote |
|---|---|
| $n<m$ | Horizontal asymptote $y=0$ |
| $n=m$ | Horizontal asymptote $y=\dfrac{\text{leading coefficient of top}}{\text{leading coefficient of bottom}}$ |
| $n=m+1$ | **Slant** asymptote $y=$ quotient from long division (ignore the remainder) |
| $n\ge m+2$ | No horizontal or slant asymptote |

**Step 4: $y$-intercept.** Compute $f(0)$. If $x=0$ is not in the domain, there is no $y$-intercept.

## Part A: Vertical Asymptotes and Holes (Questions 1–7)

Find every vertical asymptote and every hole. Give each hole as a point $(x,y)$.

**1.** $f(x)=\dfrac{x+2}{x-5}$

<div style="height: 90px"></div>

**2.** $f(x)=\dfrac{x-3}{(x-3)(x+1)}$

<div style="height: 90px"></div>

**3.** $f(x)=\dfrac{x^2-4}{x^2-x-6}$

<div style="height: 110px"></div>

**4.** $f(x)=\dfrac{2x+1}{x^2-9}$

<div style="height: 90px"></div>

**5.** $f(x)=\dfrac{x^2+5x+6}{x^2+3x+2}$

<div style="height: 110px"></div>

**6.** $f(x)=\dfrac{x}{x^2+4}$

<div style="height: 90px"></div>

**7.** $f(x)=\dfrac{x^2-x}{x^3-x}$

<div style="height: 130px"></div>

## Part B: Horizontal Asymptotes (Questions 8–14)

Compare degrees. Give the horizontal asymptote, or write "none."

**8.** $f(x)=\dfrac{3x-1}{x+4}$

<div style="height: 70px"></div>

**9.** $f(x)=\dfrac{5x}{x^2+1}$

<div style="height: 70px"></div>

**10.** $f(x)=\dfrac{4x^2-1}{2x^2+x}$

<div style="height: 70px"></div>

**11.** $f(x)=\dfrac{x^3+1}{x^2-4}$

<div style="height: 70px"></div>

**12.** $f(x)=\dfrac{7-2x^2}{3x^2+5}$

<div style="height: 70px"></div>

**13.** $f(x)=\dfrac{6}{x-2}$

<div style="height: 70px"></div>

**14.** $f(x)=\dfrac{x^4}{x^2+1}$

<div style="height: 70px"></div>

## Part C: Slant Asymptotes (Questions 15–20)

The top is exactly one degree higher than the bottom. Use long division (or synthetic division) to find the slant asymptote.

**15.** $f(x)=\dfrac{x^2+3x+1}{x+1}$

<div style="height: 130px"></div>

**16.** $f(x)=\dfrac{2x^2-x-4}{x-2}$

<div style="height: 130px"></div>

**17.** $f(x)=\dfrac{x^2-5}{x}$

<div style="height: 110px"></div>

**18.** $f(x)=\dfrac{3x^3-2x+1}{x^2+1}$

<div style="height: 130px"></div>

**19.** $f(x)=\dfrac{x^3+2x^2-x+3}{x^2-1}$

<div style="height: 150px"></div>

**20.** $f(x)=\dfrac{-x^2+4x}{x+3}$

<div style="height: 130px"></div>

## Part D: Zeros and Intercepts (Questions 21–25)

Find all $x$-intercepts and the $y$-intercept. Careful: a cancelled factor gives a **hole**, not a zero.

**21.** $f(x)=\dfrac{x^2-9}{x+1}$

<div style="height: 100px"></div>

**22.** $f(x)=\dfrac{x^2-x-2}{x^2-4}$

<div style="height: 110px"></div>

**23.** $f(x)=\dfrac{x^2+1}{x-3}$

<div style="height: 100px"></div>

**24.** $f(x)=\dfrac{2x^2-x-3}{x^2+5x}$

<div style="height: 110px"></div>

**25.** $f(x)=\dfrac{x^3-4x}{x^2-1}$

<div style="height: 110px"></div>

## Part E: Full Analysis (Questions 26–30)

For each function, find: **(a)** domain, **(b)** holes, **(c)** vertical asymptotes, **(d)** horizontal or slant asymptote, **(e)** $x$-intercepts, **(f)** $y$-intercept.

**26.** $f(x)=\dfrac{2x^2-8}{x^2-x-6}$

<div style="height: 200px"></div>

**27.** $f(x)=\dfrac{x^2-2x-3}{x-1}$

<div style="height: 200px"></div>

**28.** $f(x)=\dfrac{x^2+x}{x^3-x^2-2x}$

<div style="height: 200px"></div>

**29.** $f(x)=\dfrac{x^3-8}{x^2-4}$

<div style="height: 200px"></div>

**30.** $f(x)=\dfrac{x^2-1}{x^2+2x+1}$

<div style="height: 200px"></div>

## Part F: Build the Function (Questions 31–32)

Write a rational function with all of the given features. (Many answers are possible.)

**31.** Vertical asymptotes $x=2$ and $x=-3$, horizontal asymptote $y=0$, and an $x$-intercept at $x=1$.

<div style="height: 110px"></div>

**32.** A hole at $x=4$, a vertical asymptote $x=-1$, and a horizontal asymptote $y=2$.

<div style="height: 110px"></div>

<div style="page-break-before: always"></div>

## Answers

<details>
<summary>Show answers</summary>

**Part A**

1. VA: $x=5$. No holes.
2. Simplifies to $\dfrac{1}{x+1}$. Hole: $\left(3,\tfrac{1}{4}\right)$. VA: $x=-1$.
3. $\dfrac{(x-2)(x+2)}{(x-3)(x+2)}=\dfrac{x-2}{x-3}$. Hole: $\left(-2,\tfrac{4}{5}\right)$. VA: $x=3$.
4. $\dfrac{2x+1}{(x-3)(x+3)}$. VA: $x=3$ and $x=-3$. No holes.
5. $\dfrac{(x+2)(x+3)}{(x+1)(x+2)}=\dfrac{x+3}{x+1}$. Hole: $(-2,-1)$. VA: $x=-1$.
6. $x^2+4$ is never $0$, so there are no vertical asymptotes and no holes.
7. $\dfrac{x(x-1)}{x(x-1)(x+1)}=\dfrac{1}{x+1}$. Holes: $(0,1)$ and $\left(1,\tfrac{1}{2}\right)$. VA: $x=-1$.

**Part B**

8. $y=3$ (equal degrees, $\tfrac{3}{1}$)
9. $y=0$ (top degree is lower)
10. $y=2$ (equal degrees, $\tfrac{4}{2}$)
11. None (top degree is one higher, so there is a slant asymptote instead: $y=x$)
12. $y=-\dfrac{2}{3}$ (equal degrees, $\tfrac{-2}{3}$)
13. $y=0$
14. None (top degree is two higher, so no horizontal or slant asymptote)

**Part C**

15. $x^2+3x+1=(x+1)(x+2)-1$, so $y=x+2$
16. $2x^2-x-4=(x-2)(2x+3)+2$, so $y=2x+3$
17. $\dfrac{x^2-5}{x}=x-\dfrac{5}{x}$, so $y=x$
18. $3x^3-2x+1=(x^2+1)(3x)+(-5x+1)$, so $y=3x$
19. $x^3+2x^2-x+3=(x^2-1)(x+2)+5$, so $y=x+2$
20. $-x^2+4x=(x+3)(-x+7)-21$, so $y=-x+7$

**Part D**

21. $x$-intercepts: $x=3,\ x=-3$. $y$-intercept: $(0,-9)$.
22. $\dfrac{(x-2)(x+1)}{(x-2)(x+2)}$. $x$-intercept: $x=-1$ only ($x=2$ is a hole). $y$-intercept: $\left(0,\tfrac{1}{2}\right)$.
23. $x^2+1$ is never $0$, so no $x$-intercepts. $y$-intercept: $\left(0,-\tfrac{1}{3}\right)$.
24. $\dfrac{(2x-3)(x+1)}{x(x+5)}$. $x$-intercepts: $x=\tfrac{3}{2},\ x=-1$. No $y$-intercept ($x=0$ is a vertical asymptote).
25. $\dfrac{x(x-2)(x+2)}{(x-1)(x+1)}$. $x$-intercepts: $x=0,\ 2,\ -2$. $y$-intercept: $(0,0)$.

**Part E**

26. $\dfrac{2(x-2)(x+2)}{(x-3)(x+2)}=\dfrac{2(x-2)}{x-3}$
    (a) $x\neq3,\ x\neq-2$ (b) $\left(-2,\tfrac{8}{5}\right)$ (c) $x=3$ (d) HA $y=2$ (e) $x=2$ (f) $\left(0,\tfrac{4}{3}\right)$

27. $\dfrac{(x-3)(x+1)}{x-1}$, and $x^2-2x-3=(x-1)(x-1)-4$
    (a) $x\neq1$ (b) none (c) $x=1$ (d) slant $y=x-1$ (e) $x=3,\ x=-1$ (f) $(0,3)$

28. $\dfrac{x(x+1)}{x(x-2)(x+1)}=\dfrac{1}{x-2}$
    (a) $x\neq0,\ -1,\ 2$ (b) $\left(0,-\tfrac{1}{2}\right)$ and $\left(-1,-\tfrac{1}{3}\right)$ (c) $x=2$ (d) HA $y=0$ (e) none (f) none ($x=0$ is a hole)

29. $\dfrac{(x-2)(x^2+2x+4)}{(x-2)(x+2)}=\dfrac{x^2+2x+4}{x+2}$, and $x^2+2x+4=(x+2)\cdot x+4$
    (a) $x\neq2,\ -2$ (b) $(2,3)$ (c) $x=-2$ (d) slant $y=x$ (e) none ($x^2+2x+4$ has discriminant $-12<0$) (f) $(0,2)$

30. $\dfrac{(x-1)(x+1)}{(x+1)^2}=\dfrac{x-1}{x+1}$
    (a) $x\neq-1$ (b) none: one factor of $(x+1)$ is still on the bottom (c) $x=-1$ (d) HA $y=1$ (e) $x=1$ (f) $(0,-1)$

**Part F** (sample answers)

31. $f(x)=\dfrac{x-1}{(x-2)(x+3)}$
32. $f(x)=\dfrac{2x(x-4)}{(x+1)(x-4)}$. Any numerator of the form $2(x-c)(x-4)$ with $c\neq-1,\ c\neq4$ works.

</details>
