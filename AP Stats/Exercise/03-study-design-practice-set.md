# Practice Set: Collecting Data — Sampling and Experimental Design
*AP Stats / Exercise*

This practice set covers **how data are produced**: sampling methods, sources of bias,
observational studies versus experiments, confounding, and the principles of
experimental design. These ideas make up AP Statistics Unit 3 ("Collecting Data").
For each problem, try to answer it yourself first, then expand the solution to check
your work. On the AP exam, answers to these questions are graded on **communication**:
always answer *in context* (name the actual people, plants or treatments in the
problem), not just with a vocabulary word.

## Concept Reference

**Populations and samples**

- **Population:** the entire group we want information about.
- **Sample:** the part of the population we actually collect data from.
- **Census:** collecting data from *every* member of the population.
- **Parameter** describes a population; **statistic** describes a sample.

**Sampling methods**

| Method | How it works |
|--------|--------------|
| Simple random sample (SRS) | Every group of $n$ individuals has the same chance of being chosen. |
| Stratified random sample | Split the population into **strata** of *similar* individuals, then take an SRS from **each** stratum. |
| Cluster sample | Split the population into **clusters** (usually by location), randomly choose some clusters, and include **everyone** in the chosen clusters. |
| Systematic random sample | Randomly choose a starting point from the first $k$ individuals, then take every $k$-th individual. |
| Convenience sample | Choose the individuals who are easiest to reach. *(Not random; usually biased.)* |
| Voluntary response sample | People choose themselves, e.g. by responding to an open invitation. *(Not random; usually biased.)* |

A quick way to tell strata from clusters: **strata are similar within, different between;
clusters are mixed within, similar between.** You sample *some from every* stratum, but
*all from some* clusters.

**Sources of bias** (a *biased* method systematically over- or underestimates the value
it is trying to estimate):

- **Undercoverage:** some part of the population has less chance (or no chance) of being
  in the sample.
- **Nonresponse:** an individual chosen for the sample can't be contacted or refuses to
  take part.
- **Response bias:** answers are systematically inaccurate, for example because of
  wording of the question, interviewer effect, or a sensitive topic.
- **Voluntary response / convenience** samples, as in the table above.

A **larger sample does not fix bias**: it reduces *variability*, not bias.

**Observational study vs. experiment**

- **Observational study:** observe individuals and measure variables, but do **not**
  impose any treatment.
- **Experiment:** deliberately **impose** treatments on individuals in order to measure
  their responses.
- **Confounding:** two variables are *confounded* when their effects on the response
  can't be told apart. A **confounding variable** is related to the explanatory variable
  *and* has an effect on the response.

**Experiment vocabulary**

- **Experimental units** (called **subjects** when they are people): the individuals
  that receive treatments.
- **Factor:** an explanatory variable that is manipulated; its values are **levels**.
- **Treatment:** a specific condition applied to the units (one combination of levels).
- **Control group:** used to give a baseline for comparison; it may get a **placebo**
  (a fake treatment) or an existing standard treatment.
- **Single-blind:** either the subjects *or* the people who interact with them and
  measure the response don't know which treatment a subject got.
  **Double-blind:** *neither* of them knows.

**Four principles of experimental design**

1. **Comparison:** use a design that compares two or more treatments.
2. **Random assignment:** use chance to assign units to treatments, so that treatment
   groups are roughly equal in every other variable before treatments are applied.
3. **Control:** keep other variables the same for all groups.
4. **Replication:** use enough units in each group that differences in responses can be
   told apart from chance variation.

**Designs**

- **Completely randomized design:** units are assigned to treatments completely at
  random.
- **Randomized block design:** first form **blocks** of units that are similar in a way
  expected to affect the response, then randomly assign treatments *within each block*.
- **Matched pairs design:** a block design with blocks of size 2: either pairs of
  similar units, or each unit gets both treatments in a random order.

**Scope of inference**

|  | Random assignment | No random assignment |
|--|--|--|
| **Random sample** | Can generalize to the population **and** conclude cause-and-effect | Can generalize to the population; **cannot** conclude cause-and-effect |
| **No random sample** | Can conclude cause-and-effect **only for units like those studied**; cannot generalize | Can neither generalize nor conclude cause-and-effect |

In short: **random sampling → generalize; random assignment → causation.**

---

## Problem 1: Population, Sample, Parameter, Statistic

A school principal wants to know the average number of hours per week that the school's
1,800 students spend on homework. She randomly selects 120 students and finds that they
average 7.4 hours per week.

Identify the population, the sample, the parameter of interest, and the statistic.

<details>
<summary>Solution</summary>

- **Population:** all 1,800 students at the school.
- **Sample:** the 120 randomly selected students.
- **Parameter:** the mean number of homework hours per week for **all 1,800** students
  (unknown).
- **Statistic:** the mean for the **120 sampled** students, $\bar{x} = 7.4$ hours.

A good test: if the number comes from data the principal actually collected, it is a
statistic. The parameter is what she *wants* to know but can't see directly.

</details>

## Problem 2: Name the Sampling Method

A university wants to survey its students about the dining halls. Name the sampling
method used in each plan.

a. Get a list of all 12,000 students, give each a number, and use a random number
   generator to choose 300 distinct numbers.
b. Randomly choose 10 of the 60 residence-hall floors and survey every student who lives
   on those floors.
c. Separate the students by year (first-year, sophomore, junior, senior) and randomly
   choose 75 students from each year.
d. Stand outside the busiest dining hall at lunch and survey the first 300 students who
   walk by.
e. From the alphabetical list of students, randomly choose one of the first 40 names,
   then take every 40th name after it.
f. Post a link to the survey on the student website and use all the responses received.

<details>
<summary>Solution</summary>

a. **Simple random sample (SRS).** Every set of 300 students is equally likely.

b. **Cluster sample.** The floors are clusters; some clusters are chosen at random and
   *everyone* in them is surveyed.

c. **Stratified random sample.** The years are strata; an SRS is taken from *every*
   stratum.

d. **Convenience sample.** Students are chosen because they are easy to reach. This is
   biased: students at the busiest dining hall at lunchtime probably like the dining
   halls more than students who seldom use them.

e. **Systematic random sample**, with $k = 12{,}000 / 300 = 40$.

f. **Voluntary response sample.** Students choose themselves, and people with strong
   (often negative) opinions are most likely to respond.

</details>

## Problem 3: Stratified or Cluster?

A city wants to estimate the average household income. The city is divided into 40
neighborhoods. Within any one neighborhood, incomes tend to be quite similar, but incomes
vary a lot from one neighborhood to the next.

A city planner suggests a **cluster sample** of neighborhoods. Explain why a **stratified
random sample** using neighborhoods as strata would be the better choice here.

<details>
<summary>Solution</summary>

Stratifying works best when the strata are **similar within and different between**,
which is exactly how income behaves across these neighborhoods.

- With a **stratified** sample, the sample includes households from **every**
  neighborhood, so low-, middle- and high-income areas are all represented. Because each
  stratum is fairly uniform, a small SRS from each gives a precise estimate for that
  neighborhood, and the overall estimate has **less variability** than an SRS of the
  same size.
- With a **cluster** sample, only a few neighborhoods are chosen. If the randomly chosen
  neighborhoods happen to be mostly wealthy (or mostly poor), the estimate will be far
  off. Clusters should be *mixed within* (each one like a small version of the
  population), and these neighborhoods are not.

Cluster sampling would be more **convenient** (fewer locations to visit), but stratified
sampling gives a more **precise** estimate here.

</details>

## Problem 4: Carrying Out an SRS

A teacher has 28 students and wants to choose 5 of them, using a simple random sample, to
present their projects first. Describe how to select the sample using a random number
generator.

<details>
<summary>Solution</summary>

1. **Label:** give each student a distinct number from 1 to 28 (for example, in the order
   of the class roster).
2. **Randomize:** use a random number generator to produce integers from 1 to 28.
3. **Select:** choose the students whose numbers come up, **ignoring repeats**, until 5
   different students are chosen.

All three steps matter on the AP exam: what is labelled, the range of numbers, and how
repeats are handled. Another valid answer: write the 28 names on identical slips, mix
them well in a hat, and draw 5 slips without replacement.

</details>

## Problem 5: Identify the Bias

Identify the most likely source of bias in each situation, and say whether it probably
makes the estimate **too high** or **too low**.

a. A survey on internet use is carried out by calling landline phone numbers chosen at
   random.
b. A magazine mails a long questionnaire on work hours to a random sample of 2,000
   subscribers; only 310 send it back.
c. An interviewer asks a random sample of students, "Have you ever cheated on a test?"
d. A survey asks, "Do you agree that the city should stop wasting money on a new
   stadium?"

<details>
<summary>Solution</summary>

a. **Undercoverage.** People without a landline (more often younger people, who tend to
   use the internet more) can't be chosen. The estimate of internet use is probably
   **too low**.

b. **Nonresponse.** 85% of the sample did not respond. People who work very long hours
   may be too busy to fill in a long questionnaire, so the estimate of work hours is
   probably **too low**. (The sample *was* random, so this is not voluntary response.)

c. **Response bias.** Asked face to face about a sensitive behavior, students will tend
   to say "no" even when the truth is "yes", so the proportion who have cheated is
   probably estimated **too low**.

d. **Response bias from question wording.** The phrase "stop wasting money" pushes people
   toward agreeing, so the proportion who oppose the stadium is probably estimated
   **too high**.

</details>

## Problem 6: A Bigger Sample Isn't a Better Sample

A TV news show asks viewers to text "YES" or "NO" to the question "Should the voting age
be lowered to 16?" They receive 48,000 texts, and 71% say YES. The host claims, "With
nearly 50,000 responses, this result must be very accurate."

Explain why the host is wrong.

<details>
<summary>Solution</summary>

This is a **voluntary response sample**. The people who text in are the people who watch
this show and feel strongly enough to respond, so they are not representative of the
population of all voters (or all adults).

A large sample size reduces **variability** (random sampling error), but it does
**nothing to reduce bias**. A biased method with 48,000 responses is still biased; it just
gives a precise estimate of the wrong value. A well-designed SRS of about 1,000 people
would give a more trustworthy estimate.

</details>

## Problem 7: Observational Study or Experiment?

For each study, say whether it is an **observational study** or an **experiment**, and
explain why.

a. Researchers review the medical records of 5,000 adults and compare the heart-disease
   rates of those who take a daily vitamin and those who don't.
b. Researchers randomly assign 200 volunteers to take either a daily vitamin or a placebo
   for 5 years, and then compare their heart-disease rates.
c. A biologist counts the number of bird species in 30 forest plots and records whether
   each plot has been logged in the last 20 years.
d. A teacher lets her students choose either a paper textbook or an e-book, then compares
   the test scores of the two groups.

<details>
<summary>Solution</summary>

a. **Observational study.** The researchers only look at records; the subjects themselves
   chose whether to take vitamins.

b. **Experiment.** The researchers **imposed** a treatment (vitamin or placebo) on each
   subject.

c. **Observational study.** The biologist records conditions that already exist; she did
   not log any plots herself.

d. **Observational study.** Even though the teacher is running a class, she did **not**
   assign the treatment: the students chose it. This is the common trap: "comparing two
   groups" does not make a study an experiment. An experiment requires the researcher to
   **impose** the treatment.

</details>

## Problem 8: Explaining Confounding

An observational study finds that students who eat breakfast every day have higher GPAs
than students who don't. A news story concludes, "Eating breakfast raises your grades."

a. Identify a possible confounding variable, and explain *how* it could produce this
   association.
b. Explain why the study cannot show that eating breakfast causes higher grades.

<details>
<summary>Solution</summary>

a. One possible confounding variable is **how organized or structured the student's home
   life is** (or the amount of sleep, or family involvement). Students in households with
   regular routines are **more likely to eat breakfast every day**, and those same
   routines (regular bedtimes, help with homework, consistent study time) **also tend to
   lead to higher GPAs**. So the higher GPAs could be caused by the routines, not the
   breakfast.

   A complete answer links the confounding variable to **both** the explanatory variable
   (eating breakfast) **and** the response (GPA). Just naming a variable earns little
   credit.

b. Because the students **chose** whether to eat breakfast, the breakfast eaters and
   non-eaters may differ in many other ways, and the effect of breakfast is confounded
   with the effects of those differences. Only a well-designed experiment with **random
   assignment** can show cause and effect.

</details>

## Problem 9: Experiment Vocabulary

A plant scientist wants to know how the **amount of fertilizer** (none, low, high) and the
**amount of water** (daily, every other day) affect the height of tomato plants. She has
60 tomato plants in identical pots, and grows them in the same greenhouse. After 6 weeks
she measures each plant's height.

Identify the experimental units, the factor(s) and their levels, the number of
treatments, and the response variable.

<details>
<summary>Solution</summary>

- **Experimental units:** the 60 tomato plants.
- **Factors:** amount of fertilizer (3 levels: none, low, high) and watering schedule
  (2 levels: daily, every other day).
- **Treatments:** every combination of levels: $3 \times 2 = 6$ treatments
  (none/daily, none/every other day, low/daily, …, high/every other day).
- **Response variable:** plant height after 6 weeks.

With 60 plants and 6 treatments, a completely randomized design would put 10 plants in
each treatment group.

</details>

## Problem 10: The Four Principles

For the tomato experiment in Problem 9, explain how the scientist can use each of the
four principles of experimental design: **comparison, random assignment, control,** and
**replication**.

<details>
<summary>Solution</summary>

- **Comparison:** she compares **six** treatment groups, including the "no fertilizer"
  plants as a baseline, rather than only testing one treatment.
- **Random assignment:** she numbers the plants 1–60 and uses a random number generator to
  assign 10 plants to each treatment. This tends to balance out differences between
  plants (such as seed quality or initial size) across the groups.
- **Control:** she keeps other variables **the same** for all plants: same pot size, same
  soil, same greenhouse, same temperature and light, same tomato variety, measured on the
  same day in the same way. This removes their effect as a source of differences between
  groups.
- **Replication:** she uses **10 plants per treatment**, not 1, so that a difference in
  average height between groups can be told apart from the natural plant-to-plant
  variation.

</details>

## Problem 11: Placebos and Blinding

A drug company tests a new pill for reducing headache pain. 300 volunteers with frequent
headaches are randomly assigned to receive the new pill or a placebo pill that looks
identical. Each subject rates their pain one hour after taking the pill, and a nurse
records the ratings.

a. Why is a placebo used instead of giving the control group nothing?
b. What would it mean for this experiment to be **double-blind**, and why does it matter?

<details>
<summary>Solution</summary>

a. Because of the **placebo effect**: people often feel better simply because they
   *believe* they are being treated. If the control group got nothing, any improvement in
   the treatment group could be due to the belief, not the drug. With a placebo, both
   groups expect to be treated, so a difference between groups can be attributed to the
   drug itself.

b. **Double-blind** means that **neither the subjects nor the nurse** who interacts with
   them and records the pain ratings knows who received the real pill.

   - If **subjects** knew, those on the real drug might report less pain because they
     expect to feel better.
   - If the **nurse** knew, she might (even unconsciously) treat the groups differently,
     or interpret and record their answers differently.

   Blinding both groups prevents these expectations from biasing the results.

</details>

## Problem 12: Completely Randomized vs. Randomized Block

A coach wants to test whether a new sprint-training program improves 100-meter times
more than the current program. She has 40 runners: 24 are experienced varsity runners and
16 are first-year runners. Experience is strongly related to sprint times.

a. Describe a **completely randomized design** for this experiment.
b. Describe a **randomized block design** for this experiment.
c. Explain why the block design is better here.

<details>
<summary>Solution</summary>

a. **Completely randomized:** number the 40 runners 1–40. Use a random number generator
   to choose 20 distinct numbers; those runners use the new program and the other 20 use
   the current program. After 8 weeks, compare the mean improvement in 100-m times of the
   two groups.

b. **Randomized block:** form two **blocks** by experience: varsity (24) and first-year
   (16). **Within the varsity block**, randomly assign 12 runners to the new program and
   12 to the current one. **Within the first-year block**, randomly assign 8 to each
   program. After 8 weeks, compare improvement between the programs **within each block**,
   then combine the results.

c. Experience affects sprint improvement, so it is a source of variability in the
   response. In a completely randomized design, chance might put more varsity runners in
   one group, and even if it doesn't, the experience differences add "noise" that makes
   the effect of the program harder to see. Blocking makes the comparison between
   **similar runners**, which removes the variability due to experience and makes it
   easier to detect a real difference between programs.

A key point: **blocking is to experiments what stratifying is to sampling.** Both group
similar individuals together to reduce variability.

</details>

## Problem 13: Matched Pairs

A researcher wants to compare two brands of running shoes for wear. She can recruit 30
runners. She considers two designs:

- **Design A:** randomly assign 15 runners to Brand X and 15 to Brand Y; after 3 months,
  compare the tread wear.
- **Design B:** each runner wears one shoe of each brand, with a coin flip deciding which
  foot gets Brand X; after 3 months, compare the tread wear of the two shoes for each
  runner.

Which design is better, and why? What is the purpose of the coin flip in Design B?

<details>
<summary>Solution</summary>

**Design B (matched pairs)** is better. Runners differ a lot in how far they run, their
weight, their stride, and the surfaces they run on, all of which affect tread wear. In
Design A these differences between people add a lot of variability, so a real difference
between brands could be hidden. In Design B, each runner is compared with **themselves**,
so all of those runner-to-runner differences cancel out. We analyze the **difference** in
wear (X minus Y) for each runner.

The **coin flip** is the random assignment within each pair. Most people push off harder
with one foot (usually the dominant one). If Brand X were always worn on the right foot,
the effect of brand would be **confounded** with the effect of foot. Randomizing the foot
for each runner balances this out.

</details>

## Problem 14: Scope of Inference

For each study, state (i) whether the results can be **generalized** to a larger
population, and (ii) whether a **cause-and-effect** conclusion can be made.

a. A random sample of 500 adults from a city is surveyed. Those who exercise regularly
   report less stress than those who don't.
b. 80 volunteers from a college psychology class are randomly assigned to study with
   music or in silence; the silent group scores significantly higher on a memory test.
c. A random sample of 200 employees from a large company is taken, and each of them is
   randomly assigned to a standing desk or a regular desk for a month. The standing-desk
   group reports significantly less back pain.
d. A blogger asks readers to report how much coffee they drink and how well they sleep.
   Readers who drink more coffee report worse sleep.

<details>
<summary>Solution</summary>

a. (i) **Yes**, generalize to adults in that city (random sample).
   (ii) **No** cause and effect: this is an observational study, so stress and exercise
   may be confounded with other variables (for example, free time or income).

b. (i) **No**, the subjects are volunteers from one class, not a random sample, so results
   only apply to students like these.
   (ii) **Yes**, music **causes** lower memory scores **for subjects like these**, because
   treatments were randomly assigned.

c. (i) **Yes**, generalize to all employees of the company (random sample).
   (ii) **Yes**, cause and effect (random assignment). This is the strongest possible
   design.

d. (i) **No**, it is a voluntary response sample.
   (ii) **No**, it is an observational study, and coffee drinking could be confounded with
   variables like stress or work schedule.

</details>

## Problem 15: Sample Survey vs. Experiment Randomness (Conceptual)

A student writes: "In an experiment, we randomly assign treatments so that our results
can be generalized to the whole population." Explain what is wrong with this statement,
and correct it.

<details>
<summary>Solution</summary>

The student has mixed up the two kinds of randomness:

- **Random sampling** (choosing *who is in the study* at random) is what lets us
  **generalize** the results to the population the sample came from.
- **Random assignment** (using chance to decide *which treatment each unit gets*) creates
  groups that are roughly equal in all other variables, so that the only systematic
  difference between groups is the treatment. That is what allows a
  **cause-and-effect** conclusion.

Corrected statement: "In an experiment, we randomly assign treatments so that we can
conclude that differences in the response were *caused* by the treatments. To generalize
the results to a population, the units must also be a *random sample* from that
population."

</details>

## Problem 16: Design an Experiment (Free-Response Style)

A company makes a new hand cream and claims it reduces skin dryness more than its
current hand cream. It has 50 volunteers with dry skin. Dryness is measured on a
0–10 scale by a dermatologist after 2 weeks.

a. Describe a design for this experiment that would let the company make a fair
   comparison of the two creams.
b. One manager suggests having each volunteer use the new cream on one hand and the
   current cream on the other. Name this design and give one advantage of it.

<details>
<summary>Solution</summary>

a. **A completely randomized design:**
   - Put the 50 volunteers' names on identical slips, mix them in a container, and draw
     25. Those 25 use the **new cream**; the other 25 use the **current cream**.
     (Random assignment.)
   - Put both creams in **identical unlabeled containers**, so that neither the
     volunteers nor the dermatologist who rates dryness knows which cream each volunteer
     uses (**double-blind**).
   - Give all volunteers the same instructions: same amount, twice a day, for 2 weeks.
     (Control.)
   - After 2 weeks, the dermatologist measures dryness, and we compare the mean dryness
     score of the two groups. (Comparison, with 25 volunteers per group for
     replication.)

b. This is a **matched pairs design**, in which each volunteer receives both treatments.
   Which hand gets the new cream should be decided **at random** (for example, by a coin
   flip) for each volunteer, so that the effect of cream is not confounded with right or
   left hand (people use their dominant hand more, which can affect dryness).

   **Advantage:** each person is compared with themselves, so differences between people
   (skin type, age, climate, how much they wash their hands) are removed. This reduces
   variability and makes it easier to detect a difference between the creams.

</details>

---

## Answer Key

| # | Answer |
|---|--------|
| 1 | Population: all 1,800 students; sample: 120 students; parameter: mean hours of all students; statistic: $\bar{x} = 7.4$ |
| 2 | a. SRS; b. cluster; c. stratified; d. convenience; e. systematic; f. voluntary response |
| 3 | Neighborhoods are similar within and different between, so stratify: every neighborhood is represented and variability is lower |
| 4 | Label 1–28, generate random integers 1–28, ignore repeats until 5 distinct students are chosen |
| 5 | a. undercoverage (too low); b. nonresponse (too low); c. response bias (too low); d. wording (oppose too high) |
| 6 | Voluntary response is biased; a larger sample reduces variability, not bias |
| 7 | a. observational; b. experiment; c. observational; d. observational (students chose) |
| 8 | e.g. home routine affects both eating breakfast and GPA; no random assignment, so no causation |
| 9 | Units: 60 plants; factors: fertilizer (3 levels), water (2 levels); 6 treatments; response: height |
| 10 | Compare 6 groups; randomly assign 10 plants per treatment; keep pots, soil, light the same; 10 plants per group |
| 11 | a. placebo effect; b. neither subjects nor nurse know the treatment, prevents bias from expectations |
| 12 | Block by experience, randomize within blocks; reduces variability due to experience |
| 13 | Design B (matched pairs) removes runner-to-runner variability; coin flip avoids confounding with foot |
| 14 | a. generalize, no cause; b. no generalize, cause; c. both; d. neither |
| 15 | Random sampling → generalize; random assignment → cause-and-effect |
| 16 | a. randomly assign 25/25, double-blind, same instructions, compare means; b. matched pairs, removes person-to-person variability |
