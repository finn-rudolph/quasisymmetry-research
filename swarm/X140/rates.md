# Planar axes, and a finite test for hyperbolic rates

X140, R21. CLAIM pending review. This addresses the remaining choice
of linear return in [b43e3abd], using only the first trace and
comparison of fields. It does not classify all hyperbolic pairs.

**Results.** Consider a [normalized vacuum pair](../../lean/statements/N.md)
along an oriented embedded closed axis. Use unit speed on the axis,
$F=|B|^2$, $G=B(F)$, $W=B\cdot(\nabla F\times\nabla G)$.

* On **any planar axis**, the curve is a circle and the pair is
  rotationally invariant. This includes indefinite, singular and
  zero flux Hessians. There is no extremum or trapping assumption.
* On a prescribed noncircular axis $W=0$ along the axis and
  $dG=h\,dF$ there for a real constant $h$. There are **at most
  30 possible nonzero values of $h$**, at most ten for constant
  curvature. The transverse return multipliers are
  $\exp(\pm h\mathcal L)$ for axis length $\mathcal L$. A necessary
  polynomial test is (91) below. It uses only the given axis.
* For each such nonzero rate there is at most one pair germ, with
  at most **one exceptional rate** at which there are at most two.
  At zero rate there is at most one by [uniqueness.md](uniqueness.md).
  Consequently **at most 32 unit-speed normalized pair germs**
  have the prescribed noncircular oriented axis, at most eleven
  for constant curvature. The exceptional relation in §5 is
  impossible when the curvature is constant.

The rate bound and the planar proof are independent of the long
optional moment exclusions. Input for $W\ne0$ on the axis is the
closed-axis result [f27f23fa], [568b700f], exact ACCEPTED, with
analyticity as in [extremum.md §3](extremum.md). The circular case
of [circle.md §1](circle.md) does not use any long exclusion either.

## 1. Reduction to the first trace

If $W\ne0$ somewhere on the axis, the cited result gives the rotational
circle. Otherwise $dG=h\,dF$ along it since both annihilate $B$ there
and $dF\ne0$ by (10) of [moment.md](moment.md). The $u$-flow preserves
both covectors, making $h$ constant. The case $h=0$ already has
(81), so constant $\nu y$ forces constant $m$ by periodicity and then
a circle by [uniqueness.md §1](uniqueness.md). This includes planarity.
Here $k>0$ is curvature, $y$ torsion, $x=k'/k$, $w=k^2$, $\nu=1/w$.

Suppose $h\ne0$. We first justify (18), even if $W$ vanishes on a
tube. For a nonzero germ of $W$ use extremum.md §3. Otherwise
$dF\wedge dG=0$ and $G=g_*(F)$ with analytic $g_*$ near 1 by
extremum.md §2, $g_*'(1)=h$. On a potential section take analytic
area coordinates $X=(F-1)/2,Y$ centred at the axis. The magnetic
return acts on $X$ by the time-$\mathcal L$ map of
$\dot X=g_*(1+2X)/(2+4X)$. The inverse return is available too.
Choose the one contracting on $X$, and write it
$$
                  (p(X),(Y+e(X))/p'(X))
$$
by area preservation. Here $p(0)=e(0)=0$ and $0<p'(0)<1$.
There is an analytic invariant graph $Y=b(X)$ with $b(0)=0$.
Indeed solve $b=p' b\circ p-e$ on a small complex disk by contraction
since $p$ maps the disk to itself and $\sup|p'|<1$. Translating by
this graph gives the map $(p(X),Y/p'(X))$. In the new chart the
original return is the time-$\mathcal L$ map of the area-preserving
field $Z_*=(A(X),-A'(X)Y)$ with $A=g_*(1+2X)/(2+4X)$.

In the lifted coordinates (1), $u=\partial_t+V$ with $V$ independent
of time, preserving the area and satisfying $V X=-A(X)$ on the section.
It commutes with the return by descent. Hence $V+Z_*=D(X)\partial_Y$
and $D(p(X))=D(X)/p'(X)$. Boundedness and iteration of the contraction
give $D=0$. The return identity here is an identity of germs for the
scalar functions of $X$, so iteration uses no uniform bound for the
transverse iterates. Thus $u$ is analytic and its time-$\mathcal L$
map is identity, giving (18) in this last case too.

In the Frenet frame $DB$ on the orbit has the matrix
$$
       \begin{pmatrix}0&k&0\\k&h-x&-y\\0&-y&x-h\end{pmatrix},
$$
by $\nabla G=DB\,\nabla F+D_B\nabla F$ as in moment.md §2.
Thus the two transverse variational equations are
$s'=(h-x)s$, $t'=-2ys+(x-h)t$, giving the return multipliers.
Here $s,t$ denote physical normal and binormal coordinates.
In (18) choose the additive multiple of $X$ in $Y$ so that
$\Psi_2=-hXY$, possible since $h\ne0$. The coefficient of $XY$
and absence of $Y^2$ follow from $G=-2F^2\Psi_Y$.
Use the notation
$$
 \begin{gathered}
 X_1=ks,\qquad Y_1=t/k+mks,\qquad g=\nu y,\qquad
                       m'=2g-2h m ,                               \tag{88}\\
 G=2hX+2(a X^2+2b X Y+cY^2)+O(3),\qquad
 r=(x-h)^2+y^2 .
 \end{gathered}
$$
Indeed $B(Y)=-hY+O(2)$ and the variational equations give (88).
The periodic solution $m$ is unique. The first trace becomes
$$
   R(h):=\nu[2(r+w/4)'+2hw-hr]=a+2b m+c(m^2+\nu^2).               \tag{89}
$$
In fact $V=\operatorname{tr}((DB)^2)=2(w+r)$ and
$U=\operatorname{tr}((DB)^3)=-3w(x-h)$. By (11) the Laplacian of
$G-h(F-1)$ divided by four is $V'+U-hV/2$. The normal quadratic
on the right gives $w$ times the right side of (89) since the
differential vanishes on the axis. This proves the identity.

## 2. Constant weighted torsion

If $g$ is constant, $m=g/h$ and $y=g w$.
Expanding (89) gives an equation of the form
$$
        4(x-h)x'=h x^2-(2h^2+w+8y^2)x+C(w)
$$
for a single-valued function $C$ of $w$ alone. Multiply by
$w^{-1/4}x$ and integrate around the axis. The term in $C$ integrates
to zero by $w'=2wx$. On the left integrate by parts using
$x\,4(x-h)x'=(4x^3/3-2hx^2)'$. This gives
$$
      0=-\oint w^{-1/4}x^2
          \left[\tfrac23(x-3h/2)^2+h^2/2+w+8y^2\right].
$$
Thus $x=0$, so $k,y$ are constant and closure gives a circle.
Together with §1 and circle.md §1 this proves the planar result.

## 3. A scalar obstruction from the axis alone

Henceforth $g$ is nonconstant. Let $D$ denote arclength differentiation
on periodic meromorphic functions along the real analytic axis, treating
$h$ as a constant indeterminate. Use a further indeterminate $s$ in
place of $m'$ and extend the derivative by
$$
     \mathcal D=D+(2g'-2h s)\partial_s,\qquad U=\nu^2,\qquad
      t=2g'-2h s,\qquad t_1=2g''-2h t .
$$
Define the cubic polynomial
$$
 Z(h,s)=\det\begin{pmatrix}
       s & U' & R'\\
       t & U''+2s^2 & R''\\
       t_1 & U'''+6s t & R'''
 \end{pmatrix}.                                                  \tag{90}
$$
These are the first three derivative rows of the last three functions
$m,m^2+\nu^2,R$ in (89), subtracting $2m$ times the first column from
the second. Thus $Z=0$ for $s=m'$, as is $\mathcal D Z$. A necessary
test at every point of the axis is
$$
                \boxed{\operatorname{Res}_s(Z,\mathcal D Z)=0}.   \tag{91}
$$
Use degree bounds three for both columns of polynomials, before
specializing $h$. All coefficients are analytic in arclength.

We prove that the polynomial on the left is not identically zero over
the field $\mathcal K$ of periodic meromorphic functions, with
constants $\mathbb C$. Equivalently one can use quotients of complex
valued periodic real analytic functions. First, $Z$ is square-free
of degree three in $s$ over $\mathcal K(h)$.
When $\nu$ is nonconstant, the two leading terms of $R$ are
$-\nu h^3-\nu' h^2$. Thus $Z$ has $h$-degree at most five and
$$
                [h^5] Z=-8s\nu'(2s^2-\nu'^2).
$$
The displayed polynomial has distinct roots. When $\nu$ is constant,
$R$ up to constants in arclength is $(2D-h)(g^2/\nu)$, and
$$
 \lim_{h\to\infty} Z(h,v/h)=
       -16g g'v(2v-3g')(v-g')/\nu .
$$
Here the limit means the constant term after the substitution in a
Laurent polynomial without positive powers. This again proves the
assertion. The two expressions follow by expansion of (90) and
are checked in [rates.py](rates.py), [output](rates.txt), together
with the weight completion in §2.

If the resultant were zero, a common root $s_*$ over an algebraic
closure of $\mathcal K(h)$ would satisfy
$$
           D s_*=2g'-2h s_*.
$$
Indeed differentiate $Z(h,s_*)=0$ and subtract $\mathcal D Z=0$,
using the simple root and the unique extension of $D$ to algebraic
elements. Then $m_*=(2g-s_*)/(2h)$ solves $D m_*+2h m_*=2g$.
This solution is rational in $h$ over $\mathcal K$. Every algebraic
conjugate solves the same equation, and a nonzero difference $b_*$
would have $D b_*=-2h b_*$. That is impossible in a Puiseux expansion
over $h=\infty$, since $D$ differentiates coefficients and never
raises degree. Thus all conjugates coincide.

Every monic irreducible denominator factor in $h$ of $m_*$ has
constant coefficients. Indeed, if its derivative were not divisible
by the factor, differentiating would raise the pole order there.
But the derivative of a monic polynomial has lower degree in $h$.
Consequently it vanishes. At infinity the equation gives the formal
series
$$
             m_*=h^{-1}\sum_{i\ge0}(-1/(2h))^i D^i g .
$$
The fixed constant denominator gives a nontrivial linear recurrence
with constant coefficients among the $D^i g$. Thus $g$ is a
trigonometric polynomial by Fourier expansion on its period.

## 4. Why the universal rational solution is impossible

Let $N>0$ be the largest Fourier index of this real nonconstant
$g$, with frequency unit $\omega=2\pi/\mathcal L$. By the ODE or
the preceding series, $m_*$ is also a trigonometric polynomial with
coefficients
$$
                   (m_*)_k=2g_k/(2h+i k\omega).
$$
For generic real $h$ the functions $1,m_*,m_*^2+\nu^2$ are independent
over the constants. Indeed the second has a nonzero $N$ coefficient,
the third has a nonzero $2N$ coefficient generically because
$(m_*)_N^2$ is nonconstant in $h$. The vanishing of (90) now implies
(89) for these functions at all such $h$. This is the analytic
Wronskian criterion applied to $1,m_*,m_*^2+\nu^2,R$. To recall its
proof, any finite independent set of analytic germs can be reduced
by constant column operations to distinct finite vanishing orders.
Their Wronskian has a nonzero leading Vandermonde coefficient.

Thus every coefficient of $R$ in $h$ lies in the fixed span of
trigonometric polynomials through index $2N$ and $\nu^2$, by
interpolating at four values. In particular $\nu$ and $\nu'$ lie
in this span. Hence $\nu$ itself is trigonometric polynomial.
Indeed if the coefficient of $\nu^2$ in the expression for $\nu$
is nonzero, eliminate $\nu^2$ to obtain $\nu'=c_*\nu+$ a
trigonometric polynomial. Fourier coefficients give the conclusion
in either case.

If the largest index of $\nu$ is $n>0$, use degree at infinity in the
Laurent variable $\exp(i\omega L)$, where $L$ is arclength.
By (89), $R$ has degree at most $\max(n,2N-n)$ since $x=-\nu'/(2\nu)$,
$y=g/\nu$ and differentiation does not raise degree. This is less
than $2\max(n,N)$, the degree of $m_*^2+\nu^2$ generically. Thus
$c=0$ in (89). Then $(D+2h)R$ lies in the span of $1,g$ for generic
$h$. Its two leading coefficients $-2\nu,-3\nu'$ would both lie
in this span. A nonconstant real periodic $\nu$ cannot have its
derivative affine in itself. This is a contradiction.

For constant $\nu$, compare the coefficients at $2N,-2N$. They
can only come from $c m_*^2$ on the right. Thus necessarily
$$
 (4iN\omega-h)(2h+iN\omega)^2
           =(-4iN\omega-h)(2h-iN\omega)^2 .
$$
The coefficients of $h^2$ differ, impossible for generic $h$.
This proves that the resultant is nonzero as a polynomial over
$\mathcal K$.

### Degree bound

For varying $\nu$, $Z,\mathcal D Z$ have degrees in $h$ at most
five and six. The usual six-row Sylvester determinant would give
33. Translate the variable $s$ by the formal series
$s_0=h^{-1}\sum_{i\ge0}(-1/(2h))^i D^{i+1}g$, which leaves the
resultant unchanged. After this translation the constant coefficients
in $s$ of **both** polynomials have degree at most two. Indeed
$s_0,Ds_0,D^2s_0$ all have degree at most $-1$, so the first column
of (90) has that bound, and evaluation of $\mathcal D Z$ gives
$D(Z(h,s_0))$. Every other entry keeps its previous degree bound.
In the column of the determinant using only constant coefficients
and zeros one therefore saves at least three degrees, giving 30.

For constant $\nu$, substitute $s=v/h$. The degrees in $h$ are now
at most zero and one respectively, by (90) and the expression for
$\mathcal D$. Translating $v$ by $h s_0$ as above, the constant
coefficients have degree at most $-2$ because the three columns of
(90) have degrees at most $-1,-2,1$. The resultant of these two
cubics thus has degree at most $3-2=1$ in $h$. Undoing the substitution
in the resultant multiplies by $h^9$, giving ten. These degree
arguments use only Laurent series to bound an actual polynomial.

Choose an arclength where at least one coefficient is nonzero.
At this point (91) is a nontrivial polynomial of the indicated degree,
proving the rate bound.

## 5. How many data at one rate?

At fixed $h\ne0$ on a noncircular axis, $m$ is nonconstant by §2.
Except in case of a dependence of $1,m,m^2+\nu^2$, the coefficients
in (89) are unique. Even with a dependence, specifying $c$ makes
$a,b$ unique. We show this suffices.

The first-difference proof of [uniqueness.md §4](uniqueness.md)
applies to the two fields. Indeed $DB$ and $\Psi_2$ match by §1
and (88), with the same $m$, and both witnesses are periodic and
analytic. If their potentials first differ in degree $j+1$, the
difference of $F$ is $O(\delta^{j+1})$ and (87) still holds.
As there, a first primitive difference of degree $i\le j$ must
be independent of the binormal coordinate. Its remaining term
$d_*(L) X_1^i$ must now satisfy $d_*'+ih d_*=0$ by the magnetic
variational equations, with $i$ a positive **integer** in this
formula. Periodicity forces zero, so again $u-\widetilde u=O(\delta^j)$.
Apply witness invariance to **$G-h(F-1)$**, whose differential is
zero on the axis. Its first difference is still (87), so is one
homogeneous polynomial of $X_1,Y_1$ harmonic for the whole family of
metrics as in uniqueness.md §4.

At degree two such a difference vanishes because $a,b,c$ agree.
In degree $j\ge3$ even two nonproportional positive metrics suffice
to force zero. Make the first identity and the second diagonal by
a fixed linear change. Both pure second derivatives of the polynomial
must then vanish, leaving only terms of degree at most two.
Here two nonproportional metrics exist since $m$ varies. This proves
field uniqueness. If $W$ is nontrivial the quotient gives witness
uniqueness, and in the other case the contraction argument of §1
already gave it.

Finally the exceptional relation, after completing the square,
has the form $(m+d)^2+\nu^2=R_*^2$ for constants $d,R_*$. It
requires $\nu$ nonconstant. If two rates satisfied such relations,
write $M_i=m_i+d_i$. At a minimum of $\nu$ both $M_i$ are nonzero,
since $R_{*,i}\ge\max\nu$. For all nearby interior values of $\nu$,
on both sides of the minimum, each $M_i$ is thus the same signed
function of $\nu$. But
$$
       2g=-\nu\nu'/M_i+2h_i(M_i-d_i)
$$
by (88). Subtract the two expressions and compare at the same $\nu$
on opposite sides, with opposite signs of $\nu'$. This gives
$M_1=M_2$ on an interval, then $h_1=h_2$ by variation of $M_1$.
Thus at most one rate requires the extra coefficient.

## 6. The exceptional rate admits at most two pairs

Suppose there are three distinct germs for the exceptional rate.
Make the same linear shift $Y\mapsto Y+dX$ for all three to have
$m^2+\nu^2=R_*^2$ directly. Then
$\Psi_2=-hXY+\alpha X^2/2$ with the same $\alpha$ for all.
The shift keeps the coefficient $c$ in (88). By §5 the three $c$
values are distinct, and (89) makes $a+cR_*^2,b$ common constants.
Write $P_0$ for the coefficient of $X^3$ in $\Psi$ in each pair's
own canonical coordinates. Replace $Y$ in each pair by $Y+e X^2$
with constant $e$ chosen so $P_0=0$. This adds $he$ to that
coefficient and changes no lower data. The coordinates still
satisfy (18).

Use $s,t$ again for physical normal and binormal coordinates.
The quadratic $X_2$ of $X$ is common by $D^2(F/2)=(DB)^2+D_B DB$
on the axis. The normal Hessian $T$ of $Y$ has common 12 and 22
entries by (32), since the linear normal area Jacobian is still
$1+ks$ by $Fu=B+\nabla\Psi\times B$. Compare two pairs, writing
$\Delta c$ for their coefficient difference and $\beta$ for
$\nu$ times the difference of $T_{11}$. Their $Y$ difference in
degree two is $\beta X_1^2/2$.

Let $Q_3$ be the cubic of the potential difference. By (87) and
(88) the following two identities hold, the second by harmonicity:
$$
 \begin{aligned}
 \partial_s Q_3&=(\Delta c/k)(Y_1^2-R_*^2 X_1^2)
             =(\Delta c/k)(-\nu s^2+2mst+\nu t^2),\\
 \partial_t Q_3&=(\Delta c/k)(m s^2+2\nu s t-m t^2).
 \end{aligned}
$$
Thus the difference of the magnetic fields acting on $Y_1$ in
degree two is $2\Delta c R_*^2 st
=2\Delta c R_*^2 X_1(Y_1-m X_1)$.
The difference of the cubic polynomials of $\Psi$, before composition
with the physical coordinates, is
$\Delta c(R_*^2 X^2Y-Y^3/3)$ by (18) and the choice $P_0=0$.
Subtract the identities $B(Y)=F\Psi_X$ to degree two. The left side
is
$$
     (\beta'/2+h\beta)X_1^2+
                     2\Delta c R_*^2 X_1(Y_1-m X_1).
$$
The right side is
$-h\beta X_1^2/2+2\Delta c R_*^2 X_1Y_1$. Consequently
$$
 \beta'+3h\beta=4\Delta c R_*^2 m,\qquad
          \nu T_{11}=A_*(L)+c D_*(L),\qquad
          D_*'+3hD_*=4R_*^2m ,                                  \tag{92}
$$
where the second and third equations follow by uniqueness of periodic
solutions. Here $L$ is arclength. In particular $D_*$ cannot be affine
in $m$, since that would give constant $m$ or an autonomous affine
ODE for $m$, both impossible for a varying periodic $m$.

Now consider $\nu D_J(\Delta[G-h(F-1)]/4)$, $J=k e_2$, where
$\Delta$ here denotes the Laplacian. This is **affine in $c$** from
(11). Indeed $DB$ is common, and $D^2B$ is affine in $c$ along the
axis by the formula for $Q_3$ above. The tangential slots of its
difference vanish since the lower derivatives agree along the axis.
Thus $D_J V,D_J U$ are affine and $D_J(BV)=(D_J V)'-h D_J V$
since $D_{\rm arc}J=(DB)J+hJ$.

Compute the same quantity from the transverse terms, as in
[axis_moments.md §2](axis_moments.md). The differential of
$G-h(F-1)$ vanishes on the axis, so the tangent-slot contribution
is determined by its quadratic, hence affine in $c$. The homogeneous
cubic in $X_1,Y_1$ contributes a constant linear combination of
$1,m,m^2+\nu^2$, thus a function affine in $m$, with coefficients
that may depend on the pair. The remaining normal cubic is
$$
       4[aX_1X_2+b(X_1Y_2+Y_1 X_2)+c Y_1Y_2].
$$
In this calculation only $4cY_1Y_2$ can contribute a term of
degree two in $c$, since $b$ is common. The part involving $T_{11}$
is $2c Y_1 T_{11}s^2$, whose indicated traced derivative is
$c\nu T_{11}$. By (92) its quadratic coefficient is $D_*$.
Taking a second divided difference in the three distinct $c$ values
therefore puts $D_*$ in the span of $1,m$. This contradicts (92)
and proves the two-pair bound.
