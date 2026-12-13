# Ordinary places with the first oscillator present

**Lemma M, CLAIM with internal exact checks.** Use the disk hypotheses
of [Theorem J](global.md) at levels through six, with moving $k$
algebraic over $u$ at one Taylor germ, and a nonzero first oscillator.
Use Theorem J's notation and $a,b$ for this pair. By [H](vanish.md)
and [I](poles.md) all logarithmic places are divergent $R=1$.
Write
$$
 f=K(1+x^2/n^2)+1/K,\qquad d_0=2-4b_{20}+2b_{02}-\mathrm{pp}.
$$
At ordinary places, i.e. over $0<|u|<\infty$, we have these bounds.

1. At $k=0$ the functions $Kx,Kp,KY,G$ are regular.
   For a local $j^2=-1$, $x\sim jn/K$. Unless $f$ is regular
   there, necessarily $d_0=33/16$, $I_2=B=0$, $a\to-23jn/8$,
   $Y\sim n/K$.
2. At finite nonzero $k$, $G$ is regular. If $x,p$ or $Y$ has
   a pole, all three do, and necessarily
   $$
   d_0=3,\qquad B=c_{21}=0,\quad K\to4I_2^2,\quad
   p\sim x,\quad Y\sim-jx,\quad G\to0,\quad a\to-4jn .
   $$
3. At $k=\infty$ only fast and linear tilt with bounded spin remain,
   with the same $d_0,\Delta,C_0$ restrictions as in
   [X152 Theorem L](mixed.md), $B=c_{21}=0$. In particular the
   two exceptional cases of parts 1 and 2 are incompatible with
   the presence of **any** ordinary curvature pole.

These are necessary conditions, not constructions. We give details of
the changes in the proofs of [X87's zeros](../X87/zeros.md) and
[poles](../X87/poles.md), [X151's Theorems D](../X151/zero_places.md),
[H](../X151/infinity.md) and the intervening
[Lemma C](../X151/finite_poles.md) and
[Lemma E](../X151/pole_edges.md). Use the same six reduced rows as
in [Theorem L](mixed.md), $Q,C,M,N,A_{42},\mathcal B$. A signed
chart uses a local $j^2=-1$ unrelated to the logarithmic sign.
All oscillators and their arclength derivatives are bounded.

## Steep poles and zeros

Here is a shared replacement for the most sensitive test at both ends.
Suppose for $m>1$ at a pole or $m<-2$ at a zero that
$$
 P\sim y k^m,\quad x\sim m y k^m,\quad p\sim (1+m)y k^m,
 \quad Y\sim -jp,\qquad G/K\to g_*.
$$
In the zero case assume also $B=I_2=0$. Then
$q_*=p-jY=G/(p+jY)$ has order bounded by $k^{2-m}$, allowing
zero amplitude. Use weights $r$ on $k$, $s$ on $x$, $(1+i)s$
on $D^ip$, $2r+(i-1)s$ on $D^iq_*$. For $Q,C,\mathcal B$ use
$d=2,3,8$ respectively. The bounds $2r+ds$ are checked at
$(s,r)=(1,0),(1,1)$, and with $B=I_2=0$ also at $(2,-1)$.
The two open sectors $s>r>0$, $s>-2r>0$ have exactly the same
leading polynomials. The oscillators drop out. Use leading jets with
the powers of $y$ removed ($y^d$ overall), starting at $m,1+m$,
$g_*/(2(1+m))$ for $x,p,q_*$ and using respective derivative
multipliers $(1+i)m,2-m+im$ for jets of $p,q_*$. The rows are
affine in $g_*,d_0$ and their augmented determinant in the order
of [fpoles.py](fpoles.py) equals
$$
 -\frac{6j}{5n^2}m^7(m+1)(3m+2)(5m+2)(7m+4)
                 (11m^2+28m+8).
$$
There is no rational root in either range. This calculation replaces
the last signed $W$ test of X87, whose use unchanged would be
unjustified in the presence of the first oscillator.

We explain why we reach those hypotheses. The initial Riccati equation
is unchanged and the $Q_2$ change is $2(ap+bn)/3$. In the initial
eliminated tilt chart the possible fast orders for $x,P$ and their
ties in X87 are unchanged. In particular, in a tie $x,P$ of exponent
$m$ with $Y$ as large as $k^{2+2m}$, the first change has exponent
at most $|m|$ in the divergent variable. For the raw $C_{32}$
change use the monomial bound from
$$
 \delta C_{32}=\delta C+\frac{K}{8n}
       (D^2+xD-5(x^2+n^2))\delta Q,\qquad
 \delta C=a pY-\tfrac{17}{12}anp/K-\tfrac34 a DY
             +O(1+|p|+|Y|+|1/K|).
$$
These are below the eliminated initial tests of degrees six and eight
in the large amplitudes, including the $K$ powers coming from
$Y=T+n/K$. The intervening spin tests using $Q_2$ before signed
cancellation have growing weights at least twice that of $p$.
For comparison when $P$ grows faster than $x$ at a zero, $P$ of
exponent $m<-2$ has weak $Q_2$ weight $-4m$ there and the
shifted test for $x-jn/K$ of exponent $d\in(-2,0)$ has weight
$-3m-d$, both larger than $-m$.

More explicitly the signed reduction of X87 uses
$R=(p+jY)/n$, $\mathcal G=G/n^2$, shifted $s=x/n-j/K$ and
$\dot{}=D/n$. Solve $Q_2$ for $\ddot{\mathcal G}$ before forming
$C_{32}$. [signedbounds.py](signedbounds.py) does this with the
oscillators and gives the [full change](signedbounds.txt). If $R$
has positive divergent weight $t$, assigning at most $t$ to $s$
and differentiation and at most $2t$ to $\mathcal G$, the changes
to $Q_2$ and this reduced $C_{32}$ have weights at most $t,2t$
for $k^{-1}$ of weight one and $t\ge2$, or $k$ of weight one and
$t\ge1$. Thus in X87's equal fast and faster-speed zero tests the
changes are strictly below even the final weights $2t-2,3t-2$
for $t>2$. In particular at the equal tie $B=I_2=0$ by reality
and $G=O(K)$ before the replacement test above. At the faster
speed there is already a contradiction from the two signed equations.
At infinity the signed tests before the replacement use at least
$2+2t,2+3t$ in the unbounded-tilt case with $t>1$. In the
bounded-tilt case $t>1$ the same changes are below the respective
$2+2t,2+3t$ tests on the small signed component.

For the converted tests at infinity multiply the reduced $C_{32}$
by $R^3$ and separate the coefficients of $1,j$ as in X87. At
$P,x=O(k^t)$, $Y=O(k^c)$ and $D$ of weight $t$, take first
$c=t+1$. The signed change has weight at most $2c$, hence the
converted change at most $5(t+1)<8t+6$ there. For bounded $x$,
$0<t<1$, $c=1$, the coefficient of $j$ changes by weight
at most $4+t<4+2t$. For $t=1$, $0\le c\le1$, the coefficient
of $1$ changes by weight at most $4+c<5+c$, and the other
coefficient at $c=1$ by at most five. These follow by the affine
endpoint bounds in signedbounds.txt. This transfers the X87 tests
needed here, using only the first two signed equations before the
replacement. The all-bounded case is impossible at an ordinary pole
since the logarithmic derivative of an algebraic pole diverges.

## Remaining curvature zeros

The weak orders $x,P,Y=O(1/K)$ now follow. For $Q_2,C_{32},Q_3$
with respective weights $w=8,10,14$ in $k^{-1}$, the changes
have weights at most $w-6$. Thus the two alternatives at the end
of X87's zero argument apply. Follow [X151 Theorem D](../X151/zero_places.md),
writing $\beta_*=\lim KY/n$, $q_*=p-jY$ and $s=x-jn/K$.

* For $\beta_*\notin\{0,1\}$ the proof through $q_*=O(k^2)$
  and regular $G$ is unchanged. In the second residue case
  $m=\beta_*-1\ne0$, $x\sim(1+2m)jn/K$ in the sense of a leading
  coefficient, $P\sim-mjn/K$. The weight $w-4$ argument gives
  $B=I_2=0$ and the indicial test strictly below loss six gives
  $q_*=O(k^4)$. Now take also $C_{42}$ with $w=16$. In each
  row the terms independent of $q_*$ vanish identically above
  weight $w-6$ after this specialization. At $w-6$ put
  $a(0)=jn A$, $q_*/k^4\to jn Z$, $D_*=d_0-2$.
  The augmented determinant of $Q_2,Q_3,C_{32},C_{42}$ in
  $A,D_*,Z$ is $196608 m^{11} n^{16}(m+1)^4$, excluding this
  residue. For the first residue $s$ is bounded by the same
  shifted Riccati argument as in Theorem D.
* For $\beta_*=0$ the bilinear test through $G=O(1)$ remains
  valid since it uses weight strictly above $w-4$. A pole of
  $s$ could only occur with the large component $R=p+jY$ of order
  $k^{-m}$ for $0<m<2$ and opposite sign $x\sim-jn/K$
  (now using the sign for that component). In that case X151's
  shifted variable $x+jn/K$ is asymptotic to $2R/m$. Their tests
  through $I_2=B=0$ use weights at least $w-6+m$ and stand.
  The next independent bound at $q_*=0$ is still $w-8+m$
  by the endpoint checks below, so the bilinear test applies through
  $q_*=O(k^4)$. Normalize the leading coefficient of $R$ to $jn$
  by dividing out its nonzero amplitude, doing the same in $Z$.
  The leading forms are linear in that common scale. With
  $A,D_*,Z$ as above, the augmented determinant in
  $Q_2,C_{32},Q_3,C_{42}$ is
  $$
   \frac{48 n^{16}}{5m}
   (m-4)(m-1)(m+2)^2(m+3)(m+6)(m^2+6m-18).
  $$
  At the sole rational root $m=1$ take $Q_2,C_{32},C_{42},C_{43}$
  instead. The determinant is $-7185024 j n^{17}/25$.
  For this last row $w=14$. This proves enough for regular $f$
  without claiming bounded $p,Y$ here.
* For $\beta_*=1$ use $V=Ds-s^2-n^2=2jnq_*/K$ and the
  triangular reduction of Section 2 of X151 Theorem D. In the
  weight-zero part of the substitution for $DV$ one adds $a/6$.
  The weight bounds and top coefficients used through regularity
  of $V$ are unchanged. If $s$ still has a pole of exponent
  $0<e<2$, the tests at weights $2+e,3e$ still give $B=I_2=0$,
  $V\to0$, and the open weights through $V=O(k^e)$ agree.
  Set $Z=\lim jsV/n$, hence $DV=-sV+o(1)$. The final scaled rows
  give
  $$
     8Z-2D_*-3-A=184Z-16D_*-45-14A
       =572Z-62D_*-129-40A=0.
  $$
  Thus $A=-23/8,\ D_*=1/16,\ Z=1/32$. In either case
  $G=O(1)$ by the expression in terms of $V$.

See [residues.py](residues.py), [output](residues.txt) for the
first two cases. The signed substitution uses $Y=j(q_*-p)$.
In the second case weights of $D^i p,D^i q_*,x+jn/K$ are
$m+2i,-4+2i,m$. The bounds at $m=0,2$ certify the leading
polynomials at $m=1$ as valid throughout the open interval,
with symbolic derivative multipliers for general $m$.
[zslow.py](zslow.py) checks the third case directly including
the triangular substitutions and analogous endpoint tests in
the $(e,\gamma)$ diagram of X151, $\gamma$ the weight of $V$.
[Output](zslow.txt). Since $x=jn/K+O(1)$ suffices for regular $f$,
this proves part 1.

## Finite nonzero curvature

The original $Q_2$ changes by $2(ap+bn)/3$. This is lower weight
throughout [X151 Lemma C](../X151/finite_poles.md). In its reduced
tests for a pole in $G$ with $p\sim x$ the solve for $D^2p$
changes at weight zero, three below its bound. The $C_{32}$ change
at $Y$ of weight $c\in[0,1]$ has weight at most three against
$4+c$ and the raw $Q_4$ change at $c=0$ has weight nine against
ten. The particular row starts at weight at most twelve before
substituting $D^2p$, so its changes from the solve have weight at
most nine too. See [ftilt.txt](ftilt.txt). Thus $G$ is regular.
For bounded $x$ with $p,Y$ unbounded, the first correction to $G$
in $k-k_0$ is as in [Lemma E](../X151/pole_edges.md) since the
new $Q_2$ term has lower weight than $Dp$. With $p$ of positive
pole exponent $a_*$ the new terms in the solved angular acceleration
$D^2 W$ of that lemma have weight at most $2a_*+2$ against
$3a_*+3$ even for $G$ vanishing, by the explicit change in
[fpoles.txt](fpoles.txt). Thus these poles are impossible.

At an $x$ pole we have $p\sim x$, $Dx/x^2\to1$, $Y\sim-jx$.
Evaluate the six reduced rows with the signed weights of Lemma E,
$D^i p,D^i q_*$ of weights $1+i,-1+i$ in $x$. The scaled jets
of $p$ tend to $i!$ and those of $q_*$ start at $G(0)/2$ with
successive multipliers $i-1$. In fpoles.txt the six leading values
give a linear system of rank four in
$G(0)/K_0,d_0,(I_2^2-3jB)/K_0,a(0)/(jn)$ with unique solution
$(0,3,1/4,-4)$, $K_0$ the limiting $K$.

Write $z=l_0-l$, $D=-\partial_z$. Riccati gives
$x=1/z+jn/K_0+o(1)$. Indeed $D(1/x)=-1+O(1/x)$ and the linear
term in the correction follows using $Y/x\to-j$.
For a first exponent $m>0$ write
$K=K_0(1+U z^m+\cdots)$, $q_*=V z^{1+m}+\cdots$ with at
least one amplitude nonzero if $m<1$. At $m<1$ the minor of
$Q,C$ is proportional to
$(m-2)(m+2)(m+3)(2m-7)(2m-1)$. At $1/2$ the $C,M$ minor
is $-567j/64$. Thus we may take the integer terms at one.
With the known correction in $x$ and $a=-4jn+nb(0)z+\cdots$,
the augmented determinants in $U,V$ for $Q,C,M$ and $Q,C,N$
are printed in [fpoles.txt](fpoles.txt) by [tuned.py](tuned.py).
After removing the displayed scalar and $k^4$ in the second,
its nonreal part comes only from $4068n(K_0-4I_2^2)$.
Indeed the other dependence on $K_0$ is a multiple of
$(K_0-4I_2^2)^2$ and $K_0-4I_2^2=-12jB$.
Thus $B=0$, $K_0=4I_2^2$ and the first determinant now forces
$c_{21}=0$. This proves part 2.

## Ordinary curvature poles of slope at most one

Apply the remaining part of [X151 Theorem H](../X151/infinity.md).
At unbounded tilt $x,P$ of weight $a_*\le1$ and spin of weight
$c\le1$, give $D$ weight $a_*$ and $k$ weight one. The four
corners in [ftilt.txt](ftilt.txt) bound the changes of $Q,C,M,N$
by $a_*,a_*+c,3a_*+c,2+4a_*+c$, respectively. Thus for
$0<a_*<1$ even the tests at weights $2+2a_*,4+3a_*$ after
$\Pi=0$ survive. At $a_*=1$, the leading $Q,C$ and the
$\Pi$ condition from $M$ are unchanged. If $c=1$ use the
ordinary chart $X,V,U,z,y$ from [Theorem L](mixed.md),
$S=U_0$. The changes at orders zero of $z^4M,z^7N$ are
$9aS/(2n),-3aS/(5ny^2)$ by direct evaluation. These cancel
in the combination $[N]_7+2y[M]_4/15$ of X151 Theorem H,
whose subscripts are weights in $k$. For $c<1$ both changes
at those weights vanish. This gives the same three $y^2$
possibilities and excludes intermediate spin.

All ordinary indicial matrices from Riccati, $Q,C$ remain unchanged
since their perturbations are strictly below the highest weights.
The oscillators are integral in the $z$ chart up to one order past
the first potential fractional exponent by their evolution, exactly
as for Theorem L. At fast poles with $x,Y$ bounded the changes
in $M,N$ have weights at most two and five, with both top parts
vanishing on the leading jets since $z^iD^iY\to0$ for $i>0$.
This suffices for the unchanged $N_1,N_2,M_3$ tests in
[X151 Theorem I](../X151/affine.md). The subsequent fast
$C_3,C_4$ identities of our Theorem L are checked again with
both first phases included in the lift.

For linear tilt use the order-one $\mathcal B$ equation following
the Riccati, $Q,C$ lifts. The real part multiplied by $n$ is,
respectively for $y^2=-1/9,5/583,-3711/57904$,
$$
   6615 B,\qquad -15447113781 B/35125,\qquad
   151028180470909280 B/13670249825073 .
$$
Here $S^2=29/(16y^2)-4<0$ in the last case and $S=0$ otherwise.
The computation keeps $c_{30}$ free at this test until using
$M_0$ for $c_{30}$ in the bounded cases or for $a(0)$ in the
last. Thus $B=0$ and the leading logarithmic profile comparison
gives $\alpha$ real and $c_{21}=0$. In the bounded cases $M_0$
is unchanged and gives the same quadratic conditions as before.

To exclude the last case, use the logarithmic $C_0$ equation,
solve $M_0$ for $a(0)$, then $\mathcal B_1,M_1$ for
$c_{12},b_{20}$ and $M_2$ for $I_4$. The combination
$$
 N_3-\frac{463232}{11133}M_3+\frac{n}{3}(A_{42})_3
$$
has term independent of $S$ exactly $-57904 e_{13}/(3711 n)$.
Its coefficient of $S$ and the three conditions
$\mathcal B_2,\mathcal B_3/S,\mathcal B_4$ are independent of
every remaining oscillator, even before imposing its reality.
Hence this coefficient vanishes separately. Multiplying the four
conditions by $1/n,1,n,1/n^2$ respectively leaves four polynomials
in $\Delta,W,1/n^4$, with rational Gröbner basis $[1]$.
All details and pivots are in [ftilt.py](ftilt.py).
No third pair enters the required orders.

This leaves exactly the two ordinary types of Theorem L with the
quadratic restrictions given there. Their $d_0$ values exclude
$3,33/16$, concluding the proof.

## Reproduction

From the repository root, separately

```sh
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 swarm/X152/signedbounds.py
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 swarm/X152/residues.py
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 swarm/X152/zslow.py
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 swarm/X152/fpoles.py
SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 swarm/X152/ftilt.py
```
