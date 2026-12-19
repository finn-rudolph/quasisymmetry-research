# An infinitesimal test for a period argument at the mixed kernel

**X312 • CLAIM, exact internal test.** [Code](mixedcircle.py) and [output](mixedcircle.txt). This tests [14](../../lean-pressure/statements/BinormalMixedRigidity.md) on the closed axis used by its consumer. For **every** integer $n\ge2$ there is a choice of real constants at a circle and a nonconstant $n$th harmonic solving the **linearization of all rows through degree four**, including both fourth rows omitted by 14. Even $v=H_{04}>e^2/8$ is possible. The circle parameters can depend on $n$. The period conditions, primitives and infinitesimal position and frame closure are included. The [Cauchy construction](vcircle.md#5-realizing-the-constant-backgrounds) realizes the strict constant backgrounds as analytic rotational fillings. The nonconstant variations are formal disk data.

In particular, local algebraicity in the accepted proof cannot simply be traded for a nonsingular linear periodic problem at every circle. A nonlinear positive integral identity is still possible. The test does not disprove such an identity.

## Calculation

Use the L disk of [12](../../lean-pressure/statements/RankOneDisk.md) in the gauge $d_3=0$. Let $w>0$ denote the **base value** of $K=k^2$, put $I=w/2,\tau=s=0$, so $y=\tau-I=-w/2$. Write $N=n^2$, $\lambda=i n\sqrt w$. Give the first variations, here and below as coefficients of $\exp(\lambda l)$ with real parts understood, by
$$
 \delta K=w,\quad \delta y=w B,\quad
 \delta x=\lambda/2,\quad \delta s=(1+2B)\lambda/(Nw),\qquad x=D\log k .
$$
This satisfies tilt. Set the constant $f_2=f_3=0,\ H_{13}=H_{23}=0,\ P_1=0$. First solve the base equations for the Taylor coefficients of $H$, keeping $v,H_{32},e,P,A_1$ free. Columns with index zero can always solve for the pure strength coefficients by the nonzero pivots $-1/2,-4,-5$ on $a_3,H_{40},H_{50}$ in the equations prescribing the derivatives of $f_2,f_3,f_4$. The other nontrivial constant equations have pivots $6w,2w,20/w,12/w,12w$ on $H_{31},H_{22},H_{05},H_{14},H_{41}$. For example $H_{22}=-6v/w^2+e(1-P)/4$. At frequency $\lambda$, every prescription for $Df_j$ gives the unique harmonic by division by $\lambda$.

Now solve in the following order.

1. The energy row $R_{21}$ gives $B=(Nw/4-e/2)/(Nw^2+e)$. Choose $e=-Nw^2/2$. From $R_{32}$, with coefficient $-24/w$ on $v$, obtain
$$
 v-e^2/8=Nw^3[2+(5-N)w-w^2]/96 .
$$
2. The $R_{31}$ equation divided by $\lambda$ has pivot $-2(N^2w^3+New^2+3e^2)/(Nw(Nw^2+e))$ on $P$. It is nonzero for the chosen $e$ and every $w>0$.
3. Divide the first and third of $R_{43},R_{42},R_{41}$ by $\lambda$. All three are real linear equations in $(A_1,H_{32})$. The first two have minor $ew^3(2w+1)/(Nw^2+e)$. The augmented determinant $D$ after steps 1 and 2 has denominator $2(w+4)$ and its first term at zero is $(6-3N)w^3$. At $w=1/(N-2)$ the value is
$$
 \frac{N(51h^4+926h^3+4580h^2+8489h+4976)}
 {2(N-2)^8(4N-7)},\qquad h=N-4.
$$
The script prints the full polynomial and checks both evaluations. By continuity there is an interior positive root. The bracket in step 1 is positive throughout this interval, by concavity and the endpoint values $2,(N^2-N-3)/(N-2)^2$. All divisions are valid, so the remaining equations have a real solution. With these coefficients the polynomial $H$ itself has a strict minimum by completing the square and solving $H_x=0$ near zero.

One can also keep the circle fixed at $w=1$ for $n=2$. Release $e$ in step 1. The determinant now has a root between $-14/11$ and $-19/15$, with every pivot nonzero. Here $v-e^2/8=-(12e^2+50e+44)/96>0$ throughout the interval. At $e=-2$ one gets $B=1,\ v=7/12,\ P=-3/5$. This simpler point passes the rows of 14 to first order, but the omitted $R_{41}$ excludes it. The nearby algebraic choice passes the additional equation too.

**Closure.** Along the original centered circle write the infinitesimal frame change as cross product by a vector $U$. Varying the Frenet equations gives $DU=\delta\tau\,T+\delta k\,\mathbf L$. This has zero mean for $n\ge2$, since $T$ has frequency one and $\mathbf L$ is constant. The position change over one period is $\int U\times T\,dl=-\int (DU)\times\gamma\,dl=0$, using that $T\times\gamma$ is constant and $\mathbf L\times\gamma$ has frequency one. These checks require no assumption on a shifted endpoint time.

From the repository root run

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/mixedcircle.py
~~~

The source rows use [X157's recurrence](../X157/disk.py). This checks all coefficients over rational functions, with no numerical choice of the real root.

## A second harmonic detects the failure

For both families just constructed, **none** of these single-mode perturbations lifts to second order in its amplitude. Indeed the obstruction now only uses rows of degrees two and three. Take a nonzero complex coefficient for frequency $n$ and absorb it into $t$, a multiple of $\exp(\lambda l)$, so $D t=\lambda t$. At frequency $2n$ a real deformation has the same equations as a complex one using the positive frequency alone. Its negative frequency cannot enter this particular coefficient. Include arbitrary second-order corrections $u,v_2$ there,
$$
 K=w(1+t+u t^2),\qquad y=w(-1/2+B t+v_2 t^2),\quad
 s=\frac{\lambda}{Nw}\left((1+2B)t+
                   \frac{u+2v_2-1-2B}{2}t^2\right).
$$
Only the indicated frequency in each order is displayed. The formula for $s$ comes from tilt. Constant changes including a change in the period at first order affect other frequencies only.

[The quadratic test](mixedquadratic.py) starts afresh from the degree-three recurrence. Solve $Df_2$ in these two frequencies and the base rows as above. The $2n$ coefficients of $R_{21},R_{32},R_{31}$ are linear in $(u,v_2)$, after dividing the first and third by $\lambda$. The augmented determinant must vanish. At $w=1,N=4$ its numerator in $e$ has degree eight, coprime to the degree-seven numerator of $D$. It is also nonzero at $e=-2$. In the family $e=-Nw^2/2$ the two numerators after stripping powers of $w$ have degrees eight and six in $w$. The resultant in $N$ has degree 28 and rational roots only $0,-203/36$. This excludes all the stated $N$. [Exact output](mixedquadratic.txt). [A further test using cubic terms](lperiod.md) proves periodic rigidity near every unit circle in case L. Other radii in the varying-frequency family here still concern only the specified perturbations.

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/mixedquadratic.py
~~~
