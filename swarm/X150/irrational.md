# Irrational limiting design pitch with a separate interior crossing

**CLAIM.** There is an exact small-bend exclusion at almost every limiting design pitch in the following detuned family. Here even a zero of the axis matching scalar could not remove the obstruction. The proof treats a new issue in the cylinder estimate, namely an exterior crossing extremely close to the disk on which the strength is prescribed. The linear estimate below also applies to arbitrary trace data of existing smooth solutions, with no QS hypothesis.

Use the units and stress function of [matching.md](matching.md). Fix a closed interval $I=[c_1,c_2]\subset(0,a_0)$ with $c_1<c_2$, where $a_0$ is the zero-shear stress root. For every sufficiently small **fixed** $\eta>0$ consider
\[
 b=1+\eta(c^2-r^2),\qquad f=(1+r^2 b^2)^{-1},\qquad
 E(a)=0,\quad c\in I .                                          \tag{81}
\]
The simple stress solve gives $a=a(c)=a_0+O(\eta)$, $a'=O(\eta)$, and $c<a$ throughout. Write $b_a=b(a)$. Then $b_a'=2\eta(c-aa')>0$, where these derivatives are in $c$.

For **almost every** $c\in I$ the a priori estimate (60) of [estimate.md](estimate.md) holds on the inner disk of this reference, with finite constants and loss of derivatives allowed to depend on the reference. Moreover no sequence of exact equilibria with this limit can satisfy the assumptions of [finite.md §5](finite.md) with the visible fundamental (67). The actual profiles can vary at any fixed positive power rate as in (75). This includes almost every *irrational* limiting design pitch in the interval, by strict monotonicity and the derivative bound. In physical cells the transform of the reference is $b_a/\delta$, the fundamental has phase $\theta_B-2t_B$ and the phase frequency in physical marking is $(b_a-2)/\delta$. In this family $b=1$ is crossed strictly inside the disk however small the fixed shear.

## 1. Modes requiring a new estimate

Use (61),(62) of estimate.md with $k=-n/j$. All pressure and shear conditions of (59) except $b(a)=1$ hold uniformly at the references. Fix $\eta$ small depending on $I$. The large-$|k|$, $j=0$, and large-$j$ interior-crossing and above-center cases of that estimate are unchanged. In particular an interior crossing of a high mode can be arbitrarily close to the endpoint. Its regular singular estimate applies to the available part of the interval on both sides, without using any trace if the endpoint itself is in that interval.

At bounded $|k|$, below the threshold $C_0/\sqrt\eta$ of estimate.md §4, all $k\ne1$ satisfy $j|b-k|\ge1/2$ by the gap from 1, at sufficiently small $\eta$. This gives the strictly positive $r^2$ comparison for $j$ large independently of $\eta$, as in [generic.md §3](generic.md), and the remaining fixed noncrossing responses persist by continuity from zero shear. The first bend uses center normalization. For $k=1$ the crossing is strictly inside the disk and the finite-mode proof in estimate.md works without using the trace. For any higher finite range of $j$ needed below, the only potentially missing check will be for $k<b_a$.

The issue at high $j$ with $k<b_a$ is that $j(b_a-k)$ can be very small. Put
\[
          t=t_k(c)=\sqrt{c^2+(1-k)/\eta},\qquad
          x=j(1-r/t),\qquad x_a=j(1-a/t)>0 .
\]
Here $t$ is just the exterior crossing radius in this proof. For $x_a\ge R$ the same argument as (65) applies throughout the disk. Indeed $\lambda=\eta(t^2-r^2)$, so $j\lambda\ge\eta R t^2$ there. Take $R$ a sufficiently large fixed multiple of $1/\sqrt\eta$. In that case (64), the maximum bound and the local derivative estimate go through. It remains to bound the trace response in
\[
                            0<x_a<R .                           \tag{82}
\]
We may restrict to $j$ arbitrarily large beyond a fixed threshold, treating finitely many additional modes at the end. In (82), $t$ is in a fixed compact positive interval, $k=b_a+O(1/j)$ is close to 1, and
\[
         0<C^{-1} j\le x_a'(c)=j(ac/t^3-a'/t)\le C j .
                                                                    \tag{83}
\]
Each such window for $c$ is an interval since the derivative is strictly positive wherever the value is in $[0,R]$. Bounds below are uniform for (82) with $\eta$ fixed.

## 2. Regular data at an interior cut

Let $s=r/t$, $s_0=1-R/j$ and consider the real regular homogeneous solution $y$ on $0\le s\le s_0$ normalized by $y(s_0)=1$. It exists by positivity there from (64). Write $P=F/t$, $V=t V_j$ for the coefficients of $-(P y_s)_s+V y=0$. On this interval
\[
    P\asymp s\lambda^2,\qquad V\asymp j^2\lambda^2/s,\qquad
    |\partial_c P|\le C P,\quad |\partial_c V|\le C V ,
\]
where the derivatives keep $s,k,j$ fixed. In fact $\lambda=\eta t^2(1-s^2)$, so its relative derivative is bounded. In (62) the other coefficients satisfy the same upper bounds after differentiation used to prove (64), since $t,t^{-1},t_c$ are bounded and $p_c'$ is a fixed smooth multiple of $\eta r^3$ in these variables. This proves the derivative bounds by the leading positive lower bound.

Integration gives
\[
       H=P(s_0)y_s(s_0)=\int_0^{s_0}(P y_s^2+V y^2)\,ds .
\]
The integral is minimal among functions with this value 1 at $s_0$ and the same regularity at zero, by the equation and positivity. Use the trial $(s/s_0)^j$. Since $|\lambda|\le C[(1-s/s_0)+R/j]$, the trial integral is bounded by a constant times
\[
        j^2\int_0^1 u^{2j-1}\big[(1-u)^2+(R/j)^2\big]du
                   \le C/j.
\]
Also $|\partial_c H|\le C H$ by differentiating the energy since the terms from the solution variation vanish by the equation, regularity at zero and the fixed endpoint value. Smooth parameter dependence for each fixed $j$ follows from the regular axis solution. As $P(s_0)\asymp j^{-2}$, the vector $(y,y_x)$ at $x=R$ is uniformly bounded, with bounded derivative in $c$ at fixed $k,j$. Its norm is bounded below by 1 there.

## 3. Exterior crossing and small trace denominators

Continue toward the exterior crossing at $x=0$. In this layer
\[
          -(x^2 G y_x)_x+V_j y=0,\qquad
               G=j^2 F/(t^2 x^2).
\]
For $0\le x\le R$, $G$ is bounded above and below by positive constants and all the coefficients have uniform bounds through two derivatives in $x,c$. Indeed $\lambda=\eta t^2(x/j)(2-x/j)$ and $r$ stays in a compact positive interval. At $x=0$ the indicial ratio is
\[
         V_j/G=2k^2 p_c'(t)/(t f(t)^2 b'(t)^2)=-k^3/\eta<-1/4 ,
\]
using the pressure of (81). Set $U=x^{1/2}y$, $W=x^{1/2}x y_x$. In the variable $\log x$ their vector solves the system with matrix
\[
          \begin{pmatrix}1/2&1\\ V_j/G&-1/2-x G_x/G\end{pmatrix}.
\]
At zero this has distinct imaginary eigenvalues uniformly separated from zero. Its constant propagator and inverse are uniformly bounded for all real times by diagonalization. The remaining matrix is $O(x)$, integrable in $\log x$ on this entire half-line. Integration and Gronwall in either direction therefore give
\[
       C^{-1}\le |(U,W)|\le C,\qquad
       |\partial_c(U,W)|\le C(1+|\log x|)                         \tag{84}
\]
for $0<x\le R$ at fixed $x$. The last bound follows by variation of constants for the derivative with bounded coefficient derivative and the initial bound at $R$.

Write the normalized homogeneous trace as the value at $x=x_a$ of
\[
     L(x,c)=D_1 U+\frac{t x}{j}G W,\qquad
                 D_1=f^2(2b\lambda/A-b^2).
\]
This is $x^{1/2}$ times (61)'s strength trace at the corresponding radius. Here $D_1$ is uniformly strictly negative for large $j$, and its $x$ derivative is $O(1/j)$. Consequently for some fixed small $d>0$,
\[
       |L|\le d\quad\Longrightarrow\quad
       |\partial_{\log x} L|\ge C^{-1}.
\]
In fact when $L$ is small, $U$ is small and $|W|$ is bounded below by (84). The leading derivative is $D_1(U/2+W)$ up to $O(1/j)$. On the full interval $|\partial_{\log x} L|\le C$. Because $|\partial_c L|\le C(1+|\log x|)$ at fixed $x$, (83) shows that along the actual endpoint, as a function of $\log x_a$, the extra derivative is bounded by $C x_a(1+|\log x_a|)/j$. Thus the lower bound on the small-value set and the global upper bound both persist for all sufficiently large $j$.

Exclude parameters where $0<x_a<j^{-2}$ or where $j^{-2}\le x_a\le R$ and $|L(x_a,c)|<j^{-2}$. The first part has length $O(j^{-3})$ by (83). On the latter range $\log x_a$ spans length $O(1+\log j)$. Each component of $|L|<d$ is monotone in the sense that the trace is strictly monotone there. Those meeting $|L|<j^{-2}$ number at most $C(1+\log j)$, since passing out of $|L|<d$ between two such visits costs a fixed length by the derivative upper bound. Each small sublevel visit has length $O(j^{-2})$ in $\log x_a$ by the lower bound. Returning to $c$ costs at most $C/j$. Thus the whole bad length for this $j,k$ is $O((1+\log j)/j^3)$. For each $j$ there are at most $C j$ relevant $n$. Summing these measures proves that almost every parameter has at most finitely many bad modes, by the elementary union bound on the tails. We may also discard the countable set of rational $b_a$.

## 4. The forced estimate and the trace obstruction

To pass from this bound to the a priori estimate, take any regular forced solution and subtract the homogeneous solution above multiplied by its value at $s_0$. The difference has zero data in value at the cut, and its forcing has the size $B_{jn}$ of (63). By the $r^2$ comparison on the inside with the zero cut value it has size at most $C B_{jn}r^2$. The local derivative argument of estimate.md at the cut uses the interval toward the axis, giving $|y_r|\le C B_{jn}j$ there for this difference. The vector of (84) at $R$ therefore has size $O(B_{jn})$. The forced equation for that vector has extra term $-x^{1/2}g/G$ in the second component. This is integrable in $\log x$ with norm $O(B_{jn})$, so the forced vector has the same bound up to the endpoint. Its normalized trace is also $O(B_{jn})$. The original solution's multiple of the homogeneous solution is therefore bounded by $C j^2 B_{jn}$ on every good mode by the lower bound on $|L|$, since the required normalized trace is bounded by $\sqrt R B_{jn}$. The factors from converting the vector back are at most powers of $j$ by $x\ge j^{-2}$. Inside the cut use the same comparison with the prescribed cut value, and (61) gives a polynomial bound for $r|u|$ over the whole disk. For example $|y_r|$ in the layer is bounded by $C j^3 x^{-3/2}B_{jn}\le C j^6 B_{jn}$. Increasing $s$ in (63) absorbs these powers.

For all the exceptional finite noncrossing pairs with $k<b_a$, discard also the zeros of their regular homogeneous trace. These are null sets even on taking **all** such pairs. In fact each such $k<1$, and the regular problem continues analytically in $c$ from this interval upward to $c=a_*(\eta)$, the on-design root of the original family. The stress solve and monotonicity of $b_a$ continue on that enlarged compact interval, and $b(r)\ge b_a>k$ along the continuation. At $c=a_*(\eta)$ the homogeneous response is nonzero by original.md §4, except for the first bend which is treated by center normalization. Thus the zero sets are discrete on the respective noncrossing intervals. For a fixed remaining parameter every exceptional finite pair now has a finite estimate by the regular axis solve. This proves (60) almost everywhere as claimed. For a fixed crossed mode its trace may again be discarded in (60).

Finally suppose a sequence of exact solutions as stated existed at one of these good parameters. Repeat [grading.md §§1–2](grading.md) with $m=1$ and the given fixed reference. The first bend and first incident wave have the required nonzero incident response and the stress condition by (81) and continuity. The fixed mixed row crosses at $c$ inside the disk. Its interior Wronskian identity on $[0,c]$ is necessary by (74) with the endpoint moved to $c$. The prescribed indicial ratio there is $-1/\eta$, so the same integrable estimates apply. If the limiting test fails, this is already impossible. If it passes, there is a unique regular mixed reference solution at the crossing reaching the axis, continuing uniquely from the crossing to $a$. The actual mixed displacement after division by $\delta\widehat h_1$ converges to it in fixed spatial norms by (60) with this trace omitted, as in grading.md §4. Formula (21) of [location.md](location.md) then has the same normalized limit at $a$, including the first angle change. The exact QS trace makes this row zero. But by (22) of that file the limiting row is nonzero for all $c\in I$, since $a-c>0$ and $\eta$ is sufficiently small. This contradiction completes the exclusion.

The small-denominator measure estimate does not apply to every irrational pitch. No outside crossing is used to impose an additional force condition beyond the disk. The exterior radius in (82) is only a coordinate for estimating the inner regular trace.
