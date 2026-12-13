# A real quadratic-first solution at level five

**Yes to [X159 open question 3](../X159/REVIEW.md#L160).** There are even two real geometries on the matching conic with $p_\psi(0)=0$, distinct up to the phase and reflection gauges. Both have $p_{\psi\psi}(0)\ne0$. These are periodic intrinsic data solving Riccati and all six P5 rows. Neither gives a closed axis. Evidence is **exact** for the polynomial and interval tests, **CLAIM** for the new mathematical conclusions pending independent review. This existence proof is separate from the general classification in [level5.md](level5.md).

Use the disk convention of [X152](../X152/axis.md#L46) with $D=d/dl$, $n=w/g\ne0$, $\mathrm{pp}=p_\psi(0)$ and $\mathrm{pp2}$ the coefficient of $2\psi$ in $p_\psi$ as in [the exporter](../X152/meridian.py#L107). A pair is the oscillatory addition to the particular radial covariant in mean gauge. P5 keeps $Q_2,C_{32},Q_3,C_{42},C_{43},Q_4$. The letter $A$ below denotes the conic parameter, distinct from the pairing in [the geometric argument](audit.md).

## The two tests on one conic

Let $A>1$, $i=I_2$, $n>0$ for definiteness, $r=i/n$, $x=n^2$. Put
$$
 K=k^2=A+\sqrt{A^2-1}\cos(2nl),\qquad
 \sigma=\frac{Dk}{nk},\qquad
 \tau=i-\frac{n}{K}.
$$
These solve Riccati since $D^2k=n^2(k^{-3}-k)$. Take zero shear and $c_{03}=0$, no first or cubic transport, and the pair
$$
 (a_{22},b_{22})=V(K\sigma,K-A),\qquad V=n(1-2Ai^2)/4 .
$$
Indeed $D(K\sigma)=-2n(K-A)$, $D(K-A)=2nK\sigma$, and the squared amplitude is $V^2(A^2-1)$. For $2w$ a nonzero integer, phase angle $l/g$ runs through a whole number of intrinsic periods. One can take $g=1/n$ or $1/(2n)$ for the local integer or denominator-two test. There is no spatial return hypothesis in that test.

[check5.py, matched_data](check5.py) expands via [X152](../X152/check.py#L162) with **both** phases free and compares with the independent [Q5 Cartesian code](../../rounds/R22/strategy/review/rows.py) before solving anything. The comparison includes shape coefficients. Laurent coefficients in $k$ and $\sigma$ of degree at most one in the latter are independent on this moving arc. Indeed $\sigma^2=-1+2A/k^2-1/k^4$ has simple zeros over $\mathbb C$, so $\sigma$ is not rational in $k$. The procedure is precisely [X152 §4.2](../X152/axis.md#L392). Solve $Q_2[2,0],Q_2[2,1]$ for $b_{20},b_{11}$, $Q_3[-2,0],Q_2[0,0]$ for $b_{02},\mathrm{pp}$, and the remaining six lower coefficients for the two phases, $c_{30},c_{21},c_{12},I_4$. At degree four solve $[0,0],[2,0]$ of $Q_4,C_{42},C_{43}$ for all five quartic strength coefficients and $\mathrm{pp2}$. The triangular pivots have checked inverses in $\mathbb Q[A^{\pm1},n^{\pm1}]$. This is also an exact specification of all the other profiles at either solution.

The lower solution has the displayed pair and
$$
 \mathrm{pp}=n^2[(A^2-1)r^2 x+2r-A/2].
$$
In particular the force-free P5 obstruction cannot be lowered to P4 for local data. Take $A=2$, $r=1/6$, $x=8$. Then $\mathrm{pp}=0$ and $V=n/36\ne0$, and the lower triangular solution satisfies all three P4 rows. All higher pressure coefficients can be set to zero at this level. This control says nothing about spatial closure.

Use $F=F_4/n$ and $D_0=D_4/n$ from [M23 §7](../M23/theorem.md#L201), replacing $\nu$ by $n$. In particular
$$
 F=(A^2-1)(12Ar^4x^2+4Ar^2x^2-8r^3x^2+8r^2 x-2x)-3A+8r .
$$
After triangular solution only three coefficients remain. The two $Q_4$ coefficients at $[-4,0],[-2,0]$ are respectively $2n^4r^2 F/(5A)$ and $n^2(2Ai^2-5) F/(10A)$. The last one is
$$
 \frac{60 A^2}{n} C_{43}[2,1]=D_1,
 \qquad D_1=D_0+12 A^2(2Ai^2-1)(3Ai^2-1).
$$
[slope.py](slope.py) checks all three polynomial identities. The first two multipliers cannot vanish together. Thus $F=D_1=0$ is sufficient as well as necessary on the forced ansatz. The only change from the particular family on this same geometry is the displayed shift of the second scalar compatibility, once the profiles have been solved afresh. In the particular family use M23's solved profiles, including shear, and $F=D_0=0$. Both have the same formula for $\mathrm{pp}$.

## Exact root count and lifting

At $\mathrm{pp}=0$, $r\ne0$ and
$$
 x=\frac{A-4r}{2r^2(A^2-1)} .
$$
Clear denominators in $F,D_j$ after this substitution. The primitive numerators are in [slope.txt](slope.txt). In both cases their resultant in $r$ is a nonzero rational multiple of $A^7(A^2-1)^2 H_j(A)$, where
$$
\begin{aligned}
 H_0={}&3072A^{14}-12032A^{12}-1495104A^{10}+5140272A^8\\
 &-6092296A^6+2714856A^4+175617A^2-435357,\\
 H_1={}&880A^{14}-26500A^{12}+131160A^{10}+112415A^8\\
 &-930005A^6+1069134A^4-190503A^2-167445 .
\end{aligned}
$$
Each is squarefree with exactly three roots above one. For the last linear subresultant $ar+b$, the code checks $a,b$ invertible modulo $H_j$ and substitutes $r=-b/a$ in **both** equations, verifying zero remainders after clearing powers of $a$. This is the unique lift at each of the three real roots in range. Rational isolating intervals of length at most $10^{-78}$ and 300-bit Arb give one negative $x$ and two positive $x$ per family. The following are identifiers rounded from the enclosures. Both signs of $n$ are related by reflection.

| Family | $A$ | $r$ | $x$ | $V$ | $\mathrm{pp2}$ | Lower bound on displacement per repeat |
|---|---:|---:|---:|---:|---:|---:|
| Particular | 1.001335 | 0.246059 | 52.867922 | — | — | 0.396 |
| Particular | 4.737970 | 0.481500 | 0.282745 | — | — | 0.536 |
| Quadratic | 1.003938 | 0.243129 | 33.682693 | −4.349507 | −451.480061 | 0.495 |
| Quadratic | 4.864426 | 0.391300 | 0.475392 | 0.050304 | −0.099047 | 1.250 |

The quadratic rows are genuine since $V$ is separated from zero. The particular rows have nonzero $\mathrm{pp2}$ too by [the independent zero-jet test](level5.md#the-three-zero-jet-tests). Here a zero first derivative alone leaves moving real local data with either choice of transport.

## Why no number of repeats closes

Use [X151's half-turn observation](../X151/periodic.md#the-spatial-test) and [X158's frame](../X158/sharpness.md#spatial-nonclosure-by-two-normal-lines) with $W=n$, $v=r$. Curvature and torsion are even about consecutive extrema and the least period of curvature is $\pi/n$. Reversing arclength about either extremum agrees with the half turn about its principal normal line by uniqueness of the Frenet system. A full repeat is the product of these half turns. Their two unit directions have a cross product fixed by the product and negated by each factor. Projection on this vector changes each repeat by twice the signed separation projected on it.

For $t=nl$, $a=\sqrt{(A+1)/2}$, $b=\sqrt{(A-1)/2}$, $c=(a+b)/n$, $d=(a-b)/n$, the initial standard frame obeys
$$
 T'=c\cos t\,U-d\sin t\,V_f,\quad U'=-c\cos t\,T+rV_f,\quad
 V_f'=d\sin t\,T-rU,\quad Y'=T,\quad Y(0)=0 .
$$
Here $Y$ is displacement times $n$ and primes are $t$ derivatives. The complex normal coefficient has argument derivative $-1/K$ because $a^2-b^2=1$, giving the required torsion. The relevant normal directions are $U(0)$ and $-V_f(\pi/2)$. Thus the lower bound per repeat is $2|Y(\pi/2)\cdot(U(0)\times(-V_f(\pi/2)))|/n$.

[slope.py](slope.py) checks $c+d,c+|r|,d+|r|<16$ for all four inputs. Each normalized frame derivative of order $j$ has entries bounded by $16^j$ by induction using the product rule in the skew system, starting from orthonormality. The same bound holds for positive derivatives of $Y$. Use [X158's Taylor step](../X158/closure.py#L6) 64 times with $h=\pi/128$ and degree 64, adding an error ball of radius $(2/5)^{65}$ at each step since $16h<2/5$. The [transcript](slope.txt) gives the bounds in the table. After $m$ repeats displacement exceeds $0.39m$ in normalized length for each of the four geometries.

## Reproduction

From repository root run

```sh
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X164 -B -u swarm/X164/check5.py > swarm/X164/check5.txt 2>&1
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X164 -B -u swarm/X164/slope.py > swarm/X164/slope.txt 2>&1
```

The two [terminal](check5.txt) [records](slope.txt) end in PASS.
