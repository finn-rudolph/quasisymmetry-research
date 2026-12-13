# Algebraicity for the transverse kernel

**CLAIM.** On a real germ of the transverse equations (1),(2) of
[disk.md](disk.md) with $G=p^2+T^2>0$, the state is analytic. If
$k$ varies then $X,p,T$ are algebraic over $\mathbb C(k)$.
If $k$ is constant, so are $X,p,T$.

This proof uses the specific polynomial identities and local arguments
of [X153](../X153/theorem.md), [accepted review](../X153/REVIEW.md).
The theorem there assumes nonzero frequency. Here we transfer the
inputs of its proof and redo the comparisons which change. In particular,
neither existence of a family of solutions nor preservation of
algebraicity under limits of solutions is asserted.

## The equations and a deformation of polynomials

Use $B_*=b_{11}$ and $K=k^2$. The explicit first equation is
$$
\begin{aligned}
3Q={}&4D^2G-(8p+2X)DG-4Xp(G-I^2)+8G/K^2\\
 &+\{d-12TG-8IG+4(TI^2+T Dp-p DT)-12B_*p\}/K\\
 &+K\{d X^2-6Xp+2Dp\}-4T(1+d)+4I+12XT B_*-2P.   \tag{4}
\end{aligned}
$$
Put $Dp=\alpha p-\beta T$, $DT=\beta p+\alpha T$.
On the seven coordinates $k,X,p,T,\alpha,\beta,D\beta$, solve
$Q$ for $D\alpha$ with pivot $8G/3$, then $C$ for $D^2\beta$
with pivot $-G$. These are rational with no other denominators
except powers of $k$. This proves analyticity by the analytic
ODE theorem. On this flow write $R_{\rm raw}$ for $M$, which
equals $Q_3$ by the identities in [disk.md](disk.md). All jets
are rational on this chart. The Zariski closure of an analytic
germ is irreducible and invariant under the regular flow on the
open chart, by differentiating polynomial identities.

Use a parameter $t$ here distinct from torsion. Apply
[disk.md's weights](disk.md#transverse-kernel-and-the-comparison-with-x151)
to the **old polynomials**, replacing a letter of weight $w$ by
$t^w$ times the letter, with $n=\nu$ replaced by $t^3$ and
$b_{02}=c_{03}=j_2=0$. In addition set
$$
 b_{20}'=b_{20}-t^4P/4,\quad
 c_{21}'=t^2(c_{21}-3t^4P B_*/4),\quad
 I_4'=t^5 I_4-t P(3-2b_{20}')/8.
$$
Primes label old variables. This keeps
$$
 d'=d,\qquad \Pi'=t^2\Pi,\qquad \Pi=4(c_{21}-2b_{20} B_*).
$$
It makes $D'=tD$ in the scaled polynomials with
$DX=X^2+2T/K-1/K^2+t^4$. The order-four adjustments of
$b_{20},c_{21}$ do not change any constant term below.

[family.py](family.py) verifies the following on free arclength jets.
Divide $Q',C',M',N'$ by $t^{4,5,4,7}$ respectively. There are no
negative powers. The values at $t=0$ become precisely $Q,C,M,N$
on **adding** these corrections in order
$$
 0,\qquad 0,\qquad 6K D_4,\qquad
 -12K^2XD_4/5-2K X E_P/15 .                             \tag{5}
$$
The same holds for $C_{32}',Q_3'$ as for $C',M'$.
The check first shifts $I_4$ symbolically by
$\mathrm{pp}(2b_{20}-3)/(8n)$, then takes weights. It checks
absence of lower terms with $b_{20},c_{21}$ still free.

On the polar flow take weights $1,1,2,2$ for
$\alpha,\beta,D\beta,G$ respectively. In
[vpolar.py](vpolar.py) the old polar polynomials for
$D'\alpha', (D')^2\beta',R_{\rm raw}'$ divided by $t^2,t^3,t^4$
are regular in $t$, with limits the new flow and residual, again
adding $6K D_4$ to the latter. This was checked on the actual
polar polynomials, reducing $T^2=G-p^2$. It also follows from the
two pivots and the differential identities.

## Compact charts and the scope of the transfer

Use exactly the charts of
[X153 Proposition P](../X153/directions.md#compact-chart) and
[Lemma H](../X153/horizon.md#chart-and-boundary), now with $n=1$
in the definitions of the new variables. In the first chart,
$\delta=D/\rho$, $(x,u,v,a,b,s,c)=(X,p,T,\alpha,\beta,
D\beta/\rho,1)/\rho$, $m=1/G$, $y=K$, $z=c/y$.
Initially $\rho$ is a fixed scale, then a selected variable of
weight one. The residual is $R=K R_{\rm raw}/(G\rho^4)$.
At large curvature use $Y=K/G$, $\ell=1/K$, $w=\Pi cY/\ell$
and in [Proposition S](../X153/boundary.md) use $W=x^3w$.
The following is the complete scaling of the changes of chart
for $\rho'=t\rho$.
$$
\begin{gathered}
 x,u,v,a,b,s,z,Y,w,W,\delta,R\quad\text{have weight zero},\\
 [c,m,y,\ell]=[-1,-2,2,-2].
\end{gathered}
$$
For $R$ this refers to the normalization before the extra (5).
In particular $(c')^2=m'((u')^2+(v')^2)$ and
$y'z'=n' c'$ pull back to the usual relations. The horizon relations
are exactly $c^2=\ell Y(u^2+v^2)$, $\ell w=\Pi cY$ and
$\ell w^2=\Pi^2Y^3(u^2+v^2)$, with the corresponding $x$ powers
for $W$.

Here are details ensuring there is no singular change of generators
in passing to the limit.

* [compact.py](../X153/compact.py) replaces positive powers of
  $G/\rho^2$ by $u^2+v^2$, negative powers of $K$ by using
  $z=n c/K$, and keeps positive powers of $K$ and $1/G$. This map
  on monomials respects the weights exactly, including the factors
  $n^{-1}$. Apply it after collecting identical polar monomials
  and before specializing the scaling parameter. The nonnegative
  powers just verified for the polar polynomials are unchanged.
  Subtraction of the Euler term for the normalized field likewise
  respects the weights. Thus the resulting compact equations are
  polynomial and the limit gives the new chart. The correction to
  $R$ is $6D_4 y^2 m c^4$.
* In [horizon.py](../X153/horizon.py) the substitutions
  $m=\ell Y$, $z=n c\ell$ (old notation),
  $c^2/\ell=Y(u^2+v^2)$ respect the same weights. The only
  remaining negative power is exactly the term $-3w/4$ on the
  tilt chart, $-3W/4$ on the $p$ chart. These coordinates have
  weight zero even when $\Pi$ vanishes. Thus the field is regular,
  with $\delta x$ before Euler subtraction now
  $x^2+2vz-z^2$. In particular the $+n^2c^2$ term disappears.
  Use that same change when differentiating $x^3w$. The additional
  residual is
  $$
     6D_4 c^2Y^2(u^2+v^2).                            \tag{6}
  $$
  This vanishes on $c=0$. It also vanishes to second order in
  the normals used below.
* At $\ell=c=0$ all field and residual polynomials are exactly
  X153's boundary system with $d$ as here. Its free coefficient
  $h$ is the limit of the corresponding combination in
  [horizon.py](../X153/horizon.py). Be careful that its reference
  term is computed after setting the scale component to one. Thus it
  uses two conventions. With $b_{20}=(2-d)/4$ they give
  $$
  h_X=13d^2/16-11d/8-9c_{30}+3/2,\qquad
  h_p=13d^2/16-53d/16-9c_{30}+29/8 .
  $$
  Use the former on the tilt chart in H and L, the latter in both
  residuals on the $p$ chart in S. Each argument covers every
  value of its $h$. For the field the agreement follows from
  profile independence on the section except for $d$.
  The axis points and the restrictions to $c=0$ used in
  Proposition G are also unchanged where asserted independent of
  $\ell$ for every old profile.
* The signed row $N/(Gp^5)$ used near (P) has weight zero as
  a normalized row under the deformation. To see polynomiality
  and the surviving section explicitly, in
  [S's signed lift](../X153/boundary.md#a-regular-chart-and-a-second-row)
  the three nonnegativity checks are exactly the weight bounds
  five at fixed $k$ on signed jets of weights $i+1,i-1$, seven
  on ordinary jets at fixed $k$, and seven on ordinary jets with
  $k$ also of weight one. The last equality selects the surviving
  terms. These are all checked in [vcompare.py](vcompare.py),
  including equality of the whole weight-seven polynomial for
  the last test with X151 at $n=1$, $I_2=b_{11}=c_{12}=0$,
  $c_{21}=\Pi/4$, $b_{02}=c_{03}=j_2=\mathrm{pp}=0$.
  Its $h$ is $h_p$ as above. In particular the two residual
  terms in (5) for $N$ vanish in this lift on the section, having
  factors $x c^2Y^2(1+v^2)$ and $x c^4Y$. The normalized signed
  jet rule uses only the already verified field. As in X153 the
  expression first extends where $1+jT/p\ne0$, and the section
  polynomial then extends on the relevant branch by polynomial
  identity.

[vcharts.py](vcharts.py) checks the full field and residual comparisons.
Starting with the new polar expressions it forms the compact
polynomials directly by moving negative $K$ powers to $z$ and
positive $G$ powers to $u^2+v^2$. It then forms the two horizon
charts using the same representatives as X153. Separately it
applies the deformation to X153's actual polynomials, subtracting
the output coordinate weight for each vector-field entry. It
checks absence of negative exponents and equality at degree zero,
including the displayed correction to the residual. This is
polynomial equality before quotienting by chart relations.
It checks both $h$ formulas, the two restrictions used in G, the
$W$ relations and the fast linearization. Finally it lifts the
new signed row using [n_end.py](../X153/n_end.py) and compares
its entire polynomial in $d,h_p$ and the state against the input
[n_form.txt](../X153/n_form.txt) of Proposition S. This checks
the shared convention on both rows of that chart.

None of this takes a limit of an orbit. We apply valuation,
invariance and dimension arguments to the actual new orbit closure.
In what follows references to the lettered arguments mean the proofs
in [X153's reading order](../X153/theorem.md#proof-and-reading-order).

## Transcendental $G$

Suppose $k$ is nonconstant and $G$ transcendental over $\mathbb C(k)$.
As in P extend the pole of $G$ with transcendental curvature residue,
and use the largest scale among $X,p,T,\alpha,\beta,\sqrt{D\beta}$.
We verify in detail the use of the tests that involve more than the
unchanged section.

1. At $c=z=m=0$ the principal field and quartic are identical, and
   the ideal is invariant. P's homogeneous degree argument and
   projective stationary list apply. The stationary test using $N$
   has identical fixed-$k$ weight-seven polynomial by
   [vcompare.txt](vcompare.txt). In particular (V),(A),(I),
   the pure tilt and the isolated $v$ direction are the same list.
   In the vertical tests the identities on $c=z=0$ with $u=v=0$
   remain identities for all $m,y$ by scaling. This includes the
   pure-part ideal powers in the $b=1$ chart. The linear coefficients
   at the principal point and the logarithmic residues in the
   $a=1,b=-j$ test are unchanged. Thus P's vertical exclusions,
   including the valuation comparison with arbitrarily many
   derivatives, apply.
2. On the angular conic $u=1$ the five principal Jacobian columns
   $x,a,b,s,z$ are unchanged. The extra $c$ column is
   $I$ times the $b$ column minus $2I$ times the $s$ column since
   $I_2' c'=I c$. These are Lie derivatives in the *normalized*
   field so $\delta$ itself does not scale. The correction (5)
   has no linear part there. The stationary conic section at $y=0$
   uses the same columns after $c=yz$. P's conic argument applies.
3. At $v=1,x=u=a=b=s=0$ the weights in
   [P's isolated point test](../X153/directions.md#the-isolated-direction-v1-xuabs0)
   are independent of the deformation weights. All the vanishings
   through the stated orders are identities for every $t\ne0$,
   hence at $t=0$. Its displayed quadratic terms and leading field
   involve only unchanged coordinates. The weight-four comparison
   requires only the $x=z=0$ term with $c=m=0$, also unchanged.
   The added $6D_4y^2mc^4$ has weight twelve there. Consequently
   both defect tests of P apply.
4. For pure tilt, H's proper-section argument and finite
   classification of boundary germs use the unchanged section,
   with the same multiplicative relations. Hence H1 or H2
   would occur on a surface. In [Lemma L](../X153/lifts.md)
   the normal variables about H1 and H2 have weight zero under
   the deformation except $c'=c/t$. Base $u,Y$ are unchanged.
   The normal ideals are therefore invariant also in the limit
   at every $\ell$. At $c=\ell=0$ all the pivot columns, which
   **exclude** the $c$ column, and their determinants are unchanged.
   All limiting directions have $q_c=0$ from
   $c^2=\ell Y(u^2+v^2)$ as in L. For the needed quadratic tests,
   $\mathcal P M(\ell)=0$ is a polynomial identity for every
   nonzero $t$ after scaling its $c$ column by $1/t$ and using
   $\ell'=\ell/t^2$. The pivot projection is constant in $t$,
   or regular with the same nonzero determinant by the section
   formula. The matrices have finite limits by polynomiality.
   The correction (6) and its Lie derivatives have no linear
   normal terms. Their pure terms at $c=0$ vanish. Thus every
   projected rank and quadratic obstruction of L applies.
5. For H2 at $d=0,\Pi=0$, L eliminates $A$ using a constant
   pivot and applies a polynomial in $\delta$ to the remaining
   defect. Its quadratic vanishing for **all** $\ell$ survives
   the same scaling, including terms with $c$. Indeed the finite
   Taylor jets of the implicit solution commute with specializing
   $t$ by the nonzero pivot. Formula (6) starts at normal order
   four here, and the substituted field preserves the normal ideal,
   so it changes neither that vanishing nor the final cubic test.
   At $d=-3/4,\Pi\ne0$ the auxiliary graph at $c=0$ uses only
   $(I_2'^2-3j b_{11}')\ell'=(I^2-3j B_*)\ell$. Its identities
   to order four in L persist for every $\ell$. The sixth
   residual argument uses those identities, the already verified
   column-span identity, and $c=\ell w/\Pi$ at $Y=1$.
   At $d=-3/4,\Pi=0$ the invariant-curve test at $Y=16$ uses
   the unchanged section. The final divisor comparison uses
   $\delta c/c=-\lambda$, $\delta\ell/\ell=2(1-u)$ with
   $\lambda=1$ on H2. This verifies all the exceptional lifts.
   P's test at $u=-1/2$ on H1 similarly uses identical restrictions
   at $Y=c=w=0$ and on $\ell=c=0$, and L's local H1 exclusion.

This proves the applicability of P. Its remaining section consists
locally of the curvature axis in direction (P), and the proper
principal section implies the closure is a surface.
Now [S](../X153/boundary.md) uses the $W$ chart. The whole
$\ell$ axis in direction (P) is present, and $W$ is regular
by its pivot $-3/4$. At the endpoint the proper section has
$\ell=c=0$. Both residuals and the field on it were verified
above. Thus all of S's invariant-curve comparisons, including
the angular graph and positive-branch tests, are unchanged.
For the argument forcing a positive branch in the full surface,
the extra logarithmic eigenvalues of $c,\ell$ are unchanged,
and the ambient linearization is block triangular with that same
section block. At the fast point (F) the seven-coordinate
linearization of $-\delta/(1-x)$ still has eigenvalues
$1,1,1,1,2,3,4$ with semisimple eigenvalue one. Indeed the
coordinates there scale diagonally, and both the characteristic
polynomial and the annihilating polynomial
$\prod_{i=1}^4(z-i)$ for the matrix specialize. The final required
fast-point exclusion is [our new logarithmic calculation](fast.md).
This proves that $G$ must be algebraic.

## From algebraic $G$ to the state

We give the details of transfer of
[X153 Proposition G](../X153/G_algebraic.md), since one of
its final contradictions changes. Keep $K=k^2$ from our notation,
write $J=\pm i$, $K_*=I^2-3J B_*$, $E=k\,d/dk$, $U=EG$,
$V=E^2G$, $h=U/G$, $g=G/K$, $Y=1/g$, $Z=K_*/K$ here.
First suppose $p$ transcendental over $\mathbb C(k)$. Then
the orbit closure has dimension at least two. The same compact
classification at a pole of $G$ with $K$ a finite unit implies
that the invariant section $m=0$ would have $u=x$, since $K$ takes
only finitely many values on it. Hence it consists locally of only
finitely many points after the nonstationary vertical exclusion
of P, impossible by dimension. Thus $G$ has no such pole.

With $A=4U+2K$, $\Gamma=4V-2U+dK$, equation (4) solves for
$\beta$ with denominator $AT+4G/K$. At a pole of $p$ with
generic $k$ and $T/p\to-J$, if $A\ne0$ the coefficientwise
limit of $Dp/p^2$ in $x=X/p$ is exactly G's (1),
$$
 [8U-4V+(8V-6U+4G-4K_*+6K)x-\Gamma x^2]/A.
$$
If $A=0$, $G=H-K/4$ with $H>0$, and instead G's (2) becomes
$$
\begin{aligned}
 (4G/K)\beta={}&(d-3)K X^2+[4(I^2-H)p+12B_*T]X\\
  &-12B_*p/K+4[(I^2-3G)/K-d]T
    +8G/K^2+(d-2-8IG)/K+4I-2P .               \tag{7}
\end{aligned}
$$
These follow by $DG=U(p-X)$,
$D^2G=V(p-X)^2+U(Dp-DX)$ in (4). The term $6KB_*X$
in the old equation is absent.

For the two gradings of G's signed leading equations,
[vcompare.py](vcompare.py) checks the whole initial polynomials
of $Q,C,M,N$ at fixed $k$ against X151, taking $n=1$ and $d$
as here. With $X$ weight one, the signed jets
$D^i(p+JT),D^i(p-JT)$ have weights $1+i,-1+i$, or $i,i$.
The bounds are $2,3,4,5$. In particular both the ordinary
leading forms in $d,Z$ and the forms where both bounds are
attained are unchanged. The Riccati principal terms in the
two comparisons are unchanged, including $DX/p\to-2J/K$ when
$X$ is taken as an independent bounded variable. Thus the
signed recurrences (3),(4) there and all three types at infinity
apply. More explicitly, the $X\gg p$ case uses the quadratic
coefficient and the linear-in-$p,T$ part of the linear coefficient
in $X$. At $A=0$ it forces $d=3,K_*=H$, hence $B_*=0$ by reality,
and the missing term is immaterial. At $A\ne0$ it uses only the
displayed limit. The other types use those same coefficients
or only the two gradings.

It follows by G's type table and forced-norm argument that
$X/p\to0$, $g\to-1/4$ at infinity, and $g$ has a pole over zero.
The restricted $p$ chart at $x=c=0,v=-J$ with auxiliary coordinate
zero is identical by the preceding scaling (the old restriction
is independent of $\ell$). The recurrence (5) of G then gives
$G=H-K/4$ and its three angular residues indexed by
$\theta=-1,0,1$.

For bounded $X$ at the $p$ pole, the residue $J/K+L$ satisfies
$(K_*-H)L/J=(1+\theta)/4-d$ since (7) divided by $p$ is
unchanged there. If $X$ is independent one would have
$K_*=H$, $d=0,1/4,1/2$. The weight-six part of $R_{\rm raw}$
in $X,\alpha,\beta,D\beta$ of weights $1,1,2,3$ has been
checked directly in [vpolar.py](vpolar.py). It is exactly the
form in G with $n=1$. By (7) the quadratic coefficient of
$\beta$ in $X$ is $(d-3)K^2/(4G)$, and the lower coefficients
are affine in $p,T$. The same top-degree comparison of the square
of the cubic coefficient of $D\beta$ on $p^2+T^2=G$ excludes
independence. At a $p$ pole with $X$ divergent but $X=o(p)$,
bounded $\beta/p$ still requires $K_*=H$ and therefore $B_*=0$.
Now the linear coefficient of $X$ vanishes. All remaining changes
to (7) are constant in $p,T,X$ and disappear in the comparisons
of $X^2/p$ and the first angular deviation $\epsilon$ in G.
The Riccati constant disappears at the same comparisons, since
$X$ diverges. These tests exclude such a pole of $X$.

Finally take an $X$ pole over generic $k$ with $p,T$ finite.
The unit logarithmic derivatives give $\beta=O(X)$ and (7) gives
$d=3$. The $X$ chart at $u=v=c=w=0$ is unchanged, so its
homogeneous system at $k=0$ and (H2) force $b=JY/4$ after
choosing sign. As in G, $F=p_0+JT_0$ is a nonzero constant
since $a+Jb=0$, and $p_0-JT_0=G/F$. But now (7) gives simply
$$
 (I^2-H)p_0+3B_*T_0=J/4 .
$$
The $K$ coefficient forces $I^2-H+3JB_*=0$. Both real
coefficients vanish, a contradiction. Thus $X$ has no pole on
the complete generic fibre, so it is algebraic over $\mathbb C(k)$.
Then $(p-X)EX=DX$ would make $T$ affine in $p$, impossible
on the nonzero conic.

If both $p,T$ are algebraic, the independent-$X$ coefficient
$\Gamma$ still gives $G=H+J_0 k^{1/2}-dK/12$. The restrictions
at $u=v=c=w=0$ are the same. G's last three cases apply verbatim
to those restrictions. In the case $H\ne0$ the real germ forces
$\alpha/(p-X)$ and $\beta/(p-X)$ both zero and $p,T$ constants,
where the unique $k^{-4}$ term in the part independent of $X$ of
(4) is still $8G/k^4$. This finishes the algebraicity claim.

## Constant curvature

Now let $k$ be a positive constant on the germ. Then $p=X$.
If $G$ is nonconstant, take a discrete place where $G$ is infinite.
Use the principal classification of P at this fixed unit $y$.
The identities $x=u$ and $D_0(x-u)=0$ hold on the section.
For (A) this requires $x=u=0$ and $bv=0$, leaving only vertical
directions. In (I) with $x=u\ne0$, $D_0u=-2u^2$ contradicts
$D_0x=u^2$. The isolated $v=1$ test of P only requires a unit
$y$ and works equally at this fixed value. The other stationary
directions are either incompatible with $x=u$ or excluded by $N$.
For (V), P's normal test at $a=1,b\ne-J$ and the ideal-power
test at $a=0$ likewise use only a unit $y$. Thus only $a=1,b=-J$
remains. The section $m=0$ here has dimension zero, since there
are only these isolated possible points at fixed $y$. Hence the
closure is a curve. On its normalization the residue of the
logarithmic derivative of a uniformizer is $-2/e$, where $e>0$
is the order of $m$ by $\delta m=-2am$. Both nonzero functions
$u\pm Jv$ vanish there, yet their logarithmic rates are 2 and 4
by the vertical calculation of P. This is impossible.

Thus $G$ is a positive constant. If $p$ varies, $p,T$ run on
$p^2+T^2=G$, with $X=p$ and $Dp=p^2+2T/K-1/K^2$. On a pole
of $p$ one has $p\sim X$, $DX/X^2\to1$ and $T\sim-JX$.
The signed four-row contradiction in
[the finite-place argument](poles.md) uses only those scaled
jets, so excludes this pole as well. Therefore $p,T,X$ are constant.

## Reproduction

~~~sh
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/family.py
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/vpolar.py
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/vcharts.py
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/vcompare.py
~~~

[Deformation](family.txt) · [polar flow](vpolar.txt) · [charts](vcharts.txt) ·
[initial polynomials](vcompare.txt). These checks are internal.
They transfer the identities used from the cited accepted arguments.
