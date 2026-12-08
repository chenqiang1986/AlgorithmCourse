# Practice Set: Probability Models
*AP Statistics / Exercise*

This practice set covers **binomial distributions**, **normal distributions**, and
**two-way tables** (joint, marginal, and conditional probability). Try each problem
yourself first, then expand the solution to check your work.

Round final probabilities to 4 decimal places unless told otherwise.

## Formula Reference

**Binomial.** If $X \sim B(n, p)$ counts successes in $n$ independent trials, each with
success probability $p$:

$$
\begin{aligned}
P(X = k) &= \binom{n}{k} p^k (1-p)^{n-k} \\
\mu_X &= np \\
\sigma_X &= \sqrt{np(1-p)}
\end{aligned}
$$

Calculator: `binompdf(n, p, k)` gives $P(X = k)$; `binomcdf(n, p, k)` gives $P(X \le k)$.

Check the **BINS** conditions: **B**inary outcomes, **I**ndependent trials, fixed
**N**umber of trials, **S**ame probability of success on each trial.

**Normal.** If $X \sim N(\mu, \sigma)$:

$$
z = \frac{x - \mu}{\sigma}, \qquad x = \mu + z\sigma
$$

Calculator: `normalcdf(lower, upper, μ, σ)` gives an area; `invNorm(area to the left, μ, σ)`
gives a value.

**Two-way tables / conditional probability.**

$$
\begin{aligned}
P(A \mid B) &= \frac{P(A \text{ and } B)}{P(B)} \\
P(A \text{ or } B) &= P(A) + P(B) - P(A \text{ and } B)
\end{aligned}
$$

$A$ and $B$ are **independent** if and only if $P(A \mid B) = P(A)$.

---

## Problem 1: Is It Binomial?

For each situation, decide whether $X$ has a binomial distribution. If not, name the
condition that fails.

(a) Roll a fair die 12 times; $X$ = number of sixes.

(b) Draw 5 cards *without replacement* from a standard deck; $X$ = number of hearts.

(c) Flip a coin until you get heads; $X$ = number of flips.

(d) A basketball player shoots 20 free throws; she makes 80% of free throws and shots
are independent. $X$ = number made.

<details>
<summary>Solution</summary>

(a) **Binomial.** Success = six, $n = 12$, $p = 1/6$, rolls are independent.

(b) **Not binomial.** Without replacement, the trials are not independent (the
probability of a heart changes after each draw), so **I** and **S** fail.

(c) **Not binomial.** There is no fixed number of trials (**N** fails). This is a
geometric setting.

(d) **Binomial.** $n = 20$, $p = 0.8$, independent trials, success/failure outcome.

</details>

## Problem 2: Free Throws

A player makes 70% of her free throws. She shoots 10 free throws (assume independent).
Let $X$ = number made.

(a) Find $P(X = 7)$.

(b) Find $P(X \ge 8)$.

(c) Find the mean and standard deviation of $X$, and interpret the mean.

<details>
<summary>Solution</summary>

$X \sim B(10, 0.7)$.

(a)

$$
P(X = 7) = \binom{10}{7}(0.7)^7(0.3)^3 = 120(0.0823543)(0.027) \approx 0.2668
$$

(`binompdf(10, 0.7, 7)`)

(b) "At least 8" is the complement of "at most 7":

$$
P(X \ge 8) = 1 - P(X \le 7) = 1 - \text{binomcdf}(10, 0.7, 7) \approx 0.3828
$$

(c)

$$
\mu_X = 10(0.7) = 7, \qquad \sigma_X = \sqrt{10(0.7)(0.3)} = \sqrt{2.1} \approx 1.449
$$

Interpretation: if she shot many sets of 10 free throws, she would make **7 per set on
average**. The number made typically varies from 7 by about 1.45.

</details>

## Problem 3: Defective Parts

A machine produces parts, 4% of which are defective. An inspector randomly selects
25 parts. Let $X$ = number of defective parts.

(a) Find the probability that **none** are defective.

(b) Find the probability that **at least one** is defective.

(c) Find the probability that **at most one** is defective.

<details>
<summary>Solution</summary>

$X \sim B(25, 0.04)$.

(a)

$$
P(X = 0) = (0.96)^{25} \approx 0.3604
$$

(b)

$$
P(X \ge 1) = 1 - P(X = 0) = 1 - 0.3604 = 0.6396
$$

(c)

$$
P(X \le 1) = P(X = 0) + P(X = 1) = 0.3604 + 25(0.04)(0.96)^{24} \approx 0.7358
$$

(`binomcdf(25, 0.04, 1)`)

</details>

## Problem 4: Normal Probabilities

Scores on a standardized test are approximately normal with mean $\mu = 500$ and standard
deviation $\sigma = 100$.

(a) What proportion of students score **above 650**?

(b) What proportion score **between 420 and 580**?

<details>
<summary>Solution</summary>

(a)

$$
z = \frac{650 - 500}{100} = 1.5, \qquad P(Z > 1.5) \approx 0.0668
$$

About **6.68%** score above 650.

(b)

$$
z_1 = \frac{420 - 500}{100} = -0.8, \qquad z_2 = \frac{580 - 500}{100} = 0.8
$$

$$
P(-0.8 < Z < 0.8) \approx 0.7881 - 0.2119 = 0.5763
$$

About **57.63%** score between 420 and 580.

</details>

## Problem 5: Finding a Cutoff (Inverse Normal)

Using the same test ($\mu = 500$, $\sigma = 100$), a scholarship goes to students in the
**top 10%**. What is the minimum score needed?

<details>
<summary>Solution</summary>

The top 10% means 90% of the area is to the left. Find $z$ with $P(Z < z) = 0.90$:

$$
z \approx 1.2816
$$

$$
x = \mu + z\sigma = 500 + 1.2816(100) \approx 628.2
$$

A student needs a score of about **628** (`invNorm(0.90, 500, 100)`).

</details>

## Problem 6: Finding an Unknown Standard Deviation

The time students spend on homework each week is approximately normal with mean
68 minutes. 95% of students spend less than 80 minutes. Find the standard deviation.

<details>
<summary>Solution</summary>

The 95th percentile has $z = \text{invNorm}(0.95) \approx 1.645$. Set up
$x = \mu + z\sigma$:

$$
80 = 68 + 1.645\,\sigma \quad\Longrightarrow\quad \sigma = \frac{12}{1.645} \approx 7.30 \text{ minutes}
$$

</details>

## Problem 7: Comparing with *z*-Scores

Maya scored 85 on a chemistry test (class mean 76, SD 6). Leo scored 90 on a history test
(class mean 82, SD 8). Relative to their own class, who did better?

<details>
<summary>Solution</summary>

$$
z_{\text{Maya}} = \frac{85 - 76}{6} = 1.5, \qquad z_{\text{Leo}} = \frac{90 - 82}{8} = 1.0
$$

**Maya** did better relatively: she scored 1.5 standard deviations above her class mean,
while Leo scored only 1.0 standard deviation above his.

</details>

## Problem 8: Two-Way Table — Sport Preference

A school surveyed 200 students about their favorite sport.

| | Basketball | Soccer | Swimming | **Total** |
|---|---:|---:|---:|---:|
| **Freshman** | 30 | 25 | 15 | 70 |
| **Sophomore** | 20 | 35 | 15 | 70 |
| **Junior** | 25 | 20 | 15 | 60 |
| **Total** | 75 | 80 | 45 | 200 |

A student is selected at random.

(a) Give the **marginal distribution** of grade level (as proportions).

(b) Find $P(\text{Soccer})$.

(c) Find $P(\text{Freshman and Basketball})$.

(d) Find $P(\text{Freshman or Swimming})$.

(e) Find $P(\text{Soccer} \mid \text{Sophomore})$.

(f) Find $P(\text{Sophomore} \mid \text{Soccer})$. Why is this different from (e)?

<details>
<summary>Solution</summary>

(a) Use the row totals divided by the grand total:

| Freshman | Sophomore | Junior |
|---:|---:|---:|
| $70/200 = 0.35$ | $70/200 = 0.35$ | $60/200 = 0.30$ |

(b) Marginal probability, from the column total:

$$
P(\text{Soccer}) = \frac{80}{200} = 0.40
$$

(c) Joint probability, from one cell:

$$
P(\text{Freshman and Basketball}) = \frac{30}{200} = 0.15
$$

(d) Use the addition rule (don't double-count the 15 freshman swimmers):

$$
P(\text{F or Sw}) = \frac{70}{200} + \frac{45}{200} - \frac{15}{200} = \frac{100}{200} = 0.50
$$

(e) Condition on Sophomore: restrict to the Sophomore **row**.

$$
P(\text{Soccer} \mid \text{Sophomore}) = \frac{35}{70} = 0.50
$$

(f) Condition on Soccer: restrict to the Soccer **column**.

$$
P(\text{Sophomore} \mid \text{Soccer}) = \frac{35}{80} = 0.4375
$$

The numerator is the same (35), but the "given" event changes the denominator:
70 sophomores in (e) versus 80 soccer fans in (f).

</details>

## Problem 9: Checking Independence

Use the table from Problem 8.

(a) Are the events "Junior" and "Swimming" independent?

(b) Are the events "Freshman" and "Swimming" independent?

<details>
<summary>Solution</summary>

(a)

$$
P(\text{Swimming}) = \frac{45}{200} = 0.225, \qquad
P(\text{Swimming} \mid \text{Junior}) = \frac{15}{60} = 0.25
$$

Since $0.25 \ne 0.225$, the events are **not independent**.

(b)

$$
P(\text{Swimming} \mid \text{Freshman}) = \frac{15}{70} \approx 0.214 \ne 0.225
$$

**Not independent** either. (Knowing a student's grade changes the probability that they
prefer swimming.)

</details>

## Problem 10: Building a Table from Percentages

At a large company, 60% of employees use an iPhone, and 40% own a pet. Phone choice and
pet ownership are **independent**. There are 500 employees.

(a) Complete the two-way table of counts.

| | Pet | No pet | **Total** |
|---|---:|---:|---:|
| **iPhone** | | | |
| **Other phone** | | | |
| **Total** | | | 500 |

(b) Find $P(\text{iPhone or Pet})$.

<details>
<summary>Solution</summary>

(a) Margins: iPhone $= 0.6(500) = 300$, Other $= 200$; Pet $= 0.4(500) = 200$,
No pet $= 300$. Independence means $P(\text{iPhone and Pet}) = P(\text{iPhone})P(\text{Pet})
= 0.6 \times 0.4 = 0.24$, so that cell is $0.24(500) = 120$. Fill the rest by subtraction:

| | Pet | No pet | **Total** |
|---|---:|---:|---:|
| **iPhone** | 120 | 180 | 300 |
| **Other phone** | 80 | 120 | 200 |
| **Total** | 200 | 300 | 500 |

(b)

$$
P(\text{iPhone or Pet}) = \frac{300 + 200 - 120}{500} = \frac{380}{500} = 0.76
$$

</details>

## Problem 11: Medical Test (Conditional Probability Reversed)

A disease affects 1% of a population. A screening test is positive for 95% of people who
have the disease, and is (falsely) positive for 8% of people who do not.

Imagine 10,000 people are tested.

(a) Build a two-way table (Disease / No disease vs. Test + / Test −).

(b) If a person tests positive, what is the probability they actually have the disease?

(c) If a person tests negative, what is the probability they are disease-free?

<details>
<summary>Solution</summary>

(a) Disease: $0.01(10{,}000) = 100$. Of these, $0.95(100) = 95$ test positive.
No disease: $9{,}900$. Of these, $0.08(9{,}900) = 792$ test positive.

| | Test + | Test − | **Total** |
|---|---:|---:|---:|
| **Disease** | 95 | 5 | 100 |
| **No disease** | 792 | 9,108 | 9,900 |
| **Total** | 887 | 9,113 | 10,000 |

(b) Restrict to the Test + column:

$$
P(\text{Disease} \mid +) = \frac{95}{887} \approx 0.1071
$$

Only about **10.7%** — most positives are false positives, because the disease is rare.

(c) Restrict to the Test − column:

$$
P(\text{No disease} \mid -) = \frac{9{,}108}{9{,}113} \approx 0.9995
$$

</details>

---

## Answer Key

| Problem | Answer |
|---|---|
| 1 | (a) yes (b) no — not independent (c) no — no fixed $n$ (d) yes |
| 2 | (a) 0.2668 (b) 0.3828 (c) $\mu = 7$, $\sigma \approx 1.449$ |
| 3 | (a) 0.3604 (b) 0.6396 (c) 0.7358 |
| 4 | (a) 0.0668 (b) 0.5763 |
| 5 | about 628 |
| 6 | $\sigma \approx 7.30$ min |
| 7 | Maya ($z = 1.5$ vs. $1.0$) |
| 8 | (a) 0.35, 0.35, 0.30 (b) 0.40 (c) 0.15 (d) 0.50 (e) 0.50 (f) 0.4375 |
| 9 | (a) not independent (b) not independent |
| 10 | (a) 120, 180, 80, 120 (b) 0.76 |
| 11 | (b) 0.1071 (c) 0.9995 |
