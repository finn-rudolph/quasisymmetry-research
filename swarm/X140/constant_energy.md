# Rank one with constant energy is impossible

X140, R21. Written proof, CLAIM pending review, with an exact identity check. Continue with
the strict-extremum pair of [degenerate.md](degenerate.md), (18)–(19), and $\alpha\ne0$.
Here we exclude **every** case with $G=O(\delta^3)$, including nonplanar axes with nonzero
weighted torsion. No positive quadratic defining label is assumed.

The main issue is that the shear in $m'=2\nu y+\alpha$ changes the periodic condition.
The accepted classification for zero shear [379126e2] is a guide to the proof of §§2–3
below. I give the argument with the shear, including its effect on both derivatives in
the complex chart. The last oscillating branch has two tests in §4. For a strict
extremum the first, by a Killing derivative, suffices.

## 1. The moments with shear

Use $k,w,x,y,r,p,q,S,E,V,U$ of [moment.md](moment.md), and $\nu,j,H,T_0,J_1$ of
[degenerate.md](degenerate.md). The trace, binormal and companion computations there
still give $E$ constant and (14). For the companion,
$D_L J_1=AJ_1-2e_0-\alpha J$ now adds $\alpha D_J V$ to the derivative of $B(V)$.
In $D_{J_1}U$ the derivative of $m(wy)'$ now leaves $3\alpha(wy)'$ extra.
Since $D_J V=-4S'-3(wy)'$, the net extra term is $-4\alpha S'$. Thus (20) and (21)
hold with $T=T_0+\alpha S$ in place of $T_0$. Equivalently, with
$$
 a=S',\quad \Phi=a',\quad \Xi=T'+ma'=(\nu H)'-2\nu y a,\quad
 c=-B_3/8,\quad d=C_3/4,\quad g=3D_3/4,\quad k_0=-3A_3/8,
$$
the cubic $P(t)=k_0+3ct-3dt^2/2-gt^3/2$ satisfies
$$
    \nu\Phi=P'(m)/3-g\nu^2/2,\qquad
    \nu\Xi=P(m)-(d+gm)\nu^2/2 .                                  \tag{22}
$$
These equations and the formula for $\Xi$ have no explicit shear. The derivative
of $m$ still does.

If $w$ were constant, $E$ constant would make $y$ constant. A nonzero constant
torsion would give a nonclosing helix (the constant vector $y e_0+k e_2$ has
nonzero projection on the tangent), and $y=0$ gives $\alpha=0$. Since $y$ cannot
vanish identically by (19), work on a real analytic arc with $w'y\ne0$. There
$r>0$ and the energy constraint defines $h$ by
$$
 x'=(2y-h)y-w/4,\qquad y'=(h-2y)x,\qquad (2wy)'=hw'.
$$
As before $S=rh+wy/2$, $a=rh'$, $H=2E^2-hS$. Consequently
$$
             \nu\Xi=-2\nu^2[xH+(rh+Ey)h'].                       \tag{23}
$$

## 2. Nonconstant $P$ would give an algebraic trajectory

Suppose $n=\deg P$ lies in $\{1,2,3\}$. We adapt the algebraic dimension argument of
[X62](../X62/lane/result.md), [review verdict 2](../X62/REVIEW.md). All fields of
functions below are fields of meromorphic germs on the arc over $\mathbb C$. Degrees
at infinity are leading exponents in algebraic Puiseux expansions, with degree
$-\infty$ for zero. We use the classical characteristic-zero Newton–Puiseux theorem
over the algebraic closure of the field of other independent variables. Derivatives
in those variables act on coefficients, and differentiation in the large variable
lowers degree by at least one. This follows also by uniqueness of derivations extended
through separable algebraic extensions.

**First dimension bound.** Write $z=x+iy$, $x-iy=r/z$. If $rh+Ey$ vanishes
identically, $h$ is rational in $\nu,z$ and the derivatives of these two are in that
field. Then (22),(23) make $m$ algebraic there. Otherwise
$$
 h'=D=-\frac{xH+Q}{rh+Ey},\qquad
 Q=\frac{P(m)}{2\nu^2}-\frac{d+gm}{4}.
$$
On rational functions of $\nu,z,m$ differentiation is $X_0+hV_0$ where
$V_0=iz\partial_z$, $X_0$ independent of $h$, since
$z'=i(h-2y)z-w/4$, $\nu'=-2x\nu$ and $m'=2\nu y+\alpha$. The compatibility
equation
$$
             r[(X_0+hV_0)D+D_hD]+r'D=\Phi                        \tag{24}
$$
makes $h$ algebraic over $\mathbb C(\nu,z,m)$. Indeed $D=xh+O(1)$ as an
indeterminate $h$ grows, giving leading term $-ryh^2$.

If $\nu,z,m$ were independent, take a place over $m=\infty$ with coefficients
algebraic in $\nu,z$. Bounded $h$ would make the three velocities bounded and
preserve boundedness under differentiation, impossible by (22),(23). Let
$h\sim Bm^b$, $b>0$. In (24) divided by $r$ the leading candidates are
$-yh^2$ and $-rQ^2/(rh+Ey)^3$. All others have degree at most
$\max(b,n-b,n-1)$. Indeed split $D$ into $xh$, a bounded rational term independent
of $m$, and $-Q/(rh+Ey)$. At fixed $h$, $(X_0+hV_0)Q$ has degree at most $n$
and the derivative of the denominator has degree at most $b$. In particular the
constant shear in $X_0m$ costs nothing here. Since $\max(2b,2n-3b)$ exceeds that
bound for $1\le n\le3$, the balance requires
$$
             b=2n/5,\qquad B^5=-([m^n]Q)^2/(r^2y),
$$
where the numerator means the square of the leading coefficient of $Q$.
Hence $V_0 B\ne0$ as $V_0y=x$, so $h'$ has degree $2b$ and leading coefficient
$B V_0B$. But $D$ has degree at most $\max(b,n-b)<2b$. This proves that the
whole state has transcendence degree at most two.

**Second dimension bound.** Assume $m,w$ independent. The state is algebraic over
their field. Set $Y=2wy$, $N=w'$, $\zeta=m-i/w$ in this subsection only.
Then $N^2=4w^2r-Y^2$, $w=4(E-r)$. A dot denotes $d/dr$ along the solution,
so $h=-\dot Y/4$ and
$$
 \frac{d}{dr}=\partial_r+e\,\partial_\zeta,\qquad
 e=e_0-4\alpha/N,\qquad e_0=-4(Y/N+i)/w^2.
$$
Put $A=-iN r\ddot Y$ and $J=32E^2+\dot Y(Y-r\dot Y)+A$. Then
$16a=iA$, $J=16(H-ia)$, and (22) becomes
$$
 \dot A=64i\Phi/N,\qquad
 \dot{(J/w)}=-\frac{64}{N}\{wP(\zeta)+(2i/3)P'(\zeta)\}
                         +i e_0 A .                              \tag{25}
$$
For the second equation use $T'+\zeta a'=wP(\zeta)+(2i/3)P'(\zeta)$ by
expansion, and $T+\zeta a=J/(16w)+\alpha S$. Differentiating $\alpha S$ cancels
the $-4\alpha/N$ in the coefficient of $iA$. Thus **the left side uses $e$,
the right side uses $e_0$**.

Take a place over $m=\infty$ with coefficients algebraic in $r$. Here $Y$
has a pole, since otherwise $N,r',m',z,1/z$ would be bounded. Differentiation
would preserve boundedness, $z'$ would bound $h$ and (22),(23) would disagree.
By complex conjugation of this real trajectory we can choose $N/Y\to i$.
In terms of $\zeta$ write $Y\sim D_*(r)\zeta^\ell$, $\ell>0$. The norm
identity gives $e_0\sim8ir/Y^2$ and $\deg e<0$. Hence the dot never raises
degree and acts at the leading degree by ordinary coefficient differentiation.
These two properties and the indicated asymptotic for $e_0$ are the properties
of the chart velocity used below.

At degree $2\ell$, $A,J$ have coefficients $rD_*D_*''$ and
$D_*^2(rD_*'/D_*)'$ (here primes on coefficients mean $d/dr$). Both have
degree at most $2\ell$, so (25) forces $3\ell\ge n$ and
$rD_*D_*''$ constant since $\deg(\Phi/N)\le n-1-\ell<2\ell$. If this
constant is zero, $D_*=s+t r$. Otherwise $D_*D_*''$ is a nonzero constant
over $r$. At a finite nonzero point an algebraic solution has no poles and
no zeros. At a zero the required leading power would be one, whose second
derivative vanishes, and higher powers give product tending to zero.
At zero and infinity the leading power must be $1/2$ by the same balance.
A finite nonzero leading value at zero would require a term of exponent one
to contribute a nonzero second derivative, and linear growth at infinity
would require an exponent-zero term to do so. The other exceptional powers
also fail by their orders. Thus $D_*^2/r$ has no pole on its compact
algebraic curve, giving $D_*=s\sqrt r$.

For the affine shape the leading coefficient of $J$ is $st$, for the
square-root shape it is zero. Equality $3\ell=n$ in (25) would make the
derivative of this coefficient divided by $w$ (that is, $(st/w)'$ or zero)
a nonzero constant times $w/D_*$. The double pole at $r=E$ if $st\ne0$,
and otherwise the vanishing left side, exclude equality. Thus $3\ell>n$
and $st=0$, leaving $D_*=c_* r^\lambda$ with $\lambda=0,1,1/2$ and
$c_*\ne0$.

**The affine alternatives.** Factor $Y=U+Vr$ with $UV=-32E^2$, choosing
$U\sim Y$ for $\lambda=0$ and $Vr\sim Y$ for $\lambda=1$. Put
$Z=U-Vr$, $B=Z^2\dot U/U$. Direct differentiation of the factorization gives
$\dot Y=V+B/Z$, $\ddot Y=\dot B/Z-YB^2/Z^4$, hence
$$
 A=r\frac{N/i}{Z}\left(\dot B-\frac{Y}{Z^3}B^2\right),\qquad
 J=A+B-rB^2/Z^2 .
$$
Here $B=0$ identically would contradict (25). Its degree $s$ is less than
$2\ell$ since $U$ has constant leading coefficient in $r$. At degree $s$,
$A,J$ have coefficients $\epsilon r B_0'$ and $B_0+\epsilon r B_0'$,
with $B_0$ the leading coefficient of $B$ and $\epsilon=1,-1$ respectively.
Both have degree at most $s$. The second equation of (25) forces $s\ge n-\ell$.
The first gives $(rB_0')'=0$ and therefore $B_0$ constant, since $dr/r$
has no algebraic primitive by its residue. The second then requires $s=n-\ell$
and $(1/w)'$ a nonzero constant times $w/r^\lambda$, impossible at $r=E$.

**The square-root alternative.** Now use $Z=Y/\sqrt r$, $B=Z\dot Z$,
$j_*=N/(iY)\to1$. Here $j_*^2=1-4w^2/Z^2$, $\deg B<2\ell$, and
$$
 \begin{aligned}
 A&=j_*(-Z^2/4+rB+r^2\dot B-r^2 B^2/Z^2),\\
 J&=32E^2+(1-j_*)Z^2/4+j_*(rB+r^2\dot B)-(1+j_*)r^2 B^2/Z^2 .
 \end{aligned}
$$
These follow by substituting $Y=\sqrt r Z$ and using $\dot{(Z^2/4)}=B/2$.
The bounded terms have $(1-j_*)Z^2/4\to w^2/2$ and $ie_0 A\to2$. If
$s=\deg B>0$, $s\ge n-\ell$, the first equation of (25) at degree $s$
gives
$$
              \mathcal D B_0=(rB_0+r^2B_0')'-B_0/2=0 .
$$
Indeed isolate $A+Z^2/4$ before differentiating. This Euler operator has
exponents $-1\pm1/\sqrt2$ at $r=0$, so has no nonzero algebraic kernel.
If $n-\ell>0$, (25) would require such an $s$. Therefore $n-\ell\le0$
and $B$ is bounded, including the possibility $B=0$. At degree zero the first
equation gives $\mathcal D B_0=4w$ for the constant coefficient, since
$(w^2/2)'=-4w$. The unique algebraic answer is $B_0=32E-32r/7$. The constant
coefficient in $J$ is then
$J_0=32E^2+w^2/2+rB_0+r^2 B_0'$, with $J_0(E)=384E^2/7\ne0$.
But at degree zero the second equation of (25) would equate $(J_0/w)'$,
with a double pole at $E$, to $2$ plus a constant times $w/\sqrt r$.
This excludes the last shape, proving that $m,w$ are algebraically dependent.

On the real arc use $m=m(\nu)$ algebraic. The energy equation gives
$$
          (\nu')^2+(m_\nu\nu'-\alpha)^2=4E\nu^2-\nu .
$$
Its leading coefficient is positive there. Thus $\nu'$ is algebraic over
$\nu$, as are $x,y,h$ and the rest of the state.

## 3. No pole of $S$

We show $S$ has no pole on the compact algebraic curve of these functions,
adapting [X62 review, verdict 3](../X62/REVIEW.md). Write $\omega_*=dw/w'$
for the meromorphic time differential. At a point where it is holomorphic
use the possibly ramified primitive $t=\int\omega_*$ vanishing there. A pole of
$S$ would give $\Phi=S''$ a pole of order strictly greater than two in $t$.

* If $w$ is finite nonzero then $x,y=O(1+|t|^{-1+\epsilon})$ for some
  $\epsilon>0$ by Puiseux expansion and the energy. Hence $m'=2y/w+\alpha$
  is integrable, so $m$ and $\Phi$ are bounded.
* If $w\sim C t^{-j}$, $j>0$, then $x\sim-j/(2t)$ and
  $y=O(|t|^{-\max(1,j/2)})$. Again $m$ is bounded, giving
  $\Phi=O(|t|^{-j})$. For $j>2$ the energy and the formula for $S$ give
  $y^2\sim-w/4$, $S\sim-w y/4$, whose second derivative has strictly
  higher pole order than $j$. This covers every $j$.
* If $w\sim C t^j$, $j>0$, then $x\sim j/(2t)$,
  $y\sim\epsilon i x$, $m\sim-\epsilon i\nu$, $\epsilon=\pm1$.
  Both $\Phi$ and $T'$ are $O(|t|^{-j})$ by (22) and
  $\nu T'=k_0+2mc-d(m^2+\nu^2)/2$. For $j>2$ one obtains successively
  $h=2y+y'/x\sim\epsilon i(j-1)/t$,
  $S\sim\epsilon i E(j-1)/t$, $H\sim E(j-1)^2/t^2$ and
  $T\sim E j(j-1)\nu/t^2$. The additional $\alpha S$ is lower order.
  This contradicts the bound for $T'$.

At a pole of $\omega_*$, arclength differentiation does not increase pole
orders, and $x$ is bounded. Bounded $w$ gives bounded $y,S$. For a pole of
$w$ one has $y^2\sim-w/4$, $S\sim-wy/4$, and $m'\to\alpha\ne0$.
A simple pole of $\omega_*$ would give $dm$ a nonzero residue. At a higher
pole take a scaled negative power $v$ of a uniformizer such that $v'\to1$.
Then $m\sim\alpha v$ and $w\sim C v^j$, $j>0$. Thus
$h\sim3y$, $H\sim-3w^2/16$ and
$$
   \nu\Xi=\nu[(\nu H)'-2\nu y S']=O(1/v).
$$
This contradicts (22), since $P(m)$ diverges and the correction there has
smaller degree. In particular, at this step the shear simplifies the argument.

It follows that $S$ is constant and hence $h$ constant on the arc,
$2y=h+D\nu$ for constant $D$. The first equation of (22) now says
$c-dm-g(m^2+\nu^2)/2=0$. A nonzero constant $c$ alone is impossible.
For $g=0,d\ne0$, $m$ would be constant while
$m'=\alpha+\nu(h+D\nu)$ cannot vanish identically. For $g\ne0$,
$(m+d/g)^2+\nu^2=C_*>0$ is constant. Differentiation and squaring give
$$
 (C_*-\nu^2)[\alpha+\nu(h+D\nu)]^2
       =\nu^2[4E\nu^2-\nu-\nu^2(h+D\nu)^2] .
$$
This cannot hold as a polynomial identity in the nonconstant $\nu$, by the
constant coefficient. Thus the initially assumed nonconstant $P$ is impossible.

## 4. Two obstructions on the remaining oscillating branch

Now $c=d=g=0$. By (22), periodicity gives $S$ constant, and then $h,H$
constant on a moving arc. The identities for this constant $h$ extend around
the axis by analyticity. Since $\nu T'=k_0$, periodicity gives $k_0=0$.
Then $H=0$ by $T=\nu H+\alpha S$ and variation of $\nu$. In particular
$P=0$ and $G=O(\delta^4)$. The first integral $D=2wy-hw$ and $hS=2E^2$ give
$$
 h\ne0,\quad D=8E^2/h-4Eh,\qquad
 (w')^2=-w^3+(4E-h^2)w^2-2hDw-D^2 .                              \tag{26}
$$

### Short proof for a strict extremum or a nontrivial germ of $W$

The following observation also underlies [resonance4.md §4](resonance4.md).
The constant-$h$ equations give a Euclidean Killing field $K$ whose
restriction to the orbit is $J+h e_0$, where $J=k e_2$. Indeed
$$
            V_*=(w/2-E)e_0+k'e_1+k(y-h)e_2
$$
has zero derivative by the Frenet equations, and
$(J+h e_0)'=-V_*\times e_0$. Thus take the linear part of $K$ to be
$v\mapsto -V_*\times v$ and match the value at one point. As
$D_L J=(DB)J$ and $D_L e_0=(DB)e_0$ on the orbit, $[K,B]$ vanishes
there. The single-valued function $Q=K\cdot B-h$ is harmonic (the
Euclidean Laplacian commutes with $K$ acting on the potential), and
$$
        [K,B]=\nabla Q,\qquad KX=B(Q),\qquad
        KG=2B^2(Q)+\nabla Q\cdot\nabla F .
$$
The first equality follows by skew symmetry of $DK$ and symmetry of
$DB$, the others by differentiating $F,G$. Thus $Q$ has order at least
two along the orbit. If its first nonzero transverse homogeneous term
has degree $j$, that term is planar harmonic and the first term of
$KG$ is its normal derivative times $2k$, of degree $j-1$, nonzero
and planar harmonic. Here $B$ preserves transverse order, so $KX$
has order at least $j$. If $Q$ vanishes identically, $KG=KX=0$.

In (18) $G$ is a fixed analytic function of $X,Y$, and $KY=1$ on
the axis. If some term involves $Y$, let $d\ge4$ be the first such
degree. In $KG=G_X KX+G_Y KY$ the first summand is of order strictly
above the leading degree of $KG$, or zero. Thus $Q$ cannot vanish
identically, $j=d$, and the same nonzero homogeneous polynomial of
degree $d-1$ in $X_1,Y_1$ must be harmonic for every normal metric
$$
      \partial_X^2+2m\partial_X\partial_Y+
                      (m^2+\nu^2)\partial_Y^2 .
$$
Two nonproportional positive metrics suffice to rule this out. Make
one the identity and diagonalize the other by a common linear change.
Both pure second derivatives must vanish, impossible in degree at least
three. The metrics cannot all be proportional because $\nu$ varies.

Hence $G$ depends only on $X$. This already contradicts a nontrivial
germ of $W$. For a strict extremum, (18) now gives $\Psi_Y(0,Y)=0$
for all small $Y$, also impossible. This finishes the proof in either
application. The following second proof additionally works with only
the specified fourth-order jet of $G$.

### Fourth-order test

**The bi-Laplacian.** I obtain the on-axis identity
$$
                      \Delta^2 G/4=-4E x(3h^2-14E).               \tag{27}
$$
Here are the derivation and reproducible algebra for this step. Use $A=D^2\chi$,
$C=D^3\chi$, $K=D^4\chi$ in the Frenet frame. All indices run from 0 to 2 and
repeated indices are summed. Applying $\Delta$ to (11), with $\Delta A=0$,
gives
$$
 \Delta^2 G/4=2(|C|^2)'+10 A_{ij} C_{ipq} C_{jpq}
                       +4 A_{ij} A_{pq} K_{ijpq}.
$$
Indeed $\Delta V=2|C|^2$, $\Delta U=6A_{ij} C_{ipq} C_{jpq}$, and
$2A_{ij}(D^2V)_{ij}$ gives the remaining contractions.
To evaluate them let $M\cdot D$ for a covariant tensor insert $M$ into
each slot in turn and sum, and let $\dot D=D'-\Omega\cdot D$. Take $C$ and
$D_0=D^2(F/2)$ from §2 of the moment proof. Then
$$
 \begin{aligned}
 K_{0ijk}&=\dot C_{ijk},\qquad R=D^3(F/2)=\dot C+A\cdot C,\\
 k K_{1ijk}&=-\dot R_{ijk}-(A\cdot R)_{ijk}
                     -\sum_{\rm cyc(i,j,k)}(D_0)_{ip} C_{pjk},\\
 K_{2222}&=-K_{0022}-K_{1122}.
 \end{aligned}
$$
In the second row the prefactor $k$ denotes curvature. This row is precisely
$D^3(G/2)=0$ by the product rule. These entries and symmetry specify all of $K$.
Substitute $k'=kx$, $x'=(2y-h)y-w/4$, $y'=(h-2y)x$ first, then
$x^2=E-w/4-y^2$ and $y=(h+D/w)/2$ with (26). The contractions reduce to
$$
 \begin{aligned}
 8|C|^2&=288E^2-96Eh^2+400Ew+30h^2w+75w^2,\\
 A_{ij} C_{ipq} C_{jpq}&=-wx(8E+4h^2+15w),\\
 4 A_{ij} A_{pq} K_{ijpq}
    &=x(56E^2-12Eh^2-120Ew+25h^2w+75w^2).
 \end{aligned}
$$
These yield (27). [rod_trace.py](rod_trace.py) performs these index sums,
checks overlaps of the fourth-jet formulas and the traces, and checks (27) by
exact rational operations. [Output](rod_trace.txt). The only divisions for
the specialization require $k h\ne0$, as established above.

**Comparison with the invariant quartic.** By (18) the physical leading
quartic, allowing zero, is a constant-coefficient form
$\sum_{i=0}^4 b_i X_1^{4-i}Y_1^i$. Because all lower derivatives vanish, the
tangential slots of the fourth derivative vanish. Thus the square of the
normal Laplacian in (21) gives, with $n_*=m^2+\nu^2$,
$$
 \frac{\Delta^2 G}{4w^2}
  =6b_0+6m b_1+(2n_*+4m^2)b_2+6m n_* b_3+6 n_*^2 b_4.              \tag{28}
$$
But $m$ is transcendental over $\mathbb C(\nu)$ on this branch. Indeed
$$
  (\nu')^2=R(\nu)=4E\nu^2-\nu-\nu^2(h+D\nu)^2,\qquad
  m'=\alpha+h\nu+D\nu^2 .
$$
Here $D\ne0$ since at $D=0$ the equation for $w'$ would have at most one
positive turning value. The polynomial $R$ is squarefree. Zero is simple,
and the minimum and maximum of positive nonconstant periodic $\nu$ are
distinct simple roots (a multiple root would require infinite travel time).
This accounts for three simple roots of the quartic.

If $m$ were algebraic, the differential
$(\alpha+h\nu+D\nu^2)d\nu/\sqrt R$ would have an algebraic primitive.
Taking the field trace divided by the extension degree gives a primitive
already in $\mathbb C(\nu,\sqrt R)$, since differentiation commutes with
conjugation in characteristic zero. Taking the odd part under $\sqrt R\mapsto
-\sqrt R$ then gives a primitive $f(\nu)\sqrt R$ with $f$ rational. Thus
$$
                 R f'+R'f/2=\alpha+h\nu+D\nu^2 .
$$
At a finite pole of $f$ away from the roots the derivative term dominates.
At a root a pole of order $j$ gives nonzero coefficient proportional to
$1/2-j$. Thus $f$ is a polynomial, and for $f\ne0$ the left side has
degree $\deg f+3$, impossible. This proves transcendence.

The left side of (28) is algebraic over $\nu$ by (26),(27). Comparing powers
of $m$ in descending order thus gives $b_4=b_3=b_2=b_1=0$. The remaining
constant is zero by evaluating at a turning point $x=0$. As $x$ does not
vanish identically, (27) forces $h^2=14E/3$.

**Spatial closure excludes that value.** The constant vector
$$
             (w/2-E)e_0+k'e_1+k(y-h)e_2
$$
has zero derivative by the Frenet equations and the constant-$h$ equations.
Pair with the tangent and integrate around the closed curve. This gives
$\langle w\rangle_L=2E$. Write $v=w/E$ and use time $\sqrt E L$.
With $h^2=14E/3$, (26) becomes
$$
             (v')^2=-v^3-2v^2/3+64v/3-512/21 .
$$
The cubic is negative on $[0,1]$, being increasing there and negative at one.
Thus $1<v\le4$, the upper bound from the energy. Differentiating this equation
off the turning points and extending by continuity gives
$2v''=-3v^2-4v/3+64/3$. Period averaging with $\langle v\rangle=2$ gives
$\langle v^2\rangle=56/9$. But $(v-1)(v-4)\le0$ gives
$\langle v^2\rangle\le6$. This contradiction finishes the constant-energy
exclusion.

### Further check of (27)

[rod_frenet.py](rod_frenet.py) derives the same identity with the scalar
Frenet computation of [mixed.md, §3](mixed.md). It solves the harmonic
recurrence through potential degree five with both free harmonic quintic
coefficients retained. It checks $G$ through degree three before taking
the square of the planar Laplacian on its degree-four term. In these
coordinates no other metric term can lower degree by four.
[Output](rod_frenet.txt). Replay with
`SW_THREADS=1 SW_TIMEOUT=120 swarm/sw run X140 swarm/X140/rod_frenet.py`.
