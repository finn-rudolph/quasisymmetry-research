# A closed-line obstruction on a class of moving axes

**X152, CLAIM with exact rational coefficient checks, internally checked.** The
argument concerns the angular equations with all periodic homogeneous solutions.
The norm and flux units are fixed below. Frequencies are signed.

## Statement

Suppose a smooth Euclidean equilibrium has a smooth Boozer disk through a
closed field line, positive core curvature $k$, nonzero linear strength
variation, and the same primitive phase $\theta=\vartheta_B-N\varphi_B$
throughout. Suppose its phase speed $w=\iota-N$ is a nonzero rational constant
near the axis. Write $l$ for arclength and $\tau$ for torsion.

**Theorem A.** No such equilibrium has **nonconstant** $z=k^2$ a finite
Fourier series in $l$ and
$$
                   \tau=\tau_0+\tau_1/z,\qquad \tau_1\ne0.
$$
The exclusion is already at level six of the axial hierarchy. In particular
it applies for denominators one and two. All profile coefficients of pressure,
current and strength start free, and both phases of each allowed mode of
the defect are included. Spatial closure beyond periodicity of the axial
data is unnecessary.

One geometric example is the sum of two rotating complex curvatures in a
parallel normal frame. If
$k e^{i\int\tau\,dl}=a e^{i\alpha l}+b e^{i\delta l}$ with distinct real
frequencies, $ab\ne0$ and $|a|\ne|b|$, then $z$ has a single nonconstant
frequency and
$\tau=(\alpha+\delta)/2+(\alpha-\delta)(|a|^2-|b|^2)/(2z)$.
For real data this includes both moving families in [X31](../X31/result.md).
The result does not prescribe the tilt, the current on axis, the scale of
the cross section or the relative frequencies.

The smooth disk hypothesis means that in toroidal flux $\psi$ the map
$X(x,y,l)$ is a smooth local diffeomorphism at $x=y=0$, with
$(x,y)=\sqrt{2\psi}(\cos\theta,\sin\theta)$ and $l=g\varphi_B$ mod $2\pi g$.
The profiles used below are smooth in $\psi$. For application see
[S6's definite-label argument](../../rounds/R22/strategy/strategy.tex#L790).
The proof here is conditional only on the displayed disk equations and
regularity. It does not rely on a radial series converging, nor on analytic
continuation of the physical field. A smooth flat defect at the core cannot
rescue the axes excluded here.

## 1. Necessary rows directly from the embedding

Normalize axial strength to one. Translate the phase and choose length
units to make the linear term of the strength $x$. Use $n=\nu=w/g$,
$q=x^2+y^2=2\psi$, $D=\partial_l$, $R_\theta=x\partial_y-y\partial_x$,
$W=(D+nR_\theta)X$. Denote strength by $b$, set
$\alpha=B^\flat=G\,dl+I\,d\theta+\beta\,d\psi$, $H=G+nI$, and let
$S=\det(X_x,X_y,X_l)$. These conventions give
$$
 B=W/S,\quad S=H/b^2,\quad I=\sum_{i\ge1}I_{2i}q^i,\quad H(0)=1 .
$$
Indeed $\alpha(D+nR_\theta)=H$ and the toroidal flux normalization supplies
the contravariant factor. Contracting $d\alpha$ with $B$ gives
$$
 (D+nR_\theta)\beta=H_\psi+p_\psi S,\qquad
 H_\psi=-p_\psi\langle S\rangle_\theta .
$$
The second identity uses periodicity and the independence of $b$ from $l$.
Smoothness of $\beta$ follows by factoring the residual smooth covector
annihilating $R_\theta$ as $\beta(x\,dx+y\,dy)$. A flux translation of $l$
sets its mean to zero since $G(0)=1$. We also set $c_{03}=0$ in the cubic
strength by a phase translation proportional to $q$. The change of the
linear term spans $yq$ up to sign. Restore the mean by translating $l$.
These translations act on the homogeneous part by a flux-dependent shift
in $\theta-nl$. They preserve its full allowed mode spaces. In particular
the degree-four phases below are free in this gauge.

The particular $\beta$ is
$(p_\psi/n)R_\theta^{-1}(S-\langle S\rangle_\theta)$, with the centered
inverse. At degree $j$ the rest is a sum of
$$
 q^{(j-m)/2}\big(a_m(l)\Re(x+iy)^m+b_m(l)\Im(x+iy)^m\big),\qquad
 (a_m',b_m')=mn(-b_m,a_m).
$$
Here $0<m\le j$, $j-m$ even and $mw\in\mathbb Z$. We allow even modes
whose global periodicity would fail whenever that gives a stronger
obstruction. The defect is given by $\partial_l\beta=-n h$ in the notation
of the brief. No derivatives of $n$ enter.

With $E=x\partial_x+y\partial_y$, the remaining equations for the map are
$$
 W\cdot E X=q S\beta,\quad W\cdot R_\theta X=S I,\quad
 W\cdot D X=SG,\qquad \det(X_x,X_y,X_l)=S.                    \tag{1}
$$
Use the oriented Frenet frame $(N,L,\mathbf t)$ with $L=\mathbf t\times N$.
The first radial condition kills the linear tangent term, the longitudinal
condition fixes the normal coefficient and the determinant fixes the
coefficient of $yL$. Thus
$$
 X_{[1]}=(x/k,k(\sigma x+y),0),\qquad
 D\sigma=-n(1+\sigma^2+z^{-2})-2T/z,\quad T=\tau-I_2 .       \tag{2}
$$
The scalar equation follows by compatibility of the two disk pairings at
the next degree.

For a precise recurrence, write $E_r,E_\theta$ for left minus right of
the first two equations in (1). At degree $m\ge2$ determine the tangent
component from $[E_r]_m$ (pivot $m$), then the normal component from the
third equation (pivot $-2k$). The determinant at $m-1$ fixes the $y$
derivative of the binormal component (pivot $1/k$). Add $f(l)x^m$ to that
component. The obstruction at $m+1$ is
$$
 T_m=\frac{[E_\theta-R_\theta E_r/(m+1)]_{m+1}}{q}
     =\sum_{j=0}^{m-1}c_j x^{m-1-j}y^j .
$$
The missing tangent term cancels by homogeneity. Equivalently this is
the disk curl of the pair of degree-$m$ Cartesian residuals divided by
$m+1$, by Euler's identity. The contribution of $f$ is
$$
 \frac{m k}{m+1}
 \left[(f'+(2n\sigma-k'/k)f)x^{m-1}-(m-1)n f x^{m-2} y\right].
$$
It follows by pairing the changes of $W_m,X_m$ with the linear terms.
Thus $c_1=0$ solves for $f$. Put $Q_m=(m-1)n c_0$, $C_{mj}=c_j$ for
$j\ge2$. The rows through level six have $2\le m\le5$. A newly added
$\beta_{m-1}$ contributes $R_\theta\beta_{m-1}/(m+1)$ directly to $T_m$
before the solve. It also changes $X_{m+1}$ through the radial equation.
In particular the first harmonic $a x+b_1 y$ adds
$2((P-n\sigma)a+n b_1)/3$ to $Q_2$, where $P=k'/k$.

[meridian.py](meridian.py) implements these steps after setting $x=1$.
For a homogeneous expression of degree $d$ represented by $f(t)$,
$t=y/x$, use $R_\theta f=(1+t^2)f'-dt f$. The centered inverse is
obtained by expanding $\prod_{j>0}(1+R_\theta^2/j^2)$ over frequencies
$j\le d$ of the right parity. The product kills the mean-free input, so
subtracting the product from 1 and dividing that polynomial by
$R_\theta$ supplies the primitive. The separate
[Q5 implementation](../../rounds/R22/strategy/review/rows.py) uses
Cartesian polynomials and a disk curl. The comparison in [check.py](check.py)
tests every retained shape and row coefficient in the two implementations.
Both checks are internal to this lane.


## 2. A pole test that does not assume the tilt

Put $u=e^{i\gamma l}$ where $\gamma=1/g$. Initially let $z$ be a nonconstant
real Laurent polynomial, strictly positive on the unit circle, and $T$
rational in $u$, real and regular there. Equation (2) gives local analyticity
of $\sigma$ on the circle. In $Q_2$ eliminate its derivatives by (2).
The result is cubic in $\sigma$ with leading coefficient
$32P n^3/3$, nonzero as a function. All other coefficients are rational in
$u^{1/q_*}$ if $w=p_*/q_*$, since the oscillators have that form. Thus
$\sigma$ is algebraic. Identities of the rows continue on this algebraic
curve. At finite $u\ne0$ the local time $t=l-l_0$ is a valid base coordinate
and Puiseux expansions may be used. All transported modes are regular
there. Nothing in this argument asserts algebraicity of an arbitrary axis.

Here are three local consequences. Their coefficient identities are
verified directly by `generic`, `simple_zero` and `multiple_zero`
in [check.py](check.py). They use $P=k'/k$ and $T=\tau-I_2$, distinct
from the quadrupoles $P-n\sigma$ and $T+n/z$.

1. **No extraneous poles.** At finite nonzero $z$ with regular $T$,
   a singular $\sigma$ must have leading term $1/(nt)$ by (2). In $Q_2$
   its cubic coefficient requires $P(l_0)=0$. The top two terms of
   $Q_3$ in $\sigma$ are $M P\sigma^7+(-MP'/n+E+O(P))\sigma^6$
   with $M=-32z n^5$, $E=-4n^5(14T-13I_2+51n/z)$.
   Those of $Q_4$ have powers $11,10$ and
   $M=9856z^2n^7/5$, $E=n^7(10584zT-9828zI_2+3996n)/5$.
   In each equation the $P'$ terms cancel. Both values of $E$ would
   have to vanish, but $3996-756\cdot51=-34560$.
   At ordinary points there is no ramification by the Riccati equation,
   also using its reciprocal chart at a possible pole.

2. **Simple zero of $z$ with at most simple pole of $T$.** Write
   $a=n\operatorname{res}\sigma$, $b=\operatorname{res}T$,
   $c=n/z'(l_0)\ne0$. By (2), $\sigma$ has at worst a simple pole,
   and $a^2-a+c^2+2bc=0$. In the top rows put
   $P\sim1/(2t)$, $T=b/t+O(1)$ and $\sigma=a/(nt)+o(1/t)$.
   The coefficient of $t^{-4}$ in $Q_2$ is
   $-(4b^2+1)(11a+2bc-16)/6$ after using Riccati. If $4b^2+1\ne0$,
   substitute $2bc=16-11a$ and $c^2=-a^2+12a-16$.
   The terms at $t^{-5}$ in $C_{32}$ and $t^{-7}$ in $Q_3$ require,
   after removing nonzero factors,
   $$
                    29a-44=0,\qquad 8711a-1092c^2-13316=0 .
   $$
   These are incompatible. Thus $\operatorname{res}\tau=\pm i/2$.

3. **Repeated zero of $z$ with $T=t_0+t_1/z$.** If its order is $d>1$,
   $\sigma$ has pole order at most $d$ by (2). Put $s=\lim z\sigma$,
   so $n(s^2+1)+2t_1=0$. Differentiation costs only one pole order,
   and $P=O(t^{-1})$. The leading coefficient
   $\lim 3z^4 Q_2=-4n t_1^3$ therefore forces $t_1=0$.

The last two tests sharply restrict the asserted class with $\tau_1\ne0$.
Every zero of $z$ in $\mathbb C^*$ is simple and its derivative in
arclength is $\pm 2i\tau_1$. If $z$ has Fourier degree $m$, there are $2m$
such roots. The form
$$
                   \omega=\frac{2\tau_1}{\gamma}\frac{du}{uz(u)}
$$
has residues $\pm1$ at them, with no other poles. There are $m$ of each
sign. Write $V$ for the quotient of the monic products over the positive
and negative residues respectively. Then $\omega=dV/V$, since their
difference is holomorphic on the sphere. At $0,\infty$ the form has zeros
of order $m-1$ (order zero for $m=1$), and $V$ is finite and nonzero.
The degree-$m$ rational map $V$ thus has local degree $m$ at each endpoint.
Their images must be distinct. After postcomposition by a Möbius map
sending them to $0,\infty$, the result is a constant times $u^m$. Hence
$z$ is a linear combination of $1,u^m,u^{-m}$, as seen from its zeros
and poles or by substituting into $\omega$. By reality and a time shift,
$$
 z=A+B\cos(2\Omega l),\quad A>B>0,\quad D_0=A^2-B^2>0,\qquad
 \tau_1^2=\Omega^2D_0 .                                      \tag{3}
$$
The sign of $\Omega$ is still free. This reduction used only levels
through four at the zeros.

## 3. Classifying all periodic tilts in (3)

Set $v=e^{2i\Omega l}$. Even if (3) repeats several times on the axis,
$\sigma$ has the period $\pi/|\Omega|$ of $z$. Indeed consecutive translates
are real solutions of (2) and any strict ordering persists by uniqueness.
A strict ordering is impossible after finitely many translates. The
particular part of $Q_2$ has that same period. If $n/(2\Omega)$ is not an
integer, the average of its homogeneous contribution over consecutive
periods is zero. Thus $(P-n\sigma)a+n b_1=0$ identically. At a zero of
the sinusoid $a$ this forces $b_1=0$, killing the pair. In all cases
$\sigma$ is therefore algebraic over $\mathbb C(v)$ by the cubic equation.

At $v=\infty$ or $0$ every branch of $\sigma$ is bounded, by the quadratic
term in (2) since $D=2i\Omega v\partial_v$ preserves pole bounds there.
Its limit is $\pm i$. Other than the two zeros of $z$ there are no poles,
by Section 2, and those two permit only simple poles. Also, if the first
oscillator survives, $|n|=2|\Omega|$. In fact all coefficients of the
particular cubic are $O(z)$ at infinity by the $Q_2$ formula (also checked
in the code). For integer $j=n/(2\Omega)$ with $|j|>1$, the leading
$v^{|j|}$ coefficient of the homogeneous contribution is a nonzero scalar
times
$i\Omega-n\sigma(\infty)-i\,\operatorname{sign}(j)n$.
It cannot vanish, since $\sigma(\infty)=\pm i$ and $\Omega\ne0$.
This proves the assertion for both signs.

There are at most two algebraic branches of the selected solution over
$\mathbb C(v)$. To see this, use the time-period map of (2), a Möbius
transformation which acts as a permutation on the finitely many conjugate
solution values at an ordinary real time. It fixes the chosen real periodic
solution. For any other solution, its reciprocal difference $d$ from
that solution satisfies
$$
                   d'=2n\sigma\,d+n .
$$
The monodromy on $d$ is affine with positive multiplier. Its translation
term is nonzero since the integrating factor is positive. A finite orbit
with $d$ finite is possible only at the unique fixed point when the
multiplier differs from one. That solution is real and its $d$ never
vanishes (apply the same fixed point formula at every starting time).
This proves the bound without assuming reflection symmetry.

Write $S_0=k'/(\Omega k)$. We have
$S_0^2=-1+2A/z-D_0/z^2$ and $S_0'=-\Omega(1+S_0^2-D_0/z^2)$.

* In degree one, rationality, conjugate limits at the two ends, and the
  simple pole bound imply $\sigma=S_0+C/z$ with $C$ real, after choosing
  the sign of $\Omega$. Indeed $z(\sigma-S_0)$ is bounded everywhere.
  The odd part of (2) requires $(n-\Omega)C=0$. If $C\ne0$, (2) gives
  $\tau_1=-n(D_0+1+C^2)/2$, contradicting (3).
* In degree two let $d_2$ be the square of the difference of the two
  solutions. It is rational and positive on the real circle, and cannot
  have a zero or pole in $\mathbb C^*$ except at the zeros of $z$, by
  uniqueness and regularity. The reciprocal-conjugate involution gives
  equal orders at those two zeros, and also at $0,\infty$. Thus $d_2$
  is a positive constant times $z^e$ for $-2\le e\le0$. Only $e=-1$
  is nonsquare. The average of the two solutions is
  $-D\log(d_2)/(4n)=P/(2n)$. Their common limit at infinity forces
  $\Omega=2n$ after sign choice, so $\sigma=S_0+C/k$, $C\ne0$.
  Equation (2) gives $\tau_1=-n(3D_0+1)/2$ and (3) gives $D_0=1,1/9$.
  There is no first oscillator here. The coefficient of $k^{-5}S_0$
  in $Q_2$ is $-4Cn^4(45D_0^2-184D_0+7)/3$, nonzero for both values.

It remains to take $\sigma=S_0$, $R=\Omega/n$. Equation (2) yields
$$
 T=(\Omega-n)A+((n-2\Omega)D_0-n)/(2z).
$$
Equation (3) implies $(D_0-1)((2R-1)^2D_0-1)=0$. On the second
factor the $k^{-6}$ coefficient of $Q_2$ is
$16A n^4 R(R-1)(D_0-1)/3$. A possible first harmonic has
$|n|=2|\Omega|$ and is linear in $z-A,z S_0$, so cannot change this
coefficient. Thus $D_0=1$, since $R=1$ in the second factor also implies it.

All coefficient tests in this proof are legitimate on the real period.
The values of $S_0$ have opposite signs at the same intermediate $k$.
Separating signs then identifying Laurent polynomials gives independence
of $k^d S_0^j$ with integral $d$ and $j=0,1$. The formulas used to
remove $C$ and $D_0$ are checked in `tilt`.


## 4. The forced harmonic filters

Now $A>1$, $B^2=A^2-1$, $\sigma=S_0$, $\tau=I_2+(\Omega-n)A-\Omega/z$.
Set $K=z-A$, $Y=zS_0$. Then $K'=2\Omega Y,\ Y'=-2\Omega K$.
A mode of frequency $m n=2d\Omega$, with $d$ a nonzero integer, is
parameterized by
$$
 a_m+i b_m=(U+iV)(K-i\,\operatorname{sign}(d)Y)^{|d|}.
$$
Since $B\ne0$ this keeps both real amplitudes. A pair specific to degree
$j$ will be named in context. Denote $[d,j]$ of a row by the coefficient
of $k^d S_0^j$, and use $b_{ij},c_{ij},e_{ij},g_{ij}$ for strength
coefficients of $x^i y^j$ at degrees 2 through 5.

A useful test for a newly available pair in degrees $\ge2$ is evaluation
at $x=0$, i.e. $C_{m+1,m}$ for degree $m$ of $\beta$. Its direct
contribution is the angular derivative divided by $m+2$ there. For each
nonzero angular index it is a sinusoid of nonzero amplitude if that mode
is present. Hence, when the preceding data have period $\pi/|\Omega|$,
a mode of nonintegral relative frequency must vanish. This follows by
subtracting a period and using distinct signed Fourier frequencies, also
when several indices are allowed. A Laurent expression in $k^2$ times
$1,S_0$ growing as $O(v^a)$ at infinity cannot cancel a sinusoid of
higher integral relative frequency. Alternatively substitute the displayed
parameterization and compare highest powers. In particular these tests
do not presume stellarator symmetry.

### 4.1 Different frequencies, $R\ne1$

The following reductions are the exact calculations `lower`, `highs`,
`first_harmonic` and `resonant_three` in [check.py](check.py).
All selected linear solves use only monomial pivots in $A,n$, after
removing two explicit $R-1$ factors on this branch.

* First suppose $R\ne\pm1/2$, so the first oscillator is absent. The
  $[2,0],[2,1],[-2,0],[0,0]$ equations of $Q_2$ solve for
  $b_{20},b_{11},b_{02},p_\psi(0)$, giving $b_{11}=0$ and
  $b_{20}=b_{02}+R-1/2$. The third equation has an overall $R-1$.
  The remaining $C_{32}$ before adding the second oscillator grows at
  most as $v$ at infinity. Its direct correction is $-b_2/2$.
  Thus only $R=-1$ remains here for a second oscillator.
* The $[2,0],[-2,0],[2,1]$ rows of $Q_3$ and $[0,0]$ of $C_{32}$
  solve for $c_{30},c_{12},c_{21},I_4$ (the second row has the other
  $R-1$ factor when treating symbolic $R$). Call the remaining rows
  $H=C_{32}[2,0]$, $D_3=Q_3[0,0]$. At $R=-1$ both phases in $\beta_2$
  are retained, and $C_{42}[4,0]=-48n^3/5$ modulo $H$. The degree-three
  oscillators are antiperiodic here and cannot contribute.
* For general $R$ without the first two oscillators, the degree-four
  rows before adding $\beta_3^{\rm osc}$ have no terms of degree in $k$
  above four. The only possible degree-four coefficients, modulo $H$, are
  $$
  \left(Q_4[4,0], C_{42}[4,0], C_{43}[4,1]\right)
    =L\left(-(2R+3)n,1,-1/3\right),\quad
       L=4n^3(2R-1)(R-1)^2/5 .                              \tag{4}
  $$
  In the present case $L\ne0$. The new $\beta_3$ would have to contain
  frequency $4|\Omega|$ to cancel the second harmonic of $C_{43}$.
  The only choices are $R=\pm1/4,\pm3/4$. With angular index one the
  index-three term would grow as $v^6$, hence is zero. With index three
  the index-one term has nonintegral relative frequency, hence is zero.
  For the selected pair $U,V$, solve $C_{42}[4,0]=C_{42}[4,1]=0$.
  This gives $U=0$. The residual $C_{43}[4,1]/n^3$ modulo $H$ is respectively
  $5/2,-3/20,49/12,0$ at $R=-1/4,1/4,-3/4,3/4$. Only $R=3/4$
  survives, with $V=n^3/144$.
* Return to $R=\pm1/2$. Include all four pairs through degree three
  immediately. Use the same $Q_2$ rows, retaining $Q_2[0,1]$ when
  nontrivial. At $R=1/2$ the latter sets $U_1=0$ in the degree-one
  oscillator. Use the same cubic rows and $C_{32}[4,0],[4,1]$.
  The $\beta_2$ pair vanishes. At the next level $C_{42}[6,0],[6,1]$
  kill index three of $\beta_3$. At $R=1/2$, $Q_4[4,0]=6V_1n^3/5$
  forces $V_1=0$ too. At $R=-1/2$, the two coefficients $Q_4[4,0]$
  and $C_{42}[4,0]$, modulo $H$, require both $36n+38V_1=0$ and
  $36n-7V_1=0$, impossible.

Thus $R=3/4,1/2$ are the only possibilities on the different-frequency
branch. For each, regenerate the rows with just the surviving index of
$\beta_3$. In all cases below use the six equations
$$
     Q_4[0,0],[2,0],\quad C_{42}[0,0],[2,0],\quad C_{43}[0,0],[2,0]
                                                               \tag{5}
$$
to determine $e_{40},e_{22},e_{04},[q]p_\psi,e_{13},e_{31}$. At $3/4$
the oscillator is fixed above. At $1/2$ solve $C_{42}[2,1],Q_4[-2,0]$
for $U,V$ of index one of $\beta_3$, giving $U=0$. Include both pairs in
$\beta_4$. Of the index-four pair, $C_{52}[8,0]$ sets $V_4=0$.
The remaining $C_{52}[4,0]$ contains no free upper parameters. Use the
following four necessary rows in Section 5, in the listed order.

| $R$ | $F$ | $D$ | $H_*$ | $K_*$ |
|---|---|---|---|---|
| $3/4$ | $H$ | $D_3$ | $Q_4[-2,0]$ | $C_{43}[2,1]$ |
| $1/2$ | $H$ | $D_3$ | $C_{43}[2,1]$ | $C_{52}[4,0]$ |

### 4.2 Matched frequency, $R=1$

All odd-degree oscillators through degree three are antiperiodic relative
to $z$. The first harmonic is absent by Section 3. The degree-three pair
of modes must vanish by $C_{43}$ once the second-degree mode is included.
Use $Q_2[2,0],[2,1]$, then $Q_3[-2,0],Q_2[0,0]$ for the quadratic
strength and initial pressure gradient. The six $[0,0],[2,0],[2,1]$
rows of $Q_3,C_{32}$ solve for $U,V$ of the second-degree oscillator,
$c_{30},c_{21},c_{12},I_4$. With $i=I_2$ the unique solution has
$$
 U=0,\qquad V=n(1-2Ai^2)/4,\qquad
 p_\psi(0)=(A^2-1)n^2i^2+2ni-An^2/2 .
$$
All lower equations vanish. This is the shear compensation found in
the [pilot](BRIEF_NOTES.md). Holding shear at zero and suppressing the
oscillator instead would require $2Ai^2=1$.

After (5), the $Q_4[-4,0],[-2,0]$ rows equal $2ni^2F/(5A)$ and
$n(2Ai^2-5)F/(10A)$ with
$$
 F=(A^2-1)(12Ai^4n+4Ai^2n^3-8i^3n^2+8i^2n-2n^3)-3An+8i .
$$
Thus $F=0$ and $i\ne0$, since at $i=0$ the factor
$-n(2(A^2-1)n^2+3A)$ is nonzero. Use $D=C_{43}[2,1]$ as the other
quartic condition. Neither the old projection in the particular branch
nor any derivative of transform is used.

With all degree-four modes present, use
$$
 C_{52}[4,0],[2,0],[0,0],\quad C_{53}[2,1],\quad
 C_{54}[0,0],\quad Q_5[2,0]
$$
for $V_4,g_{50},I_6,V_2,g_{14},g_{32}$, in which the indices of the
$V$'s here are the two angular indices within degree four.
Use $H_*=Q_5[-4,0]$ and $K_*=Q_5[0,0]$. These projections contain
no remaining parameters except $A,i,n$, even when the other phases
and the entire quintic strength are free.

## 5. Small characteristic-zero certificate

For each of the three ratios set $x=n^2,\ u=I_2/n$ in the four rows
$F,D,H_*,K_*$. Each row has uniform parity under joint sign reversal
of $n,I_2$, so remove a power of $n$ and clear Laurent denominators.
The code verifies that only $x,A,u$ remain. Remove factors of $A$,
$A-1$, $A+1$, $x$ and, only for $R=1$, $u$. These factors cannot
vanish here. For $P=D,H_*,K_*$ put
$G_P=\operatorname{Res}_x(F,P)$, removing the same allowed factors.
Compute
$$
 \gcd\big(\operatorname{Res}_u(G_D,G_{H_*}),
           \operatorname{Res}_u(G_D,G_{K_*})\big)
$$
after the same removals. This uses only necessity of resultants, so
possible loss of leading degree does not invalidate the test.

| $R$ | bidegrees in $A,u$ of the three $G$ | degrees after eliminating $u$ | monic gcd |
|---|---|---|---|
| $3/4$ | $(7,5),(10,7),(10,7)$ | $32,30$ | $1$ |
| $1/2$ | $(7,5),(10,7),(10,7)$ | $30,30$ | $A^2+9/4$ |
| $1$ | $(9,11),(9,11),(14,16)$ | $144,236$ | $A^2+1$ |

None has a real root. This finishes Theorem A. The final two rows need
level six. The proof for $3/4$ uses only level five.

### Reproduction

From the repository root run

```sh
SW_THREADS=1 swarm/sw run X152 swarm/X152/check.py --compare
```

[Exact transcript](check.txt). Omitting `--compare` skips the second
embedding calculation. All algebra is over the rationals. The script
checks the monomial inverses, coefficient identities, remaining variable
sets and the exact final gcds. The two embedding constructions share
profile names and substitution conventions. This does not constitute
an independent referee review.

