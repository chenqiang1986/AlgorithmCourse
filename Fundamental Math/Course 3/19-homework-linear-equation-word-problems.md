# Homework: Word Problems with Linear Equations and Lines
*Fundamental Math / Course 3*

This homework turns everything we have learned about lines into real situations:
[Lesson 8](./08-single-variable-linear-equations.md) (solving linear equations),
[Lesson 10](./10-two-variable-linear-equations.md) (two-variable systems),
[Lesson 12](./12-line-equations-on-the-xy-plane.md) (slope and intercepts), and
[Lesson 14](./14-intersections-of-two-lines-on-the-xy-plane.md) (intersections).

For every problem:

1. **Name the variables** and say what each one means, with units.
2. **Write the equation(s).** A constant rate is a slope; a starting amount is an
   intercept.
3. **Solve**, then **answer the question in words**, with units.
4. **Check** your answer against the story.

Try each problem before opening its solution.

## Part A: Rate and Starting Value

### Problem 1

A water tank already holds $120$ liters. A pump adds $15$ liters per minute. The tank
holds $480$ liters when full.

(a) Write an equation for the volume $V$ (in liters) after $t$ minutes.

(b) How much water is in the tank after $10$ minutes?

(c) How long does it take to fill the tank?

<details><summary>Solution</summary>

(a) The rate $15$ is the slope and the starting amount $120$ is the intercept:
$\boxed{V=15t+120}$.

(b) $V=15(10)+120=270$. The tank holds $\boxed{270\text{ liters}}$.

(c) Set $V=480$:

$$15t+120=480\quad\Longrightarrow\quad 15t=360\quad\Longrightarrow\quad t=24.$$

The tank is full after $\boxed{24\text{ minutes}}$.

</details>

### Problem 2

A plumber charges a $\$65$ visit fee plus $\$48$ per hour of work.

(a) Write an equation for the total bill $C$ for $h$ hours of work.

(b) What is the bill for $2.5$ hours of work?

(c) A customer's bill is $\$209$. How many hours did the plumber work?

<details><summary>Solution</summary>

(a) $\boxed{C=48h+65}$.

(b) $C=48(2.5)+65=120+65=\boxed{\$185}$.

(c) $48h+65=209$, so $48h=144$ and $\boxed{h=3\text{ hours}}$.

</details>

### Problem 3

A phone starts fully charged at $100\%$. While playing videos, the battery drops by $8\%$
every hour.

(a) Write an equation for the battery level $B$ (in percent) after $t$ hours.

(b) When does the battery reach $20\%$?

(c) Find the $t$-intercept of the line. What does it mean in this situation?

<details><summary>Solution</summary>

(a) The battery goes **down**, so the slope is negative: $\boxed{B=-8t+100}$.

(b) $-8t+100=20$, so $-8t=-80$ and $\boxed{t=10\text{ hours}}$.

(c) Set $B=0$: $-8t+100=0$, so $t=12.5$. The $t$-intercept is $\boxed{(12.5,\,0)}$. It
means the battery is completely empty after $12.5$ hours of videos.

</details>

### Problem 4

Water freezes at $0^\circ$C, which is $32^\circ$F. Water boils at $100^\circ$C, which is
$212^\circ$F. The Fahrenheit temperature $F$ is a linear function of the Celsius
temperature $C$.

(a) Write an equation for $F$ in terms of $C$.

(b) Convert $25^\circ$C to Fahrenheit.

(c) At what temperature do the Celsius and Fahrenheit readings show the same number?

<details><summary>Solution</summary>

(a) Use the points $(0,32)$ and $(100,212)$:

$$m=\frac{212-32}{100-0}=\frac{180}{100}=\frac95.$$

The intercept is $32$, so $\boxed{F=\frac95C+32}$.

(b) $F=\frac95(25)+32=45+32=\boxed{77^\circ\text{F}}$.

(c) Set $F=C$:

$$C=\frac95C+32\quad\Longrightarrow\quad -\frac45C=32\quad\Longrightarrow\quad C=-40.$$

The readings match at $\boxed{-40^\circ}$ (both $-40^\circ$C and $-40^\circ$F).

</details>

## Part B: Building a Model from Two Data Points

### Problem 5

A car rental company charges a fixed fee plus a daily rate. A $3$-day rental costs
$\$155$, and a $7$-day rental costs $\$295$.

(a) Find the daily rate and the fixed fee.

(b) Write an equation for the cost $C$ of a $d$-day rental.

(c) How much does a $10$-day rental cost?

<details><summary>Solution</summary>

(a) Use the points $(3,155)$ and $(7,295)$:

$$m=\frac{295-155}{7-3}=\frac{140}{4}=35.$$

The daily rate is $\boxed{\$35}$. Then $155=35(3)+b$, so $b=155-105=50$. The fixed fee is
$\boxed{\$50}$.

(b) $\boxed{C=35d+50}$.

(c) $C=35(10)+50=\boxed{\$400}$.

</details>

### Problem 6

A spring stretches evenly as weight is added. With a $2$ kg mass hanging from it, the
spring is $18$ cm long. With a $5$ kg mass, it is $24$ cm long.

(a) Write an equation for the length $L$ (in cm) with a mass of $m$ kg.

(b) How long is the spring with no mass attached?

(c) What mass makes the spring $30$ cm long?

<details><summary>Solution</summary>

(a) Use the points $(2,18)$ and $(5,24)$:

$$\text{slope}=\frac{24-18}{5-2}=\frac63=2.$$

Then $L-18=2(m-2)$, so $\boxed{L=2m+14}$.

(b) At $m=0$, $L=14$. The unstretched spring is $\boxed{14\text{ cm}}$ long.

(c) $2m+14=30$, so $2m=16$ and $\boxed{m=8\text{ kg}}$.

</details>

### Problem 7

A hiker walks down a mountain at a steady rate. After $1$ hour she is at an elevation of
$2850$ m. After $4$ hours she is at $1950$ m.

(a) Write an equation for her elevation $E$ (in meters) after $t$ hours.

(b) At what elevation did she start?

(c) Base camp is at $1200$ m. How long does it take her to reach it?

<details><summary>Solution</summary>

(a) Use the points $(1,2850)$ and $(4,1950)$:

$$m=\frac{1950-2850}{4-1}=\frac{-900}{3}=-300.$$

Then $E-2850=-300(t-1)$, so $\boxed{E=-300t+3150}$.

(b) At $t=0$, $E=3150$. She started at $\boxed{3150\text{ m}}$.

(c) $-300t+3150=1200$, so $-300t=-1950$ and $\boxed{t=6.5\text{ hours}}$.

</details>

### Problem 8

A school club sells tickets to a show. The table shows the club's profit $P$ (in
dollars) for different numbers of tickets $x$ sold.

| Tickets sold $x$ | $50$ | $150$ | $200$ |
|:---:|:---:|:---:|:---:|
| Profit $P$ | $-300$ | $300$ | $600$ |

(a) Show that the data fit a line, and write its equation.

(b) What do the slope and the $P$-intercept mean?

(c) How many tickets must the club sell to **break even** (profit $\$0$)?

(d) How many tickets must it sell to make a $\$900$ profit?

<details><summary>Solution</summary>

(a) Slope from the first two points: $\dfrac{300-(-300)}{150-50}=\dfrac{600}{100}=6$.
Slope from the last two points: $\dfrac{600-300}{200-150}=\dfrac{300}{50}=6$. The slopes
match, so the points lie on one line.

$P-300=6(x-150)$ gives $\boxed{P=6x-600}$.

(b) The slope $6$ means each ticket adds $\$6$ of profit. The intercept $-600$ means that
with no tickets sold, the club loses $\$600$: its costs for the show.

(c) $6x-600=0$, so $\boxed{x=100\text{ tickets}}$.

(d) $6x-600=900$, so $6x=1500$ and $\boxed{x=250\text{ tickets}}$.

</details>

## Part C: Comparing Two Lines

### Problem 9

Maya has $\$45$ and saves $\$12$ each week. Leo has $\$150$ and spends $\$9$ each week.

(a) Write an equation for each person's money $M$ after $w$ weeks.

(b) After how many weeks do they have the same amount? How much is it?

(c) Who has more money after $8$ weeks?

<details><summary>Solution</summary>

(a) $\boxed{\text{Maya: }M=12w+45}$ and $\boxed{\text{Leo: }M=-9w+150}$.

(b) Set them equal:

$$12w+45=-9w+150\quad\Longrightarrow\quad 21w=105\quad\Longrightarrow\quad w=5.$$

Then $M=12(5)+45=105$. They each have $\boxed{\$105\text{ after }5\text{ weeks}}$.

(c) Maya: $12(8)+45=141$. Leo: $-9(8)+150=78$. $\boxed{\text{Maya}}$ has more. (After
week $5$, Maya's line is above Leo's.)

</details>

### Problem 10

A truck leaves a warehouse driving at $60$ km/h. One hour later, a car leaves the same
warehouse on the same road, driving at $80$ km/h.

(a) Let $t$ be the number of hours since the **truck** left. Write equations for the
distance $d$ (in km) of the truck and of the car from the warehouse.

(b) When does the car catch up to the truck, and how far from the warehouse?

<details><summary>Solution</summary>

(a) Truck: $\boxed{d=60t}$. The car has driven for only $t-1$ hours, so
$d=80(t-1)$, or $\boxed{d=80t-80}$ (for $t\ge1$).

(b) Set them equal:

$$60t=80t-80\quad\Longrightarrow\quad 80=20t\quad\Longrightarrow\quad t=4.$$

Then $d=60(4)=240$. The car catches up $\boxed{4\text{ hours after the truck left, }240\text{ km}}$
from the warehouse.

Check: the car has driven $3$ hours, and $80(3)=240$.

</details>

### Problem 11

Tank A holds $500$ liters and drains at $20$ liters per minute. At the same moment, Tank
B holds $200$ liters and fills at $30$ liters per minute.

(a) Write an equation for each tank's volume $V$ after $t$ minutes.

(b) When do the tanks hold the same amount of water? How much is in each?

(c) On the same graph, which line is steeper? Explain what that means.

<details><summary>Solution</summary>

(a) $\boxed{\text{A: }V=-20t+500}$ and $\boxed{\text{B: }V=30t+200}$.

(b) $-20t+500=30t+200$, so $300=50t$ and $t=6$. Then $V=30(6)+200=380$. Both hold
$\boxed{380\text{ liters after }6\text{ minutes}}$.

(c) Tank B's line is steeper, because $|30|>|-20|$. Tank B's volume changes faster than
Tank A's: it gains $30$ L each minute, while Tank A loses only $20$ L.

</details>

## Part D: Two Unknowns, Two Equations

For each problem, define two variables, write a system of two equations, and solve it.

### Problem 12

Adult tickets to a school play cost $\$8$ and student tickets cost $\$5$. The school sold
$220$ tickets for a total of $\$1460$. How many of each kind were sold?

<details><summary>Solution</summary>

Let $a$ be the number of adult tickets and $s$ the number of student tickets.

$$\begin{cases}a+s=220\\ 8a+5s=1460\end{cases}$$

From the first equation, $s=220-a$. Substitute:

$$8a+5(220-a)=1460\quad\Longrightarrow\quad 3a+1100=1460\quad\Longrightarrow\quad a=120.$$

Then $s=220-120=100$. The school sold $\boxed{120\text{ adult and }100\text{ student tickets}}$.

Check: $8(120)+5(100)=960+500=1460$.

</details>

### Problem 13

A jar contains only dimes and quarters. There are $30$ coins worth $\$4.80$ in total. How
many of each coin are there?

<details><summary>Solution</summary>

Let $d$ be the number of dimes and $q$ the number of quarters. Work in cents:

$$\begin{cases}d+q=30\\ 10d+25q=480\end{cases}$$

Substitute $d=30-q$:

$$10(30-q)+25q=480\quad\Longrightarrow\quad 300+15q=480\quad\Longrightarrow\quad q=12.$$

Then $d=18$. There are $\boxed{18\text{ dimes and }12\text{ quarters}}$.

Check: $18(10)+12(25)=180+300=480$ cents.

</details>

### Problem 14

A chemist has a $20\%$ acid solution and a $50\%$ acid solution. How many liters of each
should she mix to make $60$ liters of a $30\%$ acid solution?

<details><summary>Solution</summary>

Let $x$ be the liters of $20\%$ solution and $y$ the liters of $50\%$ solution. Track
the total volume and the amount of pure acid:

$$\begin{cases}x+y=60\\ 0.2x+0.5y=0.3(60)=18\end{cases}$$

Substitute $x=60-y$:

$$0.2(60-y)+0.5y=18\quad\Longrightarrow\quad 12+0.3y=18\quad\Longrightarrow\quad y=20.$$

Then $x=40$. Mix $\boxed{40\text{ L of the }20\%\text{ solution and }20\text{ L of the }50\%\text{ solution}}$.

Check: $0.2(40)+0.5(20)=8+10=18$ L of acid in $60$ L, which is $30\%$.

</details>

### Problem 15

A boat travels $36$ km downstream in $2$ hours. The return trip upstream takes $3$
hours. Find the speed of the boat in still water and the speed of the current.

<details><summary>Solution</summary>

Let $b$ be the boat's speed in still water and $c$ the current's speed, both in km/h.
Downstream the current helps; upstream it slows the boat:

$$\text{downstream: } b+c=\frac{36}{2}=18,\qquad \text{upstream: } b-c=\frac{36}{3}=12.$$

Add the equations: $2b=30$, so $b=15$. Then $c=18-15=3$.

The boat goes $\boxed{15\text{ km/h}}$ in still water, and the current is
$\boxed{3\text{ km/h}}$.

</details>
