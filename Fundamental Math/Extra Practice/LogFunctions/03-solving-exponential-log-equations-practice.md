# Practice: Solving Exponential and Logarithmic Equations
*Fundamental Math / Extra Practice / LogFunctions*

Use the definition and properties from Sets A and B to solve equations where the unknown sits in an exponent or inside a logarithm.

## Strategies

Throughout, $b>0$, $b\neq1$.

1. **Same base:** if you can write both sides as powers of one base, set the exponents equal: $b^M=b^N \iff M=N$.
2. **Take a log of both sides:** if the bases don't match, isolate the power, then take $\log$ or $\ln$: $a^x=c \Rightarrow x=\dfrac{\ln c}{\ln a}=\log_a c$.
3. **Rewrite in exponential form:** $\log_b M=k \iff M=b^k$.
4. **Combine, then rewrite:** use the product/quotient/power rules to get a single log on each side; $\log_b M=\log_b N \iff M=N$.
5. **Substitution:** if the equation is quadratic in $b^x$ or in $\log_b x$, let $u=b^x$ (or $t=\log_b x$), solve the quadratic, then go back.

**Always check:** in a log equation every log input must be **positive** in the original equation. In a substitution with $u=b^x$, $u$ must also be **positive**. Reject any answer that fails.

Unless told otherwise, give an **exact** answer and, when it isn't a whole number or simple fraction, a decimal rounded to **3 decimal places**.

## Part A: Exponential Equations, Same Base (Questions 1–8)

Rewrite both sides with a common base, then solve.

**1.** $2^{x+1}=32$

<div style="height: 100px"></div>

**2.** $3^{2x-1}=27$

<div style="height: 100px"></div>

**3.** $5^{x}=\dfrac{1}{125}$

<div style="height: 100px"></div>

**4.** $4^{x}=8$

<div style="height: 100px"></div>

**5.** $9^{x+2}=27^{x}$

<div style="height: 100px"></div>

**6.** $\left(\dfrac{1}{2}\right)^{x-3}=16$

<div style="height: 100px"></div>

**7.** $2^{x^2-3x}=\dfrac{1}{4}$

<div style="height: 120px"></div>

**8.** $25^{x}\cdot5^{x-1}=125$

<div style="height: 120px"></div>

## Part B: Exponential Equations, Different Bases (Questions 9–16)

Isolate the power, then take a log of both sides.

**9.** $3^{x}=10$

<div style="height: 110px"></div>

**10.** $5\cdot2^{x}=40$

<div style="height: 110px"></div>

**11.** $e^{2x}=7$

<div style="height: 110px"></div>

**12.** $2^{x+1}=7$

<div style="height: 110px"></div>

**13.** $4e^{x}-3=9$

<div style="height: 110px"></div>

**14.** $10^{x/2}=50$

<div style="height: 110px"></div>

**15.** $3^{x}=2^{x+1}$

<div style="height: 140px"></div>

**16.** $5^{2x-1}=3^{x}$

<div style="height: 140px"></div>

## Part C: Logarithmic Equations, One Log (Questions 17–22)

Rewrite in exponential form, then solve. Check your answer.

**17.** $\log_5(2x+1)=2$

<div style="height: 100px"></div>

**18.** $\log(x-4)=2$

<div style="height: 100px"></div>

**19.** $3\ln x+1=7$

<div style="height: 100px"></div>

**20.** $\log_2(x^2-1)=3$

<div style="height: 110px"></div>

**21.** $\log_x 27=\dfrac{3}{2}$

<div style="height: 110px"></div>

**22.** $\log_3(\log_2 x)=1$

<div style="height: 110px"></div>

## Part D: Logarithmic Equations, Several Logs (Questions 23–29)

Combine the logs first. Watch for **extraneous** solutions.

**23.** $\log_3 x+\log_3(x+6)=3$

<div style="height: 140px"></div>

**24.** $\log_2(x+1)-\log_2(x-1)=2$

<div style="height: 140px"></div>

**25.** $\log(2x+3)=\log x+\log 5$

<div style="height: 140px"></div>

**26.** $2\log_5 x=\log_5(x+6)$

<div style="height: 140px"></div>

**27.** $\log_6(x+3)+\log_6(x-2)=1$

<div style="height: 140px"></div>

**28.** $\ln(x+2)+\ln(x-1)=\ln(4x-2)$

<div style="height: 140px"></div>

**29.** $\log_2 x+\log_4 x+\log_8 x=11$

<div style="height: 140px"></div>

## Part E: Quadratic-Type Equations (Questions 30–35)

Use a substitution to turn the equation into a quadratic.

**30.** $4^{x}-6\cdot2^{x}+8=0$

<div style="height: 140px"></div>

**31.** $9^{x}-3^{x+1}-54=0$

<div style="height: 140px"></div>

**32.** $e^{2x}-5e^{x}+6=0$

<div style="height: 140px"></div>

**33.** $2^{x}+2^{2-x}=5$

<div style="height: 140px"></div>

**34.** $(\log_2 x)^2-3\log_2 x-4=0$

<div style="height: 140px"></div>

**35.** $(\ln x)^2=\ln x^2$

<div style="height: 140px"></div>

## Part F: Applications (Questions 36–39)

Set up an equation, then solve it.

**36.** A bacteria culture starts with $500$ cells and doubles every $3$ hours, so $P(t)=500\cdot2^{t/3}$. After how many hours will there be $16{,}000$ cells?

<div style="height: 140px"></div>

**37.** You invest $\$2000$ at $5\%$ interest compounded once a year, so $A(t)=2000(1.05)^{t}$. How many years until the account reaches $\$3000$?

<div style="height: 140px"></div>

**38.** Money in an account compounded continuously grows by $A=Pe^{rt}$. At $r=4\%$ per year, how long does it take the money to double?

<div style="height: 140px"></div>

**39.** A radioactive sample of $80$ g has a half-life of $10$ years, so $M(t)=80\left(\dfrac{1}{2}\right)^{t/10}$. When will only $5$ g remain?

<div style="height: 140px"></div>

<div style="page-break-before: always"></div>

## Answers

**Part A**

1. $2^{x+1}=2^5\Rightarrow x+1=5\Rightarrow x=4$
2. $3^{2x-1}=3^3\Rightarrow 2x-1=3\Rightarrow x=2$
3. $5^x=5^{-3}\Rightarrow x=-3$
4. $2^{2x}=2^3\Rightarrow x=\dfrac{3}{2}$
5. $3^{2x+4}=3^{3x}\Rightarrow 2x+4=3x\Rightarrow x=4$
6. $2^{-(x-3)}=2^4\Rightarrow -x+3=4\Rightarrow x=-1$
7. $x^2-3x=-2\Rightarrow x^2-3x+2=0\Rightarrow(x-1)(x-2)=0\Rightarrow x=1$ or $x=2$
8. $5^{2x}\cdot5^{x-1}=5^{3x-1}=5^3\Rightarrow 3x-1=3\Rightarrow x=\dfrac{4}{3}$

**Part B**

9. $x=\log_3 10=\dfrac{1}{\log 3}\approx2.096$
10. $2^x=8\Rightarrow x=3$ (no logs needed once you isolate the power)
11. $2x=\ln7\Rightarrow x=\dfrac{\ln 7}{2}\approx0.973$
12. $x+1=\log_2 7\Rightarrow x=\dfrac{\ln7}{\ln2}-1\approx1.807$
13. $e^x=3\Rightarrow x=\ln3\approx1.099$
14. $\dfrac{x}{2}=\log50\Rightarrow x=2\log50\approx3.398$
15. $x\ln3=(x+1)\ln2\Rightarrow x(\ln3-\ln2)=\ln2\Rightarrow x=\dfrac{\ln2}{\ln\frac32}\approx1.710$
16. $(2x-1)\ln5=x\ln3\Rightarrow x(2\ln5-\ln3)=\ln5\Rightarrow x=\dfrac{\ln5}{\ln\frac{25}{3}}\approx0.759$

**Part C**

17. $2x+1=5^2=25\Rightarrow x=12$
18. $x-4=10^2=100\Rightarrow x=104$
19. $\ln x=2\Rightarrow x=e^2\approx7.389$
20. $x^2-1=2^3=8\Rightarrow x^2=9\Rightarrow x=\pm3$. Both work, since $x^2-1=8>0$ for either one.
21. $x^{3/2}=27\Rightarrow x=27^{2/3}=9$
22. $\log_2 x=3^1=3\Rightarrow x=2^3=8$

**Part D**

23. $\log_3[x(x+6)]=3\Rightarrow x^2+6x-27=0\Rightarrow(x+9)(x-3)=0$. Reject $x=-9$; $\ x=3$.
24. $\log_2\dfrac{x+1}{x-1}=2\Rightarrow x+1=4(x-1)\Rightarrow x=\dfrac{5}{3}$ (check: $x-1=\frac23>0$ ✓)
25. $\log(2x+3)=\log(5x)\Rightarrow 2x+3=5x\Rightarrow x=1$
26. $\log_5 x^2=\log_5(x+6)\Rightarrow x^2-x-6=0\Rightarrow(x-3)(x+2)=0$. Reject $x=-2$ ($\log_5 x$ is undefined); $\ x=3$.
27. $\log_6[(x+3)(x-2)]=1\Rightarrow x^2+x-6=6\Rightarrow(x+4)(x-3)=0$. Reject $x=-4$; $\ x=3$.
28. $(x+2)(x-1)=4x-2\Rightarrow x^2-3x=0\Rightarrow x=0$ or $x=3$. Reject $x=0$ ($\ln(x-1)=\ln(-1)$ is undefined); $\ x=3$.
29. $\log_4 x=\dfrac12\log_2 x$, $\ \log_8 x=\dfrac13\log_2 x$, so $\dfrac{11}{6}\log_2 x=11\Rightarrow\log_2 x=6\Rightarrow x=64$

**Part E**

30. Let $u=2^x$: $u^2-6u+8=0\Rightarrow u=2$ or $u=4\Rightarrow x=1$ or $x=2$
31. Let $u=3^x$: $u^2-3u-54=0\Rightarrow(u-9)(u+6)=0$. Reject $u=-6$ (since $3^x>0$); $\ 3^x=9\Rightarrow x=2$
32. Let $u=e^x$: $u^2-5u+6=0\Rightarrow u=2$ or $u=3\Rightarrow x=\ln2\approx0.693$ or $x=\ln3\approx1.099$
33. Let $u=2^x$: $u+\dfrac{4}{u}=5\Rightarrow u^2-5u+4=0\Rightarrow u=1$ or $u=4\Rightarrow x=0$ or $x=2$
34. Let $t=\log_2 x$: $t^2-3t-4=0\Rightarrow t=4$ or $t=-1\Rightarrow x=16$ or $x=\dfrac12$
35. $(\ln x)^2=2\ln x\Rightarrow\ln x(\ln x-2)=0\Rightarrow\ln x=0$ or $\ln x=2\Rightarrow x=1$ or $x=e^2\approx7.389$

**Part F**

36. $500\cdot2^{t/3}=16000\Rightarrow2^{t/3}=32=2^5\Rightarrow t=15$ hours
37. $(1.05)^t=1.5\Rightarrow t=\dfrac{\ln1.5}{\ln1.05}\approx8.310$ years (so the balance first passes $\$3000$ after the 9th year)
38. $e^{0.04t}=2\Rightarrow t=\dfrac{\ln2}{0.04}\approx17.329$ years
39. $\left(\dfrac12\right)^{t/10}=\dfrac{5}{80}=\dfrac{1}{16}=\left(\dfrac12\right)^4\Rightarrow t=40$ years

