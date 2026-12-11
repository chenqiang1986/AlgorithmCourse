# Function Behavior Cheatsheet
*AP Calculus / Function Behavior*

How to use $f'$ and $f''$ to find where $f$ is **increasing / decreasing**, **concave up / concave down**, and where it has **critical points**, **local max / min**, and **inflection points**.

## 1. The big picture

Memory aid: **$f'$ tells direction, $f''$ tells bending.**

### Part A — Interval properties (true on a whole interval)

| Property of $f$ | Meaning | Rule |
|---|---|---|
| $f$ increasing | graph goes up | $f'>0$ |
| $f$ decreasing | graph goes down | $f'<0$ |
| $f$ concave up ($\cup$) | slope is getting bigger: $f'$ increasing | $f''>0$ |
| $f$ concave down ($\cap$) | slope is getting smaller: $f'$ decreasing | $f''<0$ |

Chains to remember:

$$
f \text{ increasing} \;\Longleftarrow\; f'>0
\qquad\qquad
f \text{ concave up} \;\Longleftrightarrow\; f' \text{ increasing} \;\Longleftarrow\; f''>0
$$

### Part B — Point properties (true at one point $x=c$)

| Point property | What happens around $c$ | In terms of derivatives |
|---|---|---|
| **Critical point** | horizontal tangent, corner, cusp, or vertical tangent | $c$ in the domain of $f$; $f'(c)=0$ or $f'(c)$ undefined |
| **Local max** | $f$ increases, then decreases | $f'$: $+$ then $-$ |
| **Local min** | $f$ decreases, then increases | $f'$: $-$ then $+$ |
| **Inflection point** | concavity switches ($\cup\leftrightarrow\cap$) | $f''$ changes sign ($f$ continuous at $c$) |

#### Quick test decision tree (local max / min)

<svg viewBox="0 0 720 400" width="720" role="img" aria-labelledby="tree-title tree-desc" xmlns="http://www.w3.org/2000/svg">
  <title id="tree-title">Quick test decision tree for local max and min</title>
  <desc id="tree-desc">If f prime of c equals 0, c is a critical point. Then if f double prime of c is positive, local min; if negative, local max; if zero, inconclusive, so check the sign of f prime around c. If f prime of c is undefined, c is a critical point with no f double prime, so check the sign of f prime around c. Sign plus then minus gives local max, minus then plus gives local min, no change gives neither.</desc>
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#475569"/></marker>
  </defs>
  <rect width="720" height="400" rx="12" fill="#fffdf8"/>
  <g fill="none" stroke="#475569" stroke-width="2" marker-end="url(#arr)">
    <path d="M150 112H183"/>
    <path d="M325 112H345V42H368"/>
    <path d="M345 112H368"/>
    <path d="M345 112V182H368"/>
    <path d="M490 42H528"/>
    <path d="M490 112H528"/>
    <path d="M430 204V248"/>
    <path d="M150 272H368"/>
    <path d="M535 294V312H285V328"/>
    <path d="M535 312H450V328"/>
    <path d="M535 312H615V328"/>
  </g>
  <g stroke-width="2">
    <rect x="20" y="90" width="130" height="44" rx="8" fill="#ccfbf1" stroke="#0f766e"/>
    <rect x="20" y="250" width="130" height="44" rx="8" fill="#ccfbf1" stroke="#0f766e"/>
    <rect x="185" y="90" width="140" height="44" rx="8" fill="#e2e8f0" stroke="#475569"/>
    <rect x="370" y="20" width="120" height="44" rx="8" fill="#fef3c7" stroke="#b45309"/>
    <rect x="370" y="90" width="120" height="44" rx="8" fill="#fef3c7" stroke="#b45309"/>
    <rect x="370" y="160" width="120" height="44" rx="8" fill="#fef3c7" stroke="#b45309"/>
    <rect x="370" y="250" width="330" height="44" rx="8" fill="#fef3c7" stroke="#b45309"/>
    <rect x="530" y="20" width="170" height="44" rx="8" fill="#0f766e" stroke="#0f766e"/>
    <rect x="530" y="90" width="170" height="44" rx="8" fill="#0f766e" stroke="#0f766e"/>
    <rect x="210" y="330" width="150" height="50" rx="8" fill="#0f766e" stroke="#0f766e"/>
    <rect x="375" y="330" width="150" height="50" rx="8" fill="#0f766e" stroke="#0f766e"/>
    <rect x="540" y="330" width="150" height="50" rx="8" fill="#64748b" stroke="#64748b"/>
  </g>
  <g font-family="sans-serif" font-size="16" fill="#1f2937" text-anchor="middle">
    <text x="85" y="117">f′(c) = 0</text>
    <text x="85" y="277">f′(c) undefined</text>
    <text x="255" y="117">critical point</text>
    <text x="430" y="47">f″(c) &gt; 0</text>
    <text x="430" y="117">f″(c) &lt; 0</text>
    <text x="430" y="187">f″(c) = 0</text>
    <text x="535" y="277">check the sign of f′ around c</text>
  </g>
  <g font-family="sans-serif" font-size="13" fill="#475569" text-anchor="middle">
    <text x="260" y="264">critical point, but no f″(c)</text>
    <text x="482" y="231">inconclusive</text>
  </g>
  <g font-family="sans-serif" font-size="16" font-weight="bold" fill="#ffffff" text-anchor="middle">
    <text x="615" y="47">local MIN  (∪ bottom)</text>
    <text x="615" y="117">local MAX  (∩ top)</text>
    <text x="285" y="352" font-weight="normal" font-size="14">f′: + then −</text>
    <text x="285" y="371">local MAX</text>
    <text x="450" y="352" font-weight="normal" font-size="14">f′: − then +</text>
    <text x="450" y="371">local MIN</text>
    <text x="615" y="352" font-weight="normal" font-size="14">f′: no sign change</text>
    <text x="615" y="371">neither</text>
  </g>
</svg>

#### Decision tree (inflection point)

<svg viewBox="0 0 720 220" width="720" role="img" aria-labelledby="infl-title infl-desc" xmlns="http://www.w3.org/2000/svg">
  <title id="infl-title">Decision tree for inflection points</title>
  <desc id="infl-desc">If f double prime of c equals 0, or f double prime of c is undefined while f of c is defined, then c is an inflection candidate. Check the sign of f double prime around c. If it changes sign, c is an inflection point. If there is no sign change, it is not an inflection point.</desc>
  <defs>
    <marker id="arr2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#475569"/></marker>
  </defs>
  <rect width="720" height="220" rx="12" fill="#fffdf8"/>
  <g fill="none" stroke="#475569" stroke-width="2">
    <path d="M160 60H177V115H193" marker-end="url(#arr2)"/>
    <path d="M160 170H177V115"/>
    <path d="M335 115H368" marker-end="url(#arr2)"/>
    <path d="M510 115H527V60H543" marker-end="url(#arr2)"/>
    <path d="M527 115V170H543" marker-end="url(#arr2)"/>
  </g>
  <g stroke-width="2">
    <rect x="20" y="35" width="140" height="50" rx="8" fill="#ccfbf1" stroke="#0f766e"/>
    <rect x="20" y="145" width="140" height="50" rx="8" fill="#ccfbf1" stroke="#0f766e"/>
    <rect x="195" y="90" width="140" height="50" rx="8" fill="#e2e8f0" stroke="#475569"/>
    <rect x="370" y="90" width="140" height="50" rx="8" fill="#fef3c7" stroke="#b45309"/>
    <rect x="545" y="35" width="160" height="50" rx="8" fill="#0f766e" stroke="#0f766e"/>
    <rect x="545" y="145" width="160" height="50" rx="8" fill="#64748b" stroke="#64748b"/>
  </g>
  <g font-family="sans-serif" font-size="16" fill="#1f2937" text-anchor="middle">
    <text x="90" y="66">f″(c) = 0</text>
    <text x="90" y="166">f″(c) undefined</text>
    <text x="90" y="185" font-size="13" fill="#475569">(but f(c) defined)</text>
    <text x="265" y="111">inflection</text>
    <text x="265" y="130">candidate</text>
    <text x="440" y="111">check the sign</text>
    <text x="440" y="130">of f″ around c</text>
  </g>
  <g font-family="sans-serif" font-size="14" fill="#ffffff" text-anchor="middle">
    <text x="625" y="56">f″ changes sign</text>
    <text x="625" y="75" font-size="16" font-weight="bold">inflection point</text>
    <text x="625" y="166">f″: no sign change</text>
    <text x="625" y="185" font-size="16" font-weight="bold">not inflection</text>
  </g>
</svg>

Example: $f(x)=x^4$ has $f''(0)=0$, but $f''=12x^2\ge0$ on both sides. There is no sign change, so $x=0$ is **not** an inflection point.

Notes:
- A point where $f$ is undefined (e.g., a vertical asymptote) is never a critical point or an inflection point, but it still splits the sign chart.

## 2. The four shapes

<svg viewBox="0 0 720 200" width="720" role="img" aria-labelledby="shapes-title shapes-desc" xmlns="http://www.w3.org/2000/svg">
  <title id="shapes-title">Four combinations of increasing/decreasing and concave up/down</title>
  <desc id="shapes-desc">Four small curves. Increasing and concave up: rising and getting steeper. Increasing and concave down: rising and flattening. Decreasing and concave up: falling and flattening. Decreasing and concave down: falling and getting steeper.</desc>
  <rect width="720" height="200" rx="12" fill="#fffdf8"/>
  <g font-family="sans-serif" font-size="14" fill="#1f2937" text-anchor="middle">
    <g transform="translate(5,10)">
      <path d="M20 120 Q110 120 150 30" fill="none" stroke="#0f766e" stroke-width="4"/>
      <text x="85" y="150">f′ &gt; 0, f″ &gt; 0</text>
      <text x="85" y="170" fill="#475569">① increasing, concave up</text>
    </g>
    <g transform="translate(185,10)">
      <path d="M20 120 Q60 30 150 30" fill="none" stroke="#0f766e" stroke-width="4"/>
      <text x="85" y="150">f′ &gt; 0, f″ &lt; 0</text>
      <text x="85" y="170" fill="#475569">② increasing, concave down</text>
    </g>
    <g transform="translate(365,10)">
      <path d="M20 30 Q60 120 150 120" fill="none" stroke="#b45309" stroke-width="4"/>
      <text x="85" y="150">f′ &lt; 0, f″ &gt; 0</text>
      <text x="85" y="170" fill="#475569">③ decreasing, concave up</text>
    </g>
    <g transform="translate(545,10)">
      <path d="M20 30 Q110 30 150 120" fill="none" stroke="#b45309" stroke-width="4"/>
      <text x="85" y="150">f′ &lt; 0, f″ &lt; 0</text>
      <text x="85" y="170" fill="#475569">④ decreasing, concave down</text>
    </g>
  </g>
</svg>

## 3. Step-by-step procedure

Build **one combined sign chart** for $f'$ and $f''$ together. Every interval then matches exactly one of the four shapes ①–④.

1. **Domain.** Find the domain of $f$. Note any points where $f$ is undefined.
2. **Compute $f'$ and $f''$.** Factor both completely.
3. **Find all the key points.**
   - Critical points: $f'(x)=0$ or $f'$ undefined (in the domain).
   - Inflection candidates: $f''(x)=0$ or $f''$ undefined (in the domain).
   - Points not in the domain of $f$ (they split the line but are never answers).
4. **Put them all in order on one number line.** Mix the two lists and sort from smallest to largest. These points cut the line into intervals.
5. **Make the combined chart.** For each interval, pick one test value and record:
   - the sign of $f'$ ($+$ ⇒ increasing, $-$ ⇒ decreasing),
   - the sign of $f''$ ($+$ ⇒ concave up, $-$ ⇒ concave down),
   - the **shape**, which is exactly one of ① ② ③ ④.

   | Interval | $(\ \ ,\ \ )$ | $(\ \ ,\ \ )$ | $(\ \ ,\ \ )$ | … |
   |---|---|---|---|---|
   | Test $x$ | | | | |
   | Sign of $f'$ | | | | |
   | Sign of $f''$ | | | | |
   | Shape | | | | |

6. **Read each key point** by comparing the columns on its left and right:
   - $f'$ goes $+\to-$ ⇒ **local max**; $-\to+$ ⇒ **local min**; no change ⇒ neither.
   - $f''$ changes sign (and $f$ is continuous there) ⇒ **inflection point**; no change ⇒ not one.
   - One point can be checked for both. For example, it may have $f'$ undefined *and* $f''$ undefined.
7. **Find $y$-values** by plugging into the original $f$ (not $f'$ or $f''$).

Tip: sketch the shapes from left to right, one interval after another, and you have a rough graph of $f$.

## 4. Worked Example 1 — polynomial

$$
f(x)=x^3-3x^2-9x+5
$$

**Step 1–2. Domain and derivatives.** The domain is all reals.

$$
f'(x)=3x^2-6x-9=3(x+1)(x-3), \qquad f''(x)=6x-6=6(x-1)
$$

**Step 3. Key points.**
- Critical points ($f'=0$): $x=-1,\ x=3$.
- Inflection candidate ($f''=0$): $x=1$.

**Step 4. In order:** $-1,\ 1,\ 3$, which gives four intervals.

**Step 5. Combined chart.**

| Interval | $(-\infty,-1)$ | $(-1,1)$ | $(1,3)$ | $(3,\infty)$ |
|---|---|---|---|---|
| Test $x$ | $-2$ | $0$ | $2$ | $4$ |
| Sign of $f'$ | $+$ | $-$ | $-$ | $+$ |
| Sign of $f''$ | $-$ | $-$ | $+$ | $+$ |
| Shape | ② inc, concave down | ④ dec, concave down | ③ dec, concave up | ① inc, concave up |

**Step 6–7. Read each key point.**

| Point | $f'$ left → right | $f''$ left → right | Conclusion |
|---|---|---|---|
| $x=-1$ | $+\to-$ | $-\to-$ | **local max** $(-1,\,10)$ |
| $x=1$ | $-\to-$ | $-\to+$ | **inflection point** $(1,\,-6)$ |
| $x=3$ | $-\to+$ | $+\to+$ | **local min** $(3,\,-22)$ |

Check with the Second Derivative Test: $f''(-1)=-12<0$ ⇒ max ✓, $f''(3)=12>0$ ⇒ min ✓.

<svg viewBox="0 0 720 360" width="720" role="img" aria-labelledby="ex1-title ex1-desc" xmlns="http://www.w3.org/2000/svg">
  <title id="ex1-title">Graph of f(x) = x cubed minus 3 x squared minus 9 x plus 5</title>
  <desc id="ex1-desc">The cubic rises to a local maximum at (-1, 10), falls through an inflection point at (1, -6), reaches a local minimum at (3, -22), then rises again.</desc>
  <rect width="720" height="360" rx="12" fill="#fffdf8"/>
  <g stroke="#94a3b8" stroke-width="1.5">
    <path d="M60 136H680"/>
    <path d="M290 30V330"/>
    <path d="M220 131V141M360 131V141M500 131V141"/>
  </g>
  <rect x="80" y="30" width="280" height="300" fill="#fef3c7" opacity=".45"/>
  <rect x="360" y="30" width="300" height="300" fill="#ccfbf1" opacity=".45"/>
  <polyline fill="none" stroke="#0f766e" stroke-width="4" points="80.0,312.0 87.0,284.2 94.0,258.2 101.0,234.0 108.0,211.6 115.0,191.0 122.0,172.0 129.0,154.7 136.0,138.9 143.0,124.7 150.0,112.0 157.0,100.7 164.0,90.8 171.0,82.3 178.0,75.0 185.0,69.0 192.0,64.2 199.0,60.5 206.0,58.0 213.0,56.5 220.0,56.0 227.0,56.5 234.0,57.9 241.0,60.1 248.0,63.2 255.0,67.0 262.0,71.6 269.0,76.8 276.0,82.6 283.0,89.0 290.0,96.0 297.0,103.4 304.0,111.3 311.0,119.5 318.0,128.1 325.0,137.0 332.0,146.1 339.0,155.4 346.0,164.9 353.0,174.4 360.0,184.0 367.0,193.6 374.0,203.1 381.0,212.6 388.0,221.9 395.0,231.0 402.0,239.9 409.0,248.5 416.0,256.7 423.0,264.6 430.0,272.0 437.0,279.0 444.0,285.4 451.0,291.2 458.0,296.4 465.0,301.0 472.0,304.8 479.0,307.9 486.0,310.1 493.0,311.5 500.0,312.0 507.0,311.5 514.0,310.0 521.0,307.5 528.0,303.8 535.0,299.0 542.0,293.0 549.0,285.7 556.0,277.2 563.0,267.3 570.0,256.0 577.0,243.3 584.0,229.1 591.0,213.3 598.0,196.0 605.0,177.0 612.0,156.4 619.0,134.0 626.0,109.8 633.0,83.8 640.0,56.0"/>
  <g fill="#1f2937"><circle cx="220" cy="56" r="6"/><circle cx="500" cy="312" r="6"/></g>
  <circle cx="360" cy="184" r="6" fill="#fffdf8" stroke="#b45309" stroke-width="3"/>
  <g font-family="sans-serif" font-size="15" fill="#1f2937">
    <text x="232" y="48">local max (−1, 10)</text>
    <text x="372" y="182">inflection (1, −6)</text>
    <text x="512" y="326">local min (3, −22)</text>
    <text x="210" y="156">−1</text><text x="355" y="156">1</text><text x="495" y="156">3</text>
    <text x="668" y="128">x</text>
  </g>
  <g font-family="sans-serif" font-size="14" fill="#475569">
    <text x="90" y="324">concave down (f″ &lt; 0)</text>
    <text x="520" y="48">concave up (f″ &gt; 0)</text>
  </g>
</svg>

## 5. Worked Example 2 — derivative undefined

$$
f(x)=x^{2/3}(x-5)=x^{5/3}-5x^{2/3}, \qquad \text{domain: all reals}
$$

**Step 2. Derivatives.**

$$
f'(x)=\tfrac53x^{2/3}-\tfrac{10}{3}x^{-1/3}=\frac{5(x-2)}{3x^{1/3}},
\qquad
f''(x)=\tfrac{10}{9}x^{-1/3}+\tfrac{10}{9}x^{-4/3}=\frac{10(x+1)}{9x^{4/3}}
$$

**Step 3. Key points.**
- Critical points: $x=2$ ($f'=0$) and $x=0$ ($f'$ undefined, but $f(0)=0$ exists).
- Inflection candidates: $x=-1$ ($f''=0$) and $x=0$ ($f''$ undefined).

**Step 4. In order:** $-1,\ 0,\ 2$, which gives four intervals. Note that $x=0$ appears in both lists.

**Step 5. Combined chart.** Use $x^{1/3}$ (same sign as $x$) and $x^{4/3}>0$ for $x\ne0$.

| Interval | $(-\infty,-1)$ | $(-1,0)$ | $(0,2)$ | $(2,\infty)$ |
|---|---|---|---|---|
| Test $x$ | $-8$ | $-\tfrac18$ | $1$ | $8$ |
| Sign of $f'$ | $+$ | $+$ | $-$ | $+$ |
| Sign of $f''$ | $-$ | $+$ | $+$ | $+$ |
| Shape | ② inc, concave down | ① inc, concave up | ③ dec, concave up | ① inc, concave up |

**Step 6–7. Read each key point.**

| Point | $f'$ left → right | $f''$ left → right | Conclusion |
|---|---|---|---|
| $x=-1$ | $+\to+$ | $-\to+$ | **inflection point** $(-1,\,-6)$, not an extremum |
| $x=0$ | $+\to-$ | $+\to+$ | **local max** $(0,\,0)$ (a cusp), **not** an inflection point |
| $x=2$ | $-\to+$ | $+\to+$ | **local min** $(2,\,-3\sqrt[3]{4})\approx(2,\,-4.76)$ |

At $x=0$ the Second Derivative Test cannot be used, because $f''(0)$ does not exist. The combined chart still gives the answer.

## 6. Reading the graph of $f'$ (very common on the AP exam)

When you are given the **graph of $f'$**, not $f$:

| On the graph of $f'$ you see… | It means for $f$… |
|---|---|
| $f'$ above the $x$-axis | $f$ increasing |
| $f'$ below the $x$-axis | $f$ decreasing |
| $f'$ crosses the axis from above to below | local **max** of $f$ |
| $f'$ crosses the axis from below to above | local **min** of $f$ |
| $f'$ touches the axis but does not cross | critical point, **not** an extremum |
| $f'$ rising (going uphill) | $f$ concave up ($f''>0$) |
| $f'$ falling (going downhill) | $f$ concave down ($f''<0$) |
| $f'$ has a local max or local min (turning point) | **inflection point** of $f$ |

Do not confuse the two: on the graph of $f'$, **zeros** of $f'$ give extrema of $f$; **turning points** of $f'$ give inflection points of $f$.

When given the graph of $f''$: above the axis ⇒ $f$ concave up; below ⇒ concave down; crosses the axis ⇒ inflection point of $f$.

## 7. Common traps

| Trap | Counterexample |
|---|---|
| "$f'(c)=0$ means extremum." | $f(x)=x^3$: $f'(0)=0$, but $f'$ is $+$ on both sides ⇒ no max/min. |
| "$f''(c)=0$ means inflection point." | $f(x)=x^4$: $f''(0)=0$, but $f''\ge0$ on both sides ⇒ concave up throughout, no inflection. |
| "$f'(c)$ undefined is not a critical point." | $f(x)=\lvert x\rvert$: $f'(0)$ undefined, yet $x=0$ is a local min. |
| "Vertical asymptotes are critical points." | $f(x)=1/x$: $x=0$ is not in the domain ⇒ not a critical point (but still split the sign chart there). |
| "Second Derivative Test with $f''(c)=0$ proves something." | It is **inconclusive**; switch to the First Derivative Test. |
| Giving the point as $(c, f'(c))$. | Always use the original function: $(c, f(c))$. |
| Local vs. absolute extrema. | For an **absolute** max/min on $[a,b]$, compare $f$ at all critical points **and** at the endpoints $a,b$ (Candidates Test). |

## 8. AP Free-Response justification language

Graders want the **reason** tied to the derivative's sign. Use sentences like these:

- **Increasing:** "$f$ is increasing on $(a,b)$ because $f'(x)>0$ on $(a,b)$."
- **Decreasing:** "$f$ is decreasing on $(a,b)$ because $f'(x)<0$ on $(a,b)$."
- **Local max:** "$f$ has a relative maximum at $x=c$ because $f'$ changes from positive to negative at $x=c$."
- **Local min:** "$f$ has a relative minimum at $x=c$ because $f'$ changes from negative to positive at $x=c$."
- **Concave up (from $f'$ graph):** "The graph of $f$ is concave up on $(a,b)$ because $f'$ is increasing on $(a,b)$."
- **Inflection point:** "The graph of $f$ has a point of inflection at $x=c$ because $f''$ changes sign at $x=c$" — or, from a graph of $f'$: "because $f'$ changes from increasing to decreasing at $x=c$."

Avoid vague words: say "**$f'$** changes sign," not "it changes sign" or "the slope changes."

## 9. One-page summary

$$
\begin{array}{c|c|c}
 & f' & f'' \\ \hline
> 0 & f \text{ increasing} & f \text{ concave up} \\
< 0 & f \text{ decreasing} & f \text{ concave down} \\
= 0 \text{ or undefined} & \text{critical point (candidate for max/min)} & \text{candidate for inflection} \\
\text{changes sign} & \text{local max } (+\to-) \text{ or min } (-\to+) & \text{inflection point}
\end{array}
$$
