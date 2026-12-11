# Optimization Problems Cheatsheet
*AP Calculus / Function Behavior*

How to turn a word problem ("largest volume", "least cost", "closest point") into a one-variable function, find its **absolute** max or min with derivatives, and justify the answer the way AP graders expect.

This builds on [01-function-behavior-cheatsheet.md](./01-function-behavior-cheatsheet.md): critical points and sign charts of $f'$. The new tool here is the **candidate method**, which also uses one-sided limits.

## 1. The big picture

An optimization problem always has three ingredients:

| Ingredient | What it is | Example |
|---|---|---|
| **Objective** | the quantity to make biggest or smallest | volume $V$, area $A$, cost $C$, distance $D$ |
| **Constraint** | a fixed condition linking the variables | "perimeter is 100 m", "volume is 1000 cm³" |
| **Domain** | the values that make physical sense | lengths $\ge 0$, $x$ can't exceed the sheet's half-width |

Memory aid: **Objective → use the constraint to get one variable → find the domain → take the derivative.**

The goal is an **absolute** (global) extremum on the domain. A local max is not enough. You must show it is the best over the **whole** domain.

## 2. The candidate method (one method for every domain)

<svg viewBox="0 0 720 385" width="720" role="img" aria-labelledby="opt-flow-title opt-flow-desc" xmlns="http://www.w3.org/2000/svg">
  <title id="opt-flow-title">Three-step candidate method for global max and min</title>
  <desc id="opt-flow-desc">Step 1, collect candidates, shown as four separate boxes: reachable endpoints such as a in the interval from a closed to b open; critical points where f prime is zero or undefined; discontinuities such as a jump or hole; and unreachable endpoints such as b in that interval, or plus or minus infinity. Step 2, evaluate each one, shown as two boxes. Reachable endpoints and critical points point to the function value box, f of c. Discontinuities point to both boxes: f of c if defined, and the left and right limits. Unreachable endpoints point to the limit box. Step 3, compare: all values from both boxes are pooled and feed two boxes; the largest value is the global max and the smallest value is the global min. A warning box at the bottom says: if the winner is a limit and not a value of f, f never reaches it, so there is no global max or min; the winner is a supremum or infimum instead.</desc>
  <defs>
    <marker id="farr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#475569"/></marker>
  </defs>
  <rect width="720" height="385" rx="12" fill="#fffdf8"/>
  <g font-family="sans-serif" font-size="16" font-weight="bold" fill="#1f2937">
    <text x="20" y="30">① Collect candidates</text>
    <text x="300" y="30">② Evaluate each one</text>
    <text x="540" y="30">③ Compare</text>
  </g>
  <g fill="none" stroke="#475569" stroke-width="2" marker-end="url(#farr)">
    <path d="M220 70L298 82"/>
    <path d="M220 132L298 120"/>
    <path d="M220 194L298 140"/>
    <path d="M220 194L298 214"/>
    <path d="M220 256L298 248"/>
    <path d="M480 85L538 85"/>
    <path d="M480 130L538 200"/>
    <path d="M480 196L538 126"/>
    <path d="M480 251L538 251"/>
  </g>
  <g stroke-width="2">
    <rect x="20" y="45" width="200" height="50" rx="8" fill="#ccfbf1" stroke="#0f766e"/>
    <rect x="20" y="107" width="200" height="50" rx="8" fill="#ccfbf1" stroke="#0f766e"/>
    <rect x="20" y="169" width="200" height="50" rx="8" fill="#ccfbf1" stroke="#0f766e"/>
    <rect x="20" y="231" width="200" height="50" rx="8" fill="#ccfbf1" stroke="#0f766e"/>
    <rect x="300" y="45" width="180" height="110" rx="8" fill="#e2e8f0" stroke="#475569"/>
    <rect x="300" y="171" width="180" height="110" rx="8" fill="#e2e8f0" stroke="#475569"/>
    <rect x="540" y="45" width="160" height="110" rx="8" fill="#0f766e" stroke="#0f766e"/>
    <rect x="540" y="171" width="160" height="110" rx="8" fill="#0f766e" stroke="#0f766e"/>
    <rect x="20" y="303" width="680" height="62" rx="8" fill="#fef3c7" stroke="#b45309"/>
  </g>
  <g font-family="sans-serif" fill="#1f2937" text-anchor="middle">
    <g font-size="14" font-weight="bold">
      <text x="120" y="66">reachable endpoint</text>
      <text x="120" y="128">critical point</text>
      <text x="120" y="190">discontinuity</text>
      <text x="120" y="252">unreachable endpoint</text>
    </g>
    <g font-size="13" fill="#475569">
      <text x="120" y="85">e.g. a in [a, b)</text>
      <text x="120" y="147">f′ = 0 or f′ undefined</text>
      <text x="120" y="209">a jump or a hole</text>
      <text x="120" y="271">e.g. b in [a, b), or ±∞</text>
    </g>
    <text x="390" y="85" font-size="15" font-weight="bold">function value</text>
    <text x="390" y="112" font-size="16">f(c)</text>
    <text x="390" y="135" font-size="12" fill="#475569">(discontinuity: if defined)</text>
    <text x="390" y="203" font-size="15" font-weight="bold">limit</text>
    <text x="390" y="228" font-size="13">discontinuity: x → c⁻, x → c⁺</text>
    <text x="390" y="252" font-size="13">unreachable end:</text>
    <text x="390" y="270" font-size="13">x → b⁻ or x → ±∞</text>
  </g>
  <g font-family="sans-serif" font-size="15" fill="#ffffff" text-anchor="middle">
    <text x="620" y="94" font-weight="bold">largest value</text>
    <text x="620" y="116">→ global max</text>
    <text x="620" y="220" font-weight="bold">smallest value</text>
    <text x="620" y="242">→ global min</text>
  </g>
  <g font-family="sans-serif" fill="#1f2937" text-anchor="middle">
    <text x="360" y="328" font-size="15" font-weight="bold">⚠ Is the winner a limit, not a value of f?</text>
    <text x="360" y="350" font-size="14">Then f never reaches it: there is no global max (min). The winner is a sup (inf).</text>
  </g>
</svg>

> **Call-out: a limit can win but is never reached.** If the winner comes from a limit and no candidate *value* $f(c)$ equals it, then $f$ never actually reaches it. There is **no** global max (or min). The winner is the **supremum** $\sup f$ (or **infimum** $\inf f$) instead.
>
> Example: $f(x)=x^2$ on $[0,1)$. Candidates: $f(0)=0$, and $\lim_{x\to1^-}x^2=1$. Min $=0$ at $x=0$. The largest value is $1$, but it is a limit: **no max**, $\sup f=1$.

Why it works: between neighboring candidates, $f$ is continuous and $f'$ has no zeros, so $f$ only goes up or only goes down there. So the biggest and smallest values must show up at the candidates.

## 3. Worked Example 1 — open box (closed interval)

> A $12$ in $\times$ $12$ in square of cardboard has a square of side $x$ cut from each corner. The sides are folded up to make an open-top box. What $x$ gives the largest volume?

<svg viewBox="0 0 720 300" width="720" role="img" aria-labelledby="box-title box-desc" xmlns="http://www.w3.org/2000/svg">
  <title id="box-title">Cutting corners from a 12 by 12 sheet to make an open box</title>
  <desc id="box-desc">Left: a 12 by 12 inch square sheet with a small square of side x shaded at each of the four corners, and dashed fold lines between the corner squares. The middle part has side length 12 minus 2x. Right: the folded open-top box, whose base is 12 minus 2x by 12 minus 2x and whose height is x.</desc>
  <defs>
    <marker id="barr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#475569"/></marker>
  </defs>
  <rect width="720" height="300" rx="12" fill="#fffdf8"/>
  <g transform="translate(60,30)">
    <rect x="0" y="0" width="240" height="240" fill="#ccfbf1" stroke="#0f766e" stroke-width="2"/>
    <g fill="#fef3c7" stroke="#b45309" stroke-width="2">
      <rect x="0" y="0" width="40" height="40"/>
      <rect x="200" y="0" width="40" height="40"/>
      <rect x="0" y="200" width="40" height="40"/>
      <rect x="200" y="200" width="40" height="40"/>
    </g>
    <g stroke="#475569" stroke-width="1.5" stroke-dasharray="6 5">
      <path d="M40 40H200V200H40Z"/>
    </g>
    <g font-family="sans-serif" font-size="15" fill="#1f2937" text-anchor="middle">
      <text x="20" y="25">x</text>
      <text x="120" y="125">12 − 2x</text>
      <text x="120" y="262">12 in</text>
    </g>
  </g>
  <path d="M330 150H390" stroke="#475569" stroke-width="2" fill="none" marker-end="url(#barr)"/>
  <text x="360" y="140" font-family="sans-serif" font-size="13" fill="#475569" text-anchor="middle">fold up</text>
  <g transform="translate(420,70)" stroke-width="2" stroke-linejoin="round">
    <path d="M0 80L160 80L230 30L70 30Z" fill="#fffdf8" stroke="#0f766e"/>
    <path d="M0 80V160H160V80Z" fill="#ccfbf1" stroke="#0f766e" opacity=".9"/>
    <path d="M160 80L230 30V110L160 160Z" fill="#a7f3d0" stroke="#0f766e"/>
    <g font-family="sans-serif" font-size="15" fill="#1f2937" text-anchor="middle">
      <text x="80" y="185">12 − 2x</text>
      <text x="222" y="155" text-anchor="start">12 − 2x</text>
      <text x="-14" y="125">x</text>
    </g>
  </g>
</svg>

**Objective.** $V=(\text{length})(\text{width})(\text{height})$, and the constraint (the $12$ in sheet) is already built into the lengths:

$$
V(x)=x(12-2x)^2
$$

**Domain.** $x\ge0$ and $12-2x\ge0$, so $0\le x\le6$. Both endpoints are **reachable**.

**Derivative.** Product rule, then factor out $(12-2x)$:

$$
\begin{aligned}
V'(x)&=(12-2x)^2+x\cdot2(12-2x)(-2)\\
&=(12-2x)\big[(12-2x)-4x\big]\\
&=(12-2x)(12-6x)=12(6-x)(2-x)
\end{aligned}
$$

Critical points: $x=2$ and $x=6$ (an endpoint anyway).

**Candidates.** No discontinuities ($V$ is a polynomial).

| $x$ | $0$ (reachable endpoint) | $2$ (critical) | $6$ (reachable endpoint) |
|---|---|---|---|
| $V(x)$ | $0$ | $2\cdot8^2=128$ | $0$ |

The largest value, $128$, is a function value, so it is a true max.

**Answer.** Cut squares of side $x=2$ in. The maximum volume is $128\text{ in}^3$.

## 4. Worked Example 2 — soup can (unreachable endpoints)

> A closed cylindrical can must hold $1000\text{ cm}^3$. Find the radius and height that use the least metal (surface area).

**Objective and constraint.**

$$
S=2\pi r^2+2\pi rh, \qquad \pi r^2h=1000 \;\Rightarrow\; h=\frac{1000}{\pi r^2}
$$

**One variable.**

$$
S(r)=2\pi r^2+2\pi r\cdot\frac{1000}{\pi r^2}=2\pi r^2+\frac{2000}{r}
$$

**Domain.** $r>0$, with no upper limit. Both ends, $r\to0^+$ and $r\to\infty$, are **unreachable**.

**Derivative.**

$$
S'(r)=4\pi r-\frac{2000}{r^2}=0
\;\Rightarrow\; 4\pi r^3=2000
\;\Rightarrow\; r=\sqrt[3]{\frac{500}{\pi}}\approx5.42\text{ cm}
$$

**Candidates.** No discontinuities on $r>0$.

| Candidate | $r\to0^+$ (unreachable) | $r=\sqrt[3]{500/\pi}\approx5.42$ (critical) | $r\to\infty$ (unreachable) |
|---|---|---|---|
| Value | $\lim S=\infty$ ($\tfrac{2000}{r}$ blows up) | $S\approx554$ | $\lim S=\infty$ ($2\pi r^2$ blows up) |

The smallest value, $\approx554$, is a function value, so it is the **global min**. (The "largest" is $\infty$, a limit: there is no max, which makes sense — a can can waste any amount of metal.)

**Answer.** Use $4\pi r^3=2000$ to simplify:

$$
h=\frac{1000}{\pi r^2}=\frac{1000\,r}{\pi r^3}=\frac{1000\,r}{500}=2r\approx10.84\text{ cm}
$$

The best can has $r\approx5.42$ cm and $h\approx10.84$ cm — its height equals its diameter. The minimum surface area is $S=6\pi r^2\approx554\text{ cm}^2$.

## 5. Worked Example 3 — closest point (distance trick + endpoint)

> Find the point on the curve $y=\sqrt{x}$ closest to the point $(4,0)$.

<svg viewBox="0 0 640 260" width="640" role="img" aria-labelledby="dist-title dist-desc" xmlns="http://www.w3.org/2000/svg">
  <title id="dist-title">Closest point on y equals square root of x to the point (4, 0)</title>
  <desc id="dist-desc">The curve y equals square root of x starts at the origin and rises slowly to the right. The point (4, 0) is on the x-axis. A segment connects (4, 0) to the closest point on the curve, (3.5, square root of 3.5), which is approximately (3.5, 1.87). The segment meets the curve at a right angle. The segment has length about 1.94.</desc>
  <rect width="640" height="260" rx="12" fill="#fffdf8"/>
  <g stroke="#94a3b8" stroke-width="1.5">
    <path d="M60 220H610"/>
    <path d="M80 10V235"/>
    <path d="M160 215V225M240 215V225M320 215V225M400 215V225M480 215V225M560 215V225"/>
  </g>
  <polyline fill="none" stroke="#0f766e" stroke-width="4" points="80,220 88,194.7 100,180 120,163.4 160,140 200,122 240,106.9 280,93.5 320,81.4 360,70.3 400,60 480,41.1 560,24.1"/>
  <path d="M400 220L360 70.3" stroke="#b45309" stroke-width="3" fill="none"/>
  <circle cx="400" cy="220" r="6" fill="#1f2937"/>
  <circle cx="360" cy="70.3" r="6" fill="#fffdf8" stroke="#b45309" stroke-width="3"/>
  <g font-family="sans-serif" font-size="15" fill="#1f2937">
    <text x="410" y="210">(4, 0)</text>
    <text x="250" y="58">closest (3.5, √3.5)</text>
    <text x="390" y="145" fill="#b45309">D ≈ 1.94</text>
    <text x="500" y="30" fill="#0f766e">y = √x</text>
    <text x="155" y="242">1</text><text x="235" y="242">2</text><text x="315" y="242">3</text><text x="395" y="242">4</text><text x="475" y="242">5</text><text x="555" y="242">6</text>
    <text x="616" y="226">x</text>
  </g>
</svg>

**Objective.** A point on the curve is $(x,\sqrt{x})$. Minimize the **squared** distance. $D$ and $D^2$ are smallest at the same $x$ (since $\sqrt{\ }$ is increasing), and $D^2$ has no square root to differentiate:

$$
D^2(x)=(x-4)^2+(\sqrt{x}-0)^2=(x-4)^2+x
$$

**Domain.** $x\ge0$ (for $\sqrt{x}$): $x=0$ is reachable, $x\to\infty$ is not.

**Derivative.**

$$
\frac{d}{dx}D^2=2(x-4)+1=2x-7=0 \;\Rightarrow\; x=\tfrac72
$$

**Candidates.**

| Candidate | $x=0$ (reachable) | $x=\tfrac72$ (critical) | $x\to\infty$ (unreachable) |
|---|---|---|---|
| $D^2$ | $16$ | $\tfrac14+\tfrac72=\tfrac{15}{4}$ | $\lim D^2=\infty$ |

The smallest, $\tfrac{15}{4}$, is a function value ⇒ global min at $x=\tfrac72$.

**Answer.** The closest point is $\left(\tfrac72,\ \sqrt{\tfrac72}\right)\approx(3.5,\ 1.87)$, at distance $D=\sqrt{15/4}=\tfrac{\sqrt{15}}{2}\approx1.94$.

Check: the tangent slope there is $\frac{1}{2\sqrt{3.5}}\approx0.267$ and the segment's slope is $\frac{1.87}{-0.5}\approx-3.74$. Their product is $-1$: the shortest segment meets the curve at a **right angle**.

## 6. Common traps

| Trap | Fix |
|---|---|
| Differentiating before reducing to one variable. | Use the constraint first: the objective must have only **one** variable. |
| Forgetting a candidate (an endpoint, a discontinuity). | The global max can be at an endpoint or a jump. List all four kinds of candidates first. |
| Plugging an unreachable endpoint into $f$. | $f$ is not defined there (or it is $\infty$). Use the one-sided limit. |
| Calling a limit-winner a "max". | If the winner is only a limit, $f$ never reaches it: no max, it is a $\sup$ (or $\inf$ for min). |
| Stopping at a local test ("$f''(c)<0$"). | A local max is not global. Compare **all** candidate values. |
| Keeping critical points outside the domain. | A negative length or $x>6$ in Example 1 is thrown out. |
| Answering with $x$ when the question asks for the value (or the reverse). | Reread the question: "what dimensions?", "what is the maximum area?", "what point?" |
| Leaving out units. | Area in units², volume in units³. |
| Minimizing $D=\sqrt{\ldots}$ directly. | Minimize $D^2$: same $x$, easier derivative. Take the square root only at the end. |

## 7. AP Free-Response justification language

- **Reachable endpoints only:** "$V$ is continuous on $[0,6]$. The candidates are $V(0)=0$, $V(2)=128$, $V(6)=0$. The absolute maximum is $128$, at $x=2$."
- **Unreachable endpoints:** "The only critical point on $(0,\infty)$ is $r=c$. Since $\lim_{r\to0^+}S(r)=\infty$ and $\lim_{r\to\infty}S(r)=\infty$, and $S(c)\approx554$, the absolute minimum is $S(c)$."
- **Limit wins:** "The candidates are $f(0)=0$ and $\lim_{x\to1^-}f(x)=1$. Because $f(x)<1$ for every $x$ in $[0,1)$, $f$ has no absolute maximum."
- **Also accepted on the AP exam:** "$x=c$ is the only critical point, and $f'$ changes from positive to negative there, so $f$ has its absolute maximum at $x=c$."

Always name the function: say "$S'$ changes sign," not "it changes sign."

## 8. One-page summary

$$
\begin{array}{l|l}
\text{Step} & \text{What to do} \\ \hline
1.\ \text{Picture + variables} & \text{label every changing length} \\
2.\ \text{Objective} & \text{formula for the quantity to optimize} \\
3.\ \text{Constraint} & \text{equation from the fixed information} \\
4.\ \text{One variable} & \text{solve the constraint, substitute} \\
5.\ \text{Domain} & \text{which endpoints are reachable?} \\
6.\ \text{Collect candidates} & \text{endpoints (both kinds), critical points, discontinuities} \\
7.\ \text{Evaluate, compare} & f(c) \text{ or limit; largest = max, smallest = min} \\
 & \text{winner only a limit} \Rightarrow \text{no max/min, it is sup/inf} \\
8.\ \text{Answer} & \text{the quantity actually asked, with units}
\end{array}
$$
