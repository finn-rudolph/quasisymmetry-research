# Ordinary curvature poles exclude the first pair too

**Theorem N. CLAIM with internal exact checks.** Under the
[algebraic hypothesis of J](global.md), through level six with all
oscillators, a nonzero tested defect jet requires **no ordinary
curvature pole** on the complex normalization. This includes poles
away from the real solution. The conclusion holds at every tested
level at least six, assuming the hierarchy through that level.
The algebraic hypothesis may again be at one Taylor germ or replaced
by dependence of $k,Dk$ there.

By [L](mixed.md), a nonzero tested jet requires the first oscillator,
so $q=1$. By [M](firstplaces.md) only fast or linear poles could
occur. Assume at least one does. Follow L, writing $g=\alpha$ here
(the letter $g$ in this proof is unrelated to axis length). We have
$B=c_{21}=0$, a real quadratic irrational $g$ from the table there,
and only the corresponding ordinary type. The functions $Kx,Kp,KY$,
$G$ and $f$ are regular at all other ordinary places. At all
logarithmic places over infinity we have $R=1$ and $T\sim t_0 k$.

## Rationality

Use (1) in J to determine $L=np_1/t_0$ from the last line, since
$g\ne-1,1/2$. It is common and real. The nonzero first cosine
has coefficient $Jn A\kappa$ in $\xi$ with $A/t_0$ fixed, so
$t_0\kappa$ is common too. Rotate as in L to obtain
$\rho=t_0/(n\kappa)>0$, $r=\rho/\xi$, $E=\rho^{-2}$, with
$\delta=D/n$ and $\delta \xi=J\xi$. Use $U,V,X$ and the lift
of Section 2 of L, so
$$
 K=g U^2/(n^2 r^2),\qquad Y=gV/(nr),\qquad x=-JnX.
$$
In addition to the second pair from L we have
$$
 nr(a,b)=\mathcal A((J,1)+E r^2(-J,1)),\qquad
 \mathcal A=2g((2g+1)L-2D_0-9g-1)\ne0.
$$
All three series have integral exponents by the same quadratic
gcd as in L. Indeed the leading changes of the indicial rows
vanish identically for $X=1$ and the growing phase, as in J.
At a first nonintegral exponent $s$, the $X$ coefficient vanishes
by Riccati and only the unchanged indicial matrix acts on $U,V$.

The function $\mathcal H=G-a_* K-b_* f$ with the table's constants
in L still has the same cancellation at ordinary poles and satisfies
(3) there, i.e. the Laurent relations of L at infinity. We now use
the constant coefficient as well. After solving $Q,C$ at order two,
the derivative of $h_2=[r^2]n^2r^2\mathcal H$ with respect to
$X_2$ is an invertible element of the quadratic field. The printed
derivatives in [hfast.txt](hfast.txt) and [hlinear.txt](hlinear.txt)
are nonzero. Hence $X_2$ is common and real.

At order three solve Riccati, $C,h_3=E h_1$ for $X_3,U_3,V_3$.
At every integer order $\ge4$ solve Riccati, $Q,C$. These are
unique by the same determinants as in L. All normalized coefficients
are real. This follows also by the reflection $J\mapsto-J$ in
the normalized equations with $B=c_{21}=0$, under which $Q$ is
even and $C$ is even up to an overall sign. The lower rows $Q,C$
involve no higher oscillator. Thus every embedding of the algebraic
field of $K,x,Y$ over $\mathbb C(\xi)$ in Puiseux series at infinity
is identical. The extension is separable, so these three functions
are rational in $\xi$. We have no need for $k$ itself to be rational.
Reality and the coefficient parities give even $K,Y$ and odd $x$
under $\xi\mapsto1/\xi$.

The ordinary value $Y_0$ is common, with $Y-Y_0=O(1/K)$ there.
Indeed $U_2=0$ in L's **ordinary** chart is unchanged by M, and
$nY_0$ is $Z$ from the two fast equations of L, or the printed
$n U_1$ for ordinary case 1 in [mixed.txt](mixed.txt).
Consequently $K(Y-Y_0)$ is regular everywhere ordinary, hence
a real even Laurent polynomial of degree three. Its coefficients
satisfy
$$
 z_j=[r^j]n^3 r^3 K(Y-Y_0),\qquad
 z_j=E^{j-3}z_{6-j}\quad(4\le j\le6).
$$

## Extra information for linear poles

Use [lres.py](lres.py) with the ordinary chart. There $y^2=5/583$.
The two equations $n^2 M_1,n^2\mathcal B_3$ are multiples of
$a(0)$ whose combination eliminating $c_{12}$ is
$34255157266\,a(0)/170246125$. Hence the first cosine vanishes
at each ordinary curvature pole, restricting them to $\xi=\pm1$.
Let $h=1$ or $2$ count the poles in the rational variable $\xi$.
With $X,V$ now the ordinary series, $X_1=V_1=0$ and
$$
 o_2=\frac{n^2}{2y^2}(X_2-V_2)
$$
is common. At each pole the residue of
$K(x-P)\,d\xi/(n\xi)$ is $-2Jo_2/n^2$, using
$d\xi/\xi=-Jn\,dz/V$. At zero and infinity the combined residues
are $2Jg[r^2]U^2X/n^2$ in the logarithmic chart, since the $P$
term is an exact differential. This gives the first identity below.
Writing $\theta=(\xi+\xi^{-1})/2$, the principal part of $K$ at
$\xi=s=\pm1$ if a pole is $-s n^2/(2y^2(\theta-s))$, since $V_1=0$.
Subtract these functions from $K$ to obtain an even Laurent polynomial
of degree two. Comparing the coefficient of $r^2$ gives the second
identity. Thus in the logarithmic chart
$$
 g[r^2]U^2X=h o_2,\qquad
 g[r^4]U^2=gE^2-2h n^4 E/y^2.                                      \tag{4}
$$
Solving $M_2$ for $I_4$ locally at the ordinary pole and using
$N_2$ gives a formula for $n^4$. After this substitution
$\mathcal B_4$ gives a cubic in $c_{12}$ with invertible leading
coefficient. Both the cubic and the expression for $o_2$ are
independent of all oscillators there. We need only these necessary
conditions from the ordinary calculation.

## Exact elimination

[logharm.py](logharm.py) and [elimh.py](elimh.py) implement the
logarithmic lift above and eliminate $I=n I_4$ by $M_2$ with
nonzero numerical pivot. We use $D=L$, $W=n I_2$, $F=n^4$,
$R=X_2$, $C=c_{12}$ as code variables in this section. In the
names below a subscript on a row is order after scaling as in L.
$H_j,Z_j,K_4$ stand for residuals of (3) in L, the $z$ identities
above, and the second equation of (4), respectively.

* **Fast**. Determine $C$ from the two ordinary equations for
  $Z$ as in L. Use orders through five. The equation $Q_3$ is
  $u E+v R+w=0$ with $u,v$ affine functions of $D$. Choose
  constants $\gamma,\eta$ in the quadratic field such that
  $\gamma u+\eta v=1$. Substitute $E=-\gamma w+vT$,
  $R=-\eta w-uT$ with $T$ free. This covers every solution.
  $M_3$ is linear in $F$ with pivot $\lambda(D)$. Temporarily
  take $\lambda\ne0$, eliminate $F$ by cross multiplication in
  $M_4,H_4,Z_4,M_5,H_5,Z_5$. The resulting polynomials have
  degree at most two in $T$. Thus the three-column coefficient
  minors of size three vanish. Divide by $\lambda$ once where
  exact. The rational projection below gives gcd
  $$
  (1560D^2-6320D-18323)^2
  (63844605D^2+3801289070D+6428719931)^7.
  $$
  The second quadratic is proportional to the norm of $\lambda$,
  thus includes the set-aside case. For **each** quadratic take
  the original seven equations in $F,W,T,D,g$ after the affine
  substitution, together with the quadratic and the minimal
  polynomial of $g$. Both rational Gröbner bases are $[1]$ in
  [hfast.py](hfast.py).
* **Linear**. Substitute the ordinary value of $F$ and use the
  first equation of (4) to solve for $R$. The pivot of $E$ in
  $Q_3$ is now $2\mathcal A/3$, nonzero by hypothesis. Eliminate
  $E$ by cross multiplication in $M_3,M_4,H_4,Z_4,K_4$.
  Multiply each by $1,C,C^2$ and reduce by the ordinary cubic
  made monic. Again all size-three coefficient minors vanish.
  For either $h=1,2$ the rational projection gives gcd
  $$
       (1193191 D^2-97221295 D-127407800)^9 .
  $$
  The two roots in the quadratic field are precisely the zero
  of the pivot (excluded) and its field conjugate. At the latter,
  the norms in $W$ of at most eight of the minors have gcd one
  by [hlinear.py](hlinear.py). This excludes both counts.

For the rational projection [matfast.py](matfast.py) uses minors
of $W$ degree below ten and all their shifts by powers of $W$
of degree still below ten. Take each such polynomial and its
multiple by $g$, express in the basis $1,g$, and clear numerical
denominators. This yields rows over $\mathbb Z[D]$ annihilating
$(1,W,\ldots,W^9,g,gW,\ldots,gW^9)^t$. Choose ten pairs three
times by greedy rank at $D=7$ modulo 65521 with three orderings.
This is only row selection. The $20$ by $20$ determinants are
then computed exactly by integer evaluations at zero through the
sum of row degrees, interpolation by forward differences, with
an extra check at $-2$. The above gcds use the three primitive
determinants. A common zero requires these to vanish regardless
of any modular rank drops at other points.

This completes the exclusion. Reproduce separately from the root

~~~sh
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 swarm/X152/hfast.py
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 swarm/X152/hlinear.py
~~~
