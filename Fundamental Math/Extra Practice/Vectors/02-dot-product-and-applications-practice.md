# Practice: Vectors B (Dot Product, Angles, Projections, Applications)
*Fundamental Math / Extra Practice / Vectors*

Practice the dot product and what it tells you: the angle between vectors, orthogonality, projections, and work. Finish with real-world vector problems.

## Rules

Let $\mathbf{u}=\langle u_1,u_2\rangle$ and $\mathbf{v}=\langle v_1,v_2\rangle$.

1. **Dot product:** $\mathbf{u}\cdot\mathbf{v}=u_1v_1+u_2v_2$. The result is a **number** (a scalar), not a vector.
2. **Properties:** $\mathbf{v}\cdot\mathbf{v}=\|\mathbf{v}\|^2$, $\ \mathbf{u}\cdot(\mathbf{v}+\mathbf{w})=\mathbf{u}\cdot\mathbf{v}+\mathbf{u}\cdot\mathbf{w}$, $\ (c\mathbf{u})\cdot\mathbf{v}=c(\mathbf{u}\cdot\mathbf{v})$.
3. **Angle between vectors** ($0^\circ\le\theta\le180^\circ$): $\cos\theta=\dfrac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{u}\|\,\|\mathbf{v}\|}$.
4. **Orthogonal** (perpendicular): $\mathbf{u}\cdot\mathbf{v}=0$. **Parallel:** $\mathbf{u}=k\mathbf{v}$ for some scalar $k$.
5. **Projection of $\mathbf{u}$ onto $\mathbf{v}$:** $\operatorname{proj}_{\mathbf{v}}\mathbf{u}=\left(\dfrac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{v}\|^2}\right)\mathbf{v}$. The **scalar component** of $\mathbf{u}$ along $\mathbf{v}$ is $\dfrac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{v}\|}$.
6. **Decomposition:** $\mathbf{u}=\mathbf{w}_1+\mathbf{w}_2$, where $\mathbf{w}_1=\operatorname{proj}_{\mathbf{v}}\mathbf{u}$ (parallel to $\mathbf{v}$) and $\mathbf{w}_2=\mathbf{u}-\mathbf{w}_1$ (orthogonal to $\mathbf{v}$).
7. **Work:** $W=\mathbf{F}\cdot\mathbf{d}=\|\mathbf{F}\|\,\|\mathbf{d}\|\cos\theta$.

## Part A: Compute the Dot Product (Questions 1–6)

**1.** $\langle2,5\rangle\cdot\langle4,-1\rangle$

<div style="height: 80px"></div>

**2.** $\langle-3,6\rangle\cdot\langle2,1\rangle$

<div style="height: 80px"></div>

**3.** $(3\mathbf{i}-4\mathbf{j})\cdot(-2\mathbf{i}-7\mathbf{j})$

<div style="height: 80px"></div>

For Questions 4–6, let $\mathbf{u}=\langle1,-2\rangle$, $\mathbf{v}=\langle3,4\rangle$, $\mathbf{w}=\langle-2,5\rangle$.

**4.** $\mathbf{u}\cdot(\mathbf{v}+\mathbf{w})$

<div style="height: 90px"></div>

**5.** $(2\mathbf{u})\cdot(3\mathbf{v})$

<div style="height: 90px"></div>

**6.** $\mathbf{v}\cdot\mathbf{v}$. How does it compare to $\|\mathbf{v}\|$?

<div style="height: 90px"></div>

## Part B: Angle Between Two Vectors (Questions 7–12)

Find the angle $\theta$ between the vectors. Give exact angles when possible; otherwise round to the nearest tenth of a degree.

**7.** $\langle1,0\rangle$ and $\langle1,1\rangle$

<div style="height: 110px"></div>

**8.** $\langle2,2\rangle$ and $\langle-3,3\rangle$

<div style="height: 110px"></div>

**9.** $\langle1,\sqrt3\rangle$ and $\langle-1,\sqrt3\rangle$

<div style="height: 110px"></div>

**10.** $\langle3,4\rangle$ and $\langle-4,-3\rangle$

<div style="height: 110px"></div>

**11.** $\langle2,-1\rangle$ and $\langle1,3\rangle$

<div style="height: 110px"></div>

**12.** $\langle5,1\rangle$ and $\langle-10,-2\rangle$

<div style="height: 110px"></div>

## Part C: Orthogonal, Parallel, or Neither (Questions 13–19)

For Questions 13–17, decide whether the vectors are **orthogonal**, **parallel**, or **neither**. Show your reasoning.

**13.** $\langle3,-6\rangle$ and $\langle-1,2\rangle$

<div style="height: 80px"></div>

**14.** $\langle4,6\rangle$ and $\langle-3,2\rangle$

<div style="height: 80px"></div>

**15.** $\langle2,5\rangle$ and $\langle5,2\rangle$

<div style="height: 80px"></div>

**16.** $6\mathbf{i}-8\mathbf{j}$ and $-9\mathbf{i}+12\mathbf{j}$

<div style="height: 80px"></div>

**17.** $\langle0,7\rangle$ and $\langle-4,0\rangle$

<div style="height: 80px"></div>

**18.** Find $k$ so that $\langle k,3\rangle$ is **orthogonal** to $\langle2,-4\rangle$.

<div style="height: 90px"></div>

**19.** Find $k$ so that $\langle k,3\rangle$ is **parallel** to $\langle2,-4\rangle$.

<div style="height: 90px"></div>

## Part D: Projections (Questions 20–25)

Find $\operatorname{proj}_{\mathbf{v}}\mathbf{u}$.

**20.** $\mathbf{u}=\langle3,4\rangle$, $\ \mathbf{v}=\langle1,0\rangle$

<div style="height: 100px"></div>

**21.** $\mathbf{u}=\langle4,2\rangle$, $\ \mathbf{v}=\langle3,4\rangle$

<div style="height: 100px"></div>

**22.** $\mathbf{u}=\langle-2,6\rangle$, $\ \mathbf{v}=\langle1,1\rangle$

<div style="height: 100px"></div>

**23.** $\mathbf{u}=\langle5,-1\rangle$, $\ \mathbf{v}=\langle2,-3\rangle$

<div style="height: 100px"></div>

**24.** Write $\mathbf{u}=\langle4,2\rangle$ as $\mathbf{w}_1+\mathbf{w}_2$, where $\mathbf{w}_1$ is parallel to $\mathbf{v}=\langle3,4\rangle$ and $\mathbf{w}_2$ is orthogonal to $\mathbf{v}$. Check that $\mathbf{w}_2\cdot\mathbf{v}=0$.

<div style="height: 140px"></div>

**25.** Find the scalar component of $\mathbf{u}=\langle6,8\rangle$ along $\mathbf{v}=\langle-3,4\rangle$.

<div style="height: 100px"></div>

## Part E: Applications (Questions 26–30)

Round to the nearest tenth unless told otherwise. Draw a sketch for each problem.

**26.** A constant force $\mathbf{F}=\langle5,3\rangle$ newtons moves an object in a straight line from $(0,0)$ to $(8,2)$, with distances in meters. How much work is done?

<div style="height: 140px"></div>

**27.** A child pulls a wagon $100$ ft along level ground with a force of $60$ lb on a handle held at $30^\circ$ above horizontal. How much work is done? Give an exact answer and a decimal.

<div style="height: 140px"></div>

**28.** A plane flies due north with an airspeed of $400$ mph. A wind blows due east at $50$ mph. Find the plane's ground speed and the angle its actual path makes east of due north.

<div style="height: 170px"></div>

**29.** A boat heads straight across a river at $8$ mph relative to the water. The current flows downstream at $3$ mph. Find the boat's actual speed and the angle its path makes with the straight-across direction.

<div style="height: 170px"></div>

**30.** A $3000$-lb car is parked on a hill that makes a $10^\circ$ angle with the horizontal. What force is needed to keep the car from rolling down the hill? *(Hint: find the component of the car's weight that points along the hill.)*

<div style="height: 170px"></div>

<div style="page-break-before: always"></div>

## Answers

<details>
<summary>Show answers</summary>

**Part A**

1. $8-5=3$
2. $-6+6=0$
3. $-6+28=22$
4. $\langle1,-2\rangle\cdot\langle1,9\rangle=1-18=-17$
5. $6(\mathbf{u}\cdot\mathbf{v})=6(3-8)=-30$
6. $9+16=25$; this equals $\|\mathbf{v}\|^2=5^2$

**Part B**

7. $\cos\theta=\dfrac{1}{1\cdot\sqrt2}$, so $\theta=45^\circ$
8. Dot product $=-6+6=0$, so $\theta=90^\circ$
9. $\cos\theta=\dfrac{-1+3}{2\cdot2}=\dfrac12$, so $\theta=60^\circ$
10. $\cos\theta=\dfrac{-24}{5\cdot5}=-0.96$, so $\theta\approx163.7^\circ$
11. $\cos\theta=\dfrac{-1}{\sqrt5\cdot\sqrt{10}}=\dfrac{-1}{\sqrt{50}}\approx-0.1414$, so $\theta\approx98.1^\circ$
12. $\cos\theta=\dfrac{-52}{\sqrt{26}\cdot2\sqrt{26}}=-1$, so $\theta=180^\circ$ (they point in opposite directions)

**Part C**

13. Parallel: $\langle3,-6\rangle=-3\langle-1,2\rangle$
14. Orthogonal: $-12+12=0$
15. Neither: dot product $=20\neq0$, and $\tfrac25\neq\tfrac52$
16. Parallel: $-9\mathbf{i}+12\mathbf{j}=-\tfrac32(6\mathbf{i}-8\mathbf{j})$
17. Orthogonal: $0+0=0$
18. $2k-12=0\Rightarrow k=6$
19. $\dfrac{k}{2}=\dfrac{3}{-4}\Rightarrow k=-\dfrac32$

**Part D**

20. $\dfrac{3}{1}\langle1,0\rangle=\langle3,0\rangle$
21. $\dfrac{20}{25}\langle3,4\rangle=\left\langle\dfrac{12}{5},\dfrac{16}{5}\right\rangle$
22. $\dfrac{4}{2}\langle1,1\rangle=\langle2,2\rangle$
23. $\dfrac{13}{13}\langle2,-3\rangle=\langle2,-3\rangle$
24. $\mathbf{w}_1=\left\langle\dfrac{12}{5},\dfrac{16}{5}\right\rangle$, $\ \mathbf{w}_2=\left\langle\dfrac{8}{5},-\dfrac{6}{5}\right\rangle$; check: $\dfrac{24}{5}-\dfrac{24}{5}=0$
25. $\dfrac{-18+32}{5}=\dfrac{14}{5}=2.8$

**Part E**

26. $\mathbf{d}=\langle8,2\rangle$; $W=40+6=46$ J
27. $W=60\cdot100\cos30^\circ=3000\sqrt3\approx5196.2$ ft·lb
28. Ground velocity $\langle50,400\rangle$; ground speed $\sqrt{162500}\approx403.1$ mph; angle $\tan^{-1}\!\left(\tfrac{50}{400}\right)\approx7.1^\circ$ east of north
29. Velocity $\langle3,8\rangle$ (across = $y$, downstream = $x$); speed $\sqrt{73}\approx8.5$ mph; angle $\tan^{-1}\!\left(\tfrac38\right)\approx20.6^\circ$ downstream from straight across
30. $3000\sin10^\circ\approx520.9$ lb

</details>
