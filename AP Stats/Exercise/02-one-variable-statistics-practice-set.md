# Practice Set: One-Variable Statistics
*AP Statistics / Exercise*

This practice set covers **summary statistics for one quantitative variable**: mean,
standard deviation, median, quartiles ($Q_1$, $Q_3$), IQR, outliers, and how these
measures respond to changes in the data. Try each problem yourself first, then expand
the solution to check your work.

## Formula Reference

For a sample $x_1, x_2, \ldots, x_n$:

$$
\begin{aligned}
\bar{x} &= \frac{\sum x_i}{n} \\
s &= \sqrt{\frac{\sum (x_i - \bar{x})^2}{n - 1}}
\end{aligned}
$$

**Median:** sort the data. If $n$ is odd, it is the middle value; if $n$ is even, it is the
average of the two middle values.

**Quartiles (AP / TI-84 method):** $Q_1$ is the median of the lower half and $Q_3$ is the
median of the upper half. When $n$ is odd, **leave the overall median out** of both halves.

$$
\text{IQR} = Q_3 - Q_1
$$

**1.5 × IQR outlier rule:** a value is an outlier if it is below $Q_1 - 1.5\,\text{IQR}$ or
above $Q_3 + 1.5\,\text{IQR}$.

**Five-number summary:** Min, $Q_1$, Median, $Q_3$, Max.

**Resistant vs. non-resistant:** the median and IQR are *resistant* to outliers; the mean,
standard deviation, and range are *not*.

---

## Problem 1: Mean and Median

The numbers of text messages 11 students sent in one hour are:

$$
15,\ 9,\ 20,\ 15,\ 18,\ 11,\ 24,\ 15,\ 21,\ 13,\ 12
$$

(a) Find the mean.

(b) Find the median.

<details>
<summary>Solution</summary>

Sorted: $9, 11, 12, 13, 15, 15, 15, 18, 20, 21, 24$ ($n = 11$).

(a)

$$
\bar{x} = \frac{173}{11} \approx 15.73 \text{ messages}
$$

(b) The middle (6th) value: **median = 15** messages.

</details>

## Problem 2: Quartiles and IQR (Odd *n*)

Use the data from Problem 1.

(a) Find $Q_1$ and $Q_3$.

(b) Find the IQR and give the five-number summary.

<details>
<summary>Solution</summary>

The median (6th value, 15) is excluded from both halves.

- Lower half: $9, 11, 12, 13, 15$ → $Q_1 = 12$
- Upper half: $15, 18, 20, 21, 24$ → $Q_3 = 20$

(b)

$$
\text{IQR} = 20 - 12 = 8
$$

Five-number summary: **9, 12, 15, 20, 24**.

</details>

## Problem 3: Standard Deviation by Hand

Find the sample standard deviation of: $3, 5, 6, 8, 13$.

<details>
<summary>Solution</summary>

$$
\bar{x} = \frac{35}{5} = 7
$$

| $x_i$ | $x_i - \bar{x}$ | $(x_i - \bar{x})^2$ |
|---:|---:|---:|
| 3 | −4 | 16 |
| 5 | −2 | 4 |
| 6 | −1 | 1 |
| 8 | 1 | 1 |
| 13 | 6 | 36 |
| | **sum = 0** | **sum = 58** |

$$
s^2 = \frac{58}{5 - 1} = 14.5, \qquad s = \sqrt{14.5} \approx 3.81
$$

Interpretation: the values typically differ from the mean of 7 by about 3.81.

Note: the deviations always sum to 0 — a good check on your arithmetic.

</details>

## Problem 4: Quartiles and Outliers (Even *n*)

Test scores for 14 students:

$$
41,\ 71,\ 75,\ 78,\ 80,\ 81,\ 83,\ 85,\ 86,\ 88,\ 90,\ 92,\ 95,\ 98
$$

(a) Find the median, $Q_1$, $Q_3$, and IQR.

(b) Use the $1.5 \times \text{IQR}$ rule to identify any outliers.

<details>
<summary>Solution</summary>

(a) $n = 14$ is even, so the median is the average of the 7th and 8th values:

$$
\text{Median} = \frac{83 + 85}{2} = 84
$$

- Lower half (first 7): $41, 71, 75, 78, 80, 81, 83$ → $Q_1 = 78$
- Upper half (last 7): $85, 86, 88, 90, 92, 95, 98$ → $Q_3 = 90$

$$
\text{IQR} = 90 - 78 = 12
$$

(b) Fences:

$$
\begin{aligned}
\text{Lower} &= 78 - 1.5(12) = 60 \\
\text{Upper} &= 90 + 1.5(12) = 108
\end{aligned}
$$

**41** is below 60, so it is an outlier. No value is above 108.

</details>

## Problem 5: Effect of Removing an Outlier

For the 14 scores in Problem 4, $\bar{x} \approx 81.64$ and $s \approx 13.93$.

Suppose the outlier 41 is removed. Without full calculation, predict whether each of the
following increases, decreases, or stays about the same: mean, median, standard deviation,
IQR. Then check: the new mean is $84.77$ and new $s$ is $7.87$; find the new median.

<details>
<summary>Solution</summary>

- **Mean:** increases (a very low value is removed) — $81.64 \to 84.77$.
- **Standard deviation:** decreases a lot (the farthest point from the center is removed) —
  $13.93 \to 7.87$.
- **Median:** increases only slightly. With 13 values, the median is the 7th value: **85**
  (was 84).
- **IQR:** changes only slightly (new $Q_1 = 79$, $Q_3 = 91$, IQR $= 12$).

Lesson: the mean and SD are **not resistant**; the median and IQR **are resistant**.

</details>

## Problem 6: Statistics from a Frequency Table

25 students reported how many siblings they have.

| Siblings | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| **Frequency** | 5 | 9 | 7 | 3 | 1 |

Find the mean, standard deviation, median, $Q_1$, $Q_3$, and IQR.

<details>
<summary>Solution</summary>

**Mean:**

$$
\bar{x} = \frac{0(5) + 1(9) + 2(7) + 3(3) + 4(1)}{25} = \frac{36}{25} = 1.44
$$

**Standard deviation** (weight each squared deviation by its frequency):

$$
\sum f(x - \bar{x})^2 = 5(1.44)^2 + 9(0.44)^2 + 7(0.56)^2 + 3(1.56)^2 + 1(2.56)^2 = 28.16
$$

$$
s = \sqrt{\frac{28.16}{24}} \approx 1.08
$$

**Median:** $n = 25$, so the median is the 13th value. Cumulative counts: 0 → 5,
1 → 14. The 13th value is **1**.

**Quartiles:** the lower half is values 1–12 and the upper half is values 14–25.

- $Q_1$ = average of the 6th and 7th values $= (1 + 1)/2 = 1$
- $Q_3$ = average of the 19th and 20th values $= (2 + 2)/2 = 2$ (cumulative: 2 → 21)

$$
\text{IQR} = 2 - 1 = 1
$$

</details>

## Problem 7: Linear Transformations

Daily high temperatures in a city for one month have, in degrees Celsius:
mean $20$, standard deviation $4$, median $19$, $Q_1 = 17$, $Q_3 = 23$.

Convert to Fahrenheit using $F = 1.8C + 32$. Find the new mean, standard deviation,
median, and IQR.

<details>
<summary>Solution</summary>

**Adding** a constant shifts measures of center and position but **not** spread.
**Multiplying** by a constant scales both center and spread.

$$
\begin{aligned}
\text{Mean}_F &= 1.8(20) + 32 = 68^\circ\text{F} \\
\text{Median}_F &= 1.8(19) + 32 = 66.2^\circ\text{F} \\
s_F &= 1.8(4) = 7.2^\circ\text{F} \quad (\text{the } +32 \text{ has no effect}) \\
\text{IQR}_F &= 1.8(23 - 17) = 1.8(6) = 10.8^\circ\text{F}
\end{aligned}
$$

</details>

## Problem 8: Conceptual — Choosing Measures

A realtor reports home prices in a neighborhood. Most homes sell for \$300k–\$450k, but
two mansions sold for over \$3 million.

(a) Which will be larger, the mean or the median? Why?

(b) Which measures of center and spread should the realtor report?

(c) Can the standard deviation ever be negative? When is it 0?

<details>
<summary>Solution</summary>

(a) The **mean** will be larger. The distribution is skewed right, and the mean is pulled
toward the long tail by the mansions; the median is not.

(b) Report the **median and IQR**, because they are resistant to the extreme values.

(c) No — $s$ is a square root of a sum of squares, so $s \ge 0$. It equals 0 only when
**all values are identical** (no variability).

</details>

---

## Answer Key

| Problem | Answer |
|---|---|
| 1 | (a) $\bar{x} \approx 15.73$ (b) median = 15 |
| 2 | $Q_1 = 12$, $Q_3 = 20$, IQR = 8; five-number summary 9, 12, 15, 20, 24 |
| 3 | $\bar{x} = 7$, $s \approx 3.81$ |
| 4 | median 84, $Q_1 = 78$, $Q_3 = 90$, IQR = 12; 41 is an outlier |
| 5 | mean ↑, SD ↓ a lot, median 84 → 85, IQR stays 12 |
| 6 | $\bar{x} = 1.44$, $s \approx 1.08$, median 1, $Q_1 = 1$, $Q_3 = 2$, IQR = 1 |
| 7 | mean 68, SD 7.2, median 66.2, IQR 10.8 (°F) |
| 8 | (a) mean (b) median & IQR (c) never negative; 0 when all values equal |
