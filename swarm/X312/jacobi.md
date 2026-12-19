# A spatial test for conics using a finite tridiagonal matrix

**X312 • CLAIM, internally checked.** [Program](jacobi.py), [exact output](jacobi.txt). Part of the [mathematical cost map](math_cost_map.md). This is a way to use closure in **30**, changing the earlier target in 19 and 29. It does not aim at the abstract local conclusion of 29.

**What it achieves.** Subject to the reviewed P5 reductions in [conics.md](conics.md#reduction-and-precise-replacement), a closed axis has no moving conic. At full speed one additional condition beyond P5 suffices, regularity of one fourth-degree binormal coefficient at complex $K=0$. [The pole calculation](scalar.md#2-a-moving-full-speed-conic-has-regular-earlier-shapes) derives this on a physical disk by retaining just the singular contribution of the next equation. At half speed P5 already suffices. This argument uses no integration of a spatial frame, no fifth-order profile elimination and no general evaluation of the fifth-order forcing. The largest tridiagonal matrix needed for the return test is six by six.

**What remains open.** [b99627ae](../../knowledge/graph/b99627ae.md) concerns P5 at nonzero slope **without** the extra condition. Even then the argument below excludes coincident or parallel extremal normals, including all exceptional integer frequencies. [Infinitely many nonparallel meetings](meeting.md) follow from a separate analysis of two limiting regimes. In one the same recurrence gives an [asymptotic equivalent for the sine of the angle](orbit.md). The no-parallel result also supplies the missing nonzero angle in [embedded controls with one P5 row omitted](shortrows.md). Rationality remains open.

## 1. The geometric test

Use $\theta=\omega(l-l_0)$,
$$
 K=k^2=A+\Delta\cos 2\theta,\qquad
 \Delta=\sqrt{A^2-1},\qquad \tau=\alpha-\omega/K,\qquad
 A>1,\quad \omega\ne0,\quad r=\alpha/\omega .
$$
Here $r$ denotes a frequency ratio. In both tests $\alpha=I+(1-a)A\omega$, $a=1,2$.

Let $F$ be the oriented Frenet frame. By periodicity and uniqueness $F(\theta+\pi)=QF(\theta)$ with a fixed rotation $Q$, allowing identity. Choose a fixed unit vector $e$ with $Qe=e$. In the [one-harmonic frame](harmonic.md#one-harmonic) let $x,y,z$ denote the components of $e$. The first two are antiperiodic under $\theta\mapsto\theta+\pi$, the last is periodic. If the curve closes smoothly, its length must give a period of $k^2$ and hence an integer number of intrinsic cells. Each cell has the same displacement along $e$, so $z=e\cdot T$ has zero mean. This implication also works for negative $\omega$.

Put $a_0=\sqrt{A+\Delta}/\omega$, $b_0=\sqrt{A-\Delta}/\omega$ and $p=(a_0+b_0)/2$, $q=(a_0-b_0)/2$. In particular $p q\ne0$ and $p^2=(A+1)/(2\omega^2)$, $q^2=(A-1)/(2\omega^2)$. With primes in $\theta$ the equations are
$$
 x'=r y-a_0\cos\theta\,z,\qquad
 y'=-r x+b_0\sin\theta\,z,\qquad
 z'=a_0\cos\theta\,x-b_0\sin\theta\,y .
$$
Use Fourier coefficients $P_m$ of $x+iy$, $W_m$ of $x-iy$ (odd $m$) and $z_j$ of $z$ (even $j$), with $e^{im\theta}$ the positive convention. Thus $W_m=\overline{P_{-m}}$ and $z_{-j}=\bar z_j$. Integration by parts gives
$$
\begin{aligned}
 (m+r)P_m&=i(q z_{m-1}+p z_{m+1}),\\
 (m-r)W_m&=i(p z_{m-1}+q z_{m+1}),\\
 2ij z_j&=pP_{j-1}+qP_{j+1}+qW_{j-1}+pW_{j+1}.                 \tag{1}
\end{aligned}
$$

For $r$ outside the odd integers eliminate $P,W$. On the half-line $j=2,4,6,\ldots$ with $z_0=0$ one gets
$$
 D_j z_j=C_{j-2}z_{j-2}+C_j z_{j+2},\qquad
 \begin{aligned}
 D_j &= 2j\left(1-\frac{A(j^2-1-r^2)-2r}
               {\omega^2((j^2-1-r^2)^2-4r^2)}\right),\\
 C_j &=\frac{\Delta}{\omega^2}\frac{j+1}{(j+1)^2-r^2}.
 \end{aligned}                                                    \tag{2}
$$
In fact the four terms subtracted from $2j$ are $p^2/(j-1+r)$, $q^2/(j+1+r)$, $q^2/(j-1-r)$ and $p^2/(j+1-r)$. The sign of $r$ in (2) matters. The entire positive sequence is determined by $z_2$, necessarily nonzero, since otherwise (1) would kill the vector. The $j=0$ equation gives $z_2=z_{-2}$, so this initial datum is real. This is a symmetric tridiagonal problem with no special functions. For fixed $A,r$, dividing the two sides by the diagonal weight $2j$ symmetrically gives a compact symmetric Jacobi matrix with eigenparameter $\omega^2$. The entries are $O(j^{-2})$. Only the elementary recurrence is needed here.

### No one-cell frame return, including exceptional ratios

For every $r$ the real space of $Q$-fixed vectors with zero $z_0$ has dimension at most one. For nonexceptional $r$ this was just proved. For the other cases use the unreduced equations (1).

* Suppose $h=|r|\ge3$ is odd. The zero row again gives just one real $z_2$. Up to row $h-3$ recurse as in (2). In odd mode $h$ one of the first two equations is singular. Its numerator sets $z_{h+1}$ in terms of $z_{h-1}$, since both $p,q$ are nonzero. The other coefficient at $h$ is now known. Row $j=h-1$ determines the missing one. Resume at $j=h+1$ and continue. Conjugation supplies all negative modes.
* At $h=1$ the singular numerator and $z_0=0$ force $z_2=0$. In positive mode one the nonsingular coefficient is zero. In row zero the other coefficient is paired with its conjugate with the **same nonzero real factor**, so it has just one real degree of freedom. From $j=2$ on, solve forward as before.

If $Q$ were the identity, the kernel of the single real functional $e\mapsto z_0$ on the three-dimensional fixed space would have dimension at least two. This contradiction proves $Q\ne1$ for every moving conic. By [the half-turn description](../X151/periodic.md#the-spatial-test) the successive extremal normal lines are therefore never parallel, including coincidence. The regular-helix limit $A=1$ has $q=0$ and is excluded.

### A finite certificate of nonclosure

For $r$ outside the odd integers, it suffices to find an even $J\ge2$ with $J-1>|r|$ such that
$$
 D_J>0,\quad D_J^2>2(C_{J-2}^2+C_J^2),\quad
 H_{J-2}^2>C_{J-2}^2 H_{J-4}^2,
 \tag{3}
$$
where $H_{-2}=0$, $H_0=1$, $H_j=D_jH_{j-2}-C_{j-2}^2H_{j-4}$ for $j\ge2$. These are the leading tridiagonal determinants. No nonvanishing hypothesis on earlier minors is needed.

Indeed (2) gives $z_{j+2}=H_j z_2/(C_2 C_4\cdots C_j)$. Thus $|z_J|>|z_{J-2}|$. For $j\ge J$ all four denominators in the expanded diagonal are positive and increasing. Hence $D_j$ increases and the positive off-diagonal entries decrease. The second test gives strict diagonal dominance by Cauchy–Schwarz. The triangle inequality in (2) then gives $|z_{j+2}|>|z_j|$ successively. These cannot be Fourier coefficients of a smooth vector, since integration by parts makes them tend to zero. This argument rules out even a nonparallel meeting before any rational-angle condition. Only $r^2,A/\omega^2,r/\omega^2,(A^2-1)/\omega^4$ enter (3).

## 2. Applying the test to the full-speed conic

Take $a=1$, so $\omega=n$, $\alpha=I$. Label the particular case by $i=0$ and the possible active quadratic by $i=1$. From [scalar.md](scalar.md#3-what-remain-as-arithmetic-inputs) use only the order-three pole coefficient, the constant term of $C_{42}$ and the order-four pole coefficient. Substitute $V=i n(1-2AI^2)/4$ in that order. This expression for $V$ follows from the oscillator selection rule, even at coincidence of the two cases. We already have $I\ne0$.

Use variables
$$
 R=A^2>1,\qquad u=A I^2>0,\qquad v=\omega/(A I)\ne0.
$$
For each monomial $A^l\omega^j I^h$ record $(2l+j-h,j,j+h)$. Subtract the componentwise minima over the polynomial and divide by $(4,1,2)$ componentwise to get exponents of $R,v,u$. This removes a nonzero common factor and checks the required parities. For each of the three polynomials take the graded reverse lexicographic division remainder by its predecessors in $R,v,u$ and clear numerical content. Only powers of $R,v,u,R-1$ may be stripped. These operations are implemented in [eliminate.py](eliminate.py) and the exact resulting $F,D,J_*$ are printed in [jacobi.txt](jacobi.txt). They have respectively 12, 25 and 11 terms. Their degrees in $R$ are 2, 2 and 1.

Write $J_*=\ell R+c$. Both cases have $c=12(uv-1/2)^2+9+8u>0$, so at a solution $\ell\ne0$. Taking the two resultants of $J_*$ with $F,D$ in $R$ (equivalently substituting $R=-c/\ell$) gives polynomials $P,Q_*$ of bidegrees $(6,6),(7,7)$ in $v,u$ after stripping units. Their size-13 resultant in $v$, after the same stripping, has the form
$$
 \mathrm{const}\,(8u-3) L_i(u)^4 M_i(u),
$$
where $L_i$ has degree six with no positive root. At $u=3/8$ the two polynomials in $v$ have gcd one. The remaining factors $M_i$ have degrees 20 and 21 and respectively five and four positive roots by Sturm. These are **necessary** conditions and admit extra roots. Leading degree drops cost no assumption since we use the original fixed sizes for elimination.

To lift $v$ at these roots take the linear subresultant $a(u)v+b(u)$, with $\gcd(a,M_i)=1$. This identity is checked directly by two size-11 minors. In fact the columns are the powers $v^j P$, $0\le j<6$, and $v^j Q_*$, $0\le j<5$. Their degree 2–11 rows have one common cofactor vector. Testing the degree zero and one rows against it gives a polynomial in the ideal without any division. Then $v=-b/a\bmod M_i$ and $R=-c/\ell$. The script encloses the disjoint sign-changing root intervals of width below $10^{-85}$ and checks their count. At 512-bit interval precision just three boxes have $R>1$. The rest have $R<1$.

| Case | $u$ | $v$ | $R$ | Cutoff $J$ | Lower bound on the gap $D_J^2-2(C_{J-2}^2+C_J^2)$ |
|---|---:|---:|---:|---:|---:|
| 0 | 0.207927 | 0.684036 | 6.005881 | 6 | 61 |
| 1 | 0.122802 | 0.317032 | 11.630821 | 14 | 141 |
| 1 | 1.921982 | 2.698376 | 1.000623 | 2 | 15 |

The displayed inputs are rounded for orientation. The [full interval test](jacobi.txt) checks all inequalities in (3) on the unrounded enclosures, including $0\le r^2<9$ and $r^2\ne1$, using
$$
 r^2=\frac1{v^2 R},\quad
 A/\omega^2=\frac1{v^2u},\quad
 r/\omega^2=\frac1{v^3 R u},\quad
 (A^2-1)/\omega^4=\frac{R-1}{v^4 R u^2}.
$$
Thus none closes. The new goal in [19](../../lean-pressure/statements/PressureRows.md) could be just the six P5 identities and the implication (4) of [scalar.md](scalar.md) on the remaining full-speed family. The fifth-order equation would be needed only for a pole response linear in two possible residues, reduced to one here.

## 3. Other P5 controls

As tests of the geometric principle independent of that additional equation, the same code excludes **whole rational boxes** about the two half-speed survivors and the four zero-slope full-speed conics. The boxes are in the first twelve lines of [the output after the header](jacobi.txt#L2). Cutoffs in order are 10, 10, 2, 8, 2 and 6. Input enclosures come from [X31's particular box](../X31/runs/pressure_fourth_candidate_cert.json), [X158's cubic box](../X158/sharpness.md#existence-and-uniqueness-at-p5) and [X164's zero-slope output](../X164/slope.txt). For the first two $r=(I-A\omega)/\omega$. For the last four $r=I/\omega$. The tests use no preceding integration result. They rely on the reviewed classification **up to** those parameters for exhaustiveness, and give no quantitative displacement claim.

## Reproduction and limits

From the repository root

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/jacobi.py
~~~

[Source](jacobi.py) • [output](jacobi.txt) • [derivation of shape inputs](scalar.md). This does not introduce an empirical frequency cutoff. The infinite tail is handled by the monotonicity in (3). The whole calculation depends on a spatial closing requirement. For the shorter local route with no spatial hypothesis keep the additional regular projection in [conics.md](conics.md). I would compare the actual verification costs of the two routes before choosing one for formalization.

