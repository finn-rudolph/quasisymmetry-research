# A raw disk audit and a second obstruction at full speed

**Internal exact checks, X161.** This is a separate proof of
[Lemma 4](diagonal.md) from the norm equation in the disk. An
additional obstruction at order three uses just $Q_2,C_{32},Q_3$.
Order four reproduces the whole quadratic of Lemma 4, including
the fixed profile terms. All calculations below use the actual
equations prior to any of the X151 or X152 differential subtractions.
The indicial test uses one short subtraction, given here.

We start with the trajectory of [Lemma 3](matrix.md) after the two
possible values $g=T_*^2=-1,1/2$ and the real-profile consequences
of [Lemma 2](slow.md) have been obtained. In particular
$$
 E=b_{02}-b_{20}=-1/2-3g,\quad b_{11}=c_{21}=0,\quad
 c_{30}-c_{12}=(58g^2+8g+1)/6 .
$$
The input $d_0=2+2E-2b_{20}-\mathrm{pp}$ is arbitrary.
This check does not assume the fractional-order or resonance
calculations in Lemma 4. Its status is internal like the main proof.

## Complex disk

[complex_disk.py](complex_disk.py) builds all six raw rows without
imports from other disk implementations. Use $J^2=-1$. In the disk
write $u_d=x_d+J y_d$, $v_d=x_d-Jy_d$, $q=u_dv_d=2\psi$.
Write $(N+J L,N-J L,Z)$ for frame components normal, binormal,
tangent after the same matrix change. Dot products pair opposite
signs divided by two, with the tangent product added. The two
determinant factors $-2J$ cancel in the Jacobian. Arclength frame
differentiation adds
$$
 (J\tau(N+JL)+kZ,\;-J\tau(N-JL)+kZ,\;-kN)
$$
to the component derivatives. Rotation is
$\mathscr R=J(u_d\partial_{u_d}-v_d\partial_{v_d})$.

Use the notation $S=\mathsf H/|B|^2$ of the disk, where
$\mathsf H$ is the axial flux factor including $nI$.
As in [X152 A](../X152/axis.md#1-necessary-rows-directly-from-the-embedding),
$\mathsf H_0=1$ and its next coefficients are determined by
$\partial_\psi\mathsf H=-p_\psi\langle S\rangle$.
The mean on the homogeneous polynomials selects equal exponents
of $u_d,v_d$. Divide by $J$ times the exponent difference on
the remaining modes to invert $\mathscr R$. Use this for the
particular solution of
$$
 (D+n\mathscr R)\beta=p_\psi(S-\langle S\rangle)
$$
and include all four independent transported pairs through degree
three. Denote the embedding by $\mathbf X$, with
$\mathbf W=(D+n\mathscr R)\mathbf X$. The two covector residuals
are the coefficients of
$$
 \mathbf W\cdot d_{\rm disk}\mathbf X-
 \frac S2\big[v_d(\beta-J I/q)\,du_d+
                  u_d(\beta+J I/q)\,dv_d\big].
$$
Use $\mathbf W^2=S\mathsf H$ and the Jacobian $S$. The norm equation
follows by adding $n$ times the angular equation to the longitudinal
equation, so it is necessary on every solution.

At each degree $m=2,3,4$ the radial contraction of the residual
of degree $m-1$ fixes the tangent term with pivot $m$. The norm
fixes $N_m$ with pivot $-2k$. The Jacobian fixes $\partial_{y_d}L_m$
with pivot $1/k$. To fix the remaining multiple of $x_d^m$,
use $-2J(\partial_{u_d}R_v-\partial_{v_d}R_u)/(m+1)$ on the
degree-$m$ covector residual $(R_u,R_v)$. Its coefficient of
$x_d^{m-2}y_d$ has pivot $-knm(m-1)/(m+1)$. The degree-$m+1$
tangent term is a gradient here and drops out. The coefficient of
$x_d^{m-1}$ multiplied by $(m-1)n$ gives $Q_m$, and that of
$x_d^{m-1-i}y_d^i$ gives $C_{mi}$ for $i\ge2$.
The [disk transcript](complex_disk.txt) includes exact checks of
all residuals used as pivots. The two free jet strings are those of
$D\log k$ and $\tau-I_2$, with $x=-n\sigma$ differentiated by
Riccati.

As a separate comparison only, [compare_disk.py](compare_disk.py)
changes the X152 jets by differentiating
$p=D\log k+x$ and $Y=\tau-I_2+n/k^2$ in this ring. For both
choices of axial equation each of the six rows agrees term by term
with the corresponding X152 reconstruction ([output](compare_disk.txt)).
The audit itself uses only the norm version of the complex disk.

## Clock coordinates and fractional orders

Set $r=w_0t$ with $w_0$ transcendental as in Lemma 3. Put
$\mathcal E=r\partial_r$ so $D=jn\mathcal E$, $j^2=-1$. Here take
$J=j$. Use two unknown series $K,Y_c$ defined by
$$
 k=K/r,\qquad x=jn(1+rY_c).
$$
Their limits are $1,2T_*/n$ respectively. Indeed the first equation
is the leading inverse curvature from Lemma 3, and Riccati first
gives $X-1=O(r)$ and then the stated coefficient. In this audit
$K$ is a series, different from $k^2$ in the growth analysis.
The other jets follow by differentiation from
$$
 P=jn(\mathcal E K/K-1),\qquad
 Z=r(\tau-I_2)=\tfrac n2\big[K^2(Y_c-\mathcal E Y_c+rY_c^2)
                                      -r^3/K^2\big].
$$
The second formula is Riccati solved exactly. In particular
$rD^i(\tau-I_2)=(jn)^i(\mathcal E-1)^i Z$.
For the first cosine and sine use
$$
 a=jn(A/r+A_0 r),\qquad b=-n(A/r-A_0 r).
$$
Here $A=A_+ w_0$ is transcendental and $A_0=A_-/w_0$.
Use the same formulas with powers $r^{\pm m}$ and prefactor
$n^{d}$ for the pair of degree $d$ and angular index $m$.
The leading cosine amplitudes of the index-two and index-three
pairs are $B,F$ times $jn^2,jn^3$ respectively, where $B,F$ are
scalar multiples of $w_0^2,w_0^3$.

For the indicial comparison alone use
$$
 L=C_{32}-\frac{k^2}{8n}(D^2-xD)Q_2 .
$$
The sign here uses the norm equation. After expanding at $x=jn$
and giving $x-jn$ weight $-1$, give $k$ and every jet of
$\tau-I_2$ weight 1, each oscillator weight its angular index,
and the $P$ jets weight zero. [raw_rate.py](raw_rate.py) checks
that $Q_2,L$ have weights at most $2,3$, with all oscillator terms
strictly below these bounds. Thus $r^2 Q_2,r^3 L$ are regular series
in $r$ and the unknowns and their Euler derivatives, using the unit
$K$. At the constant state put
$$
 K=1+\epsilon u,\quad Y_c=2T_*/n+\epsilon v,\qquad
 \mathcal E\epsilon=S\epsilon,\quad\epsilon^2=0.
$$
The determinants on $u,v$ at order $\epsilon$, explicit $r$ degree
zero, after dividing both rows by $(jn)^2$, are
$$
 \frac n4 S(S-1)(S-3)
 \begin{cases}
   -(S-2)(5S-3),&g=-1,\\
   3S^2-7S+6,&g=1/2 .
 \end{cases}
$$
See the [linear rows](raw_rate.txt). The first exponent outside
the additive semigroup generated by the positive rational roots
and 1 would have to satisfy the homogeneous linear system.
Consequently for $g=1/2$ all orders are integral. For $g=-1$ only
the additional generator $3/5$ can occur.

## Coefficient checks without differential subtractions

Use the following raw rows with their indicated powers.
$$
 (q,c,m,l)=
 \left(\frac{r^2 Q_2}{(jn)^2},
       \frac{r^4 C_{32}}{(jn)^2},
       \frac{r^4 Q_3}{(jn)^2},
       \frac{r^6 C_{43}}{(jn)^3}\right).
$$
Here $m$ denotes the third row. These powers bound **every**
monomial with $x$ of weight zero.
[raw_clock.py](raw_clock.py) substitutes the free series and
[raw_check.py](raw_check.py) performs the pivots. Truncation is
safe since $\mathcal E$ preserves each power. All coefficient
equations and pivots below refer to these scaled rows. In the code,
$Y$ with an index means a coefficient of $Y_c$.

At order 1 solve $q$ for $K_1$. At order 2 the row $c$ becomes
$$
  -B/2-1/(8n)\quad(g=1/2),\qquad
  -B/2+(3d_0/4-13/2)/n\quad(g=-1).
$$
The first is impossible. The second requires $B=0,d_0=26/3$ by
transcendence. These orders cannot receive nonintegral contributions,
since a positive multiple of $3/5$ is integral first at 3.

At $g=-1$ temporarily keep $z=r^{3/5}$, with indices $(i,j)$
meaning $r^i z^j$. All indices in $0\le i,j\le2$ are unique at
their actual exponents even among **all** nonnegative indices,
since the relation is $z^5=r^3$. Thus reduction modulo $(r^3,z^3)$
computes these coefficients exactly. Solve $q_{ij}$ for $K_{ij}$
in increasing lexicographic order, omitting $(0,0)$. The next
three eliminations use the scaled row $c$ in the following order.

| coefficient of the row | unknown | pivot |
|---|---|---|
| $[rz^2]c$ | $[z^2]Y_c$ | $-9n/100$ |
| $[r^2z]c$ | $[rz]Y_c$ | $-9n/65$ |
| $[r^2z^2]c$ | $[rz^2]Y_c$ | $198n/1175$ |

The remaining equation $[r^2z^2]m$ is
$$
             -224 n^2([z]Y_c)^2/625=0 .
$$
Thus $[z]Y_c=0$ and $[z]K=0$ by $q$. A first nonintegral exponent
would now have to be $3/5$ by the indicial test, impossible.

In the resulting ordinary series solve $q$ at orders 1 and 2
for $K_1,K_2$, with pivots $4/3,16/3$. At order 3, $c$ fixes
$[r]Y_c$ with pivot $8T_*/3$, and $K_3$ has dropped out of $q$.
The [full output](raw_check.txt) gives
$$
 [r^3]q=5A^3/32+\text{a polynomial of degree at most two in }A
                         -2A_0/3 .
$$
All coefficients of the polynomial are scalars. In particular no
free jet enters. This contradicts the different Laurent orders in
$w_0$ and suffices on its own.

For a check against the original quadratic, leave the last equation
unused. The same order of $m$ gives $(18b_{20}+3)T_*/n=0$
and then $l$ gives $-3F/5=0$. Solve $[r^4]q$ for $K_4$ with
pivot $-44/3$. The combination
$$
          [r^4]\left(l-2m/15+4nc/15\right)
$$
equals exactly $\mathcal L$ of Lemma 4, with leading coefficient
$31/30$ in $A$. The comparison includes all the profile terms
in [diagonal.txt](diagonal.txt) and needs no information on
$A_0$ or the remaining free jets.

## Reproduction

Run from the root, separately.

    SW_THREADS=1 swarm/sw run X161 -u swarm/X161/complex_disk.py
    SW_THREADS=1 swarm/sw run X161 -u swarm/X161/compare_disk.py
    SW_THREADS=1 swarm/sw run X161 -u swarm/X161/raw_rate.py
    SW_THREADS=1 swarm/sw run X161 -u swarm/X161/raw_check.py
