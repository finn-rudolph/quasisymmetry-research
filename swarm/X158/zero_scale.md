# The cancellation $p\sim a_+/(2K)$

Here $K$ denotes the **original** $k^2$. Continue the
[exceptional shift](zero_shift.md) on a surface. There are two
possible entries into this argument.

1. At the original clock pole above generic $K$, the last row
   of the [classification](zero_shift.md#classification-over-the-clock-endpoint)
   has $\gamma=0,\ A=2K,\ g=C_0$. This includes $C_0=0$.
2. The [projected section](zero_chart.md) contains the curve
   $t=1,\ B=2Y,\ F=-B,\ U=V=N=0$ with $Y$ varying and $X=-In$.

We show neither entry is possible. We use the argument of
[X160's matching lemma](../X160/continuation.md) for algebraic
functions of two variables. In this case the shift is constant in
residue, and the upper scale and its differential equations differ
from the three-dimensional case.

## Coordinates

Let $a_+=A_+/h,\ h=1/\xi,\ I=je,\ e=\pm1$. Define
$$
 u=\frac{2K h}{A_+},\quad V_0=Ku^2,\quad
 P=up,\quad Q=\frac{p-jT}{Ku},\quad Z=K(X/n+I)/j .
$$
Here $u$ is a velocity scale, unrelated to the original Fourier
parameter in X152. In particular
$$
 \frac{G}{K}=2P Q-V_0 Q^2,\qquad
 t=1-\frac{V_0 Q}P,\qquad B=\frac{2Y}{P},\qquad Z=-F/B .
$$
On the open set the derivation $\partial=u D$ gives
$$
\begin{aligned}
 \partial\log u&=\omega=2(P-uX)-Inu,\\
 \partial\log K&=2(P-uX),\qquad \partial\log h=-Inu,\\
 \partial Z&=2P(Z-1)+2V_0 Q-jn u\ell(Z^2-1).
\end{aligned}                                                   \tag{1}
$$
In the last equation $\ell=1/K$. Use signed jets
$$
 P_i=u^{i+1}D^i p,\qquad Q_i=u^{i-1}D^i(p-jT)/K.
$$
Start with $P_0=P,\ Q_0=Q$ and iterate
$$
 P_{i+1}=(\partial-(i+1)\omega)P_i,\qquad
 Q_{i+1}=(\partial+2(P-uX)-(i-1)\omega)Q_i.                    \tag{2}
$$

Normalize the four reduced equations of [X152 U](../X152/signed.md)
by the multipliers $1,-j,K,1$ respectively and divide by
$K u^{-d}$ for $d=2,3,4,5$. In the program the $-j$ multiplier
is applied after the change of variables. The resulting equations
are polynomial in these jets, $\ell,u,V_0,Z$ and the following
two amplitudes from the second and index-three cubic harmonics,
$$
    f=\frac{u^3d_+}{jK}=\text{const}\cdot Ku,\qquad
    w=\frac{u^5 c_{3,+}}{K}=\text{const}\cdot(Ku)^2.
$$
Each constant is nonzero if the corresponding pair is present.
For this claim [shift_scale.py](shift_scale.py) substitutes
$X=jn(\ell Z-e)$, the first cosine and sine divided by $K/u$
equal to $2(1+c_a\ell^2u^2),-2je(1-c_a\ell^2u^2)$, and
analogously the two later pairs, retaining the opposite phases.
The index-one cubic divided by $K/u^5$ has factor $u^4$.
After collecting the coefficients at fixed powers of $u,\ell$,
use $u^2/\ell=V_0$ as often as needed. No denominator in these
coordinates remains. The [check](shift_scale.txt) also shows
that the opposite phases and index-one cubic do not occur through
order one in $u$ with $V_0$ held fixed.

As a second check, [the joint Laurent calculation](shift_audit.py)
keeps inverse variables $1/u,1/V_0$ and directly substitutes
the jets of $p,T$. For every term $u^a V_0^b$ it finds
$a\ge\max(0,-2b)$, including the opposite phases. A negative
power therefore pairs with $u^2$ to give $\ell$ with no
denominator. See [transcript](shift_audit.txt).

## Reaching the comparison scale

Take a rational $\beta$ and $K=h^{-\beta}R$, $R$ transcendental.
In entry 1 start at $\beta_*=0$. There $P\to1,\ Z\to1$ and
$Q\to C_0/(2R)$ using $Q=1/(YP(1+t))$.
For entry 2 choose a valuation above the section curve. In
[the divisor argument](zero_angle.md#an-euler-variable-on-the-curve)
let $\rho=\operatorname{ord}(r)/\operatorname{ord}(\ell)$.
Then $2\rho>1$ since $t=1$ on the divisor.
Here $u=rP$ with $P\to1$, so $h$ has order ratio $1+\rho$.
Put $\beta_*=1/(1+\rho)<2/3$. The residue of
$R=K h^{\beta_*}$ is nonconstant since its logarithmic rate
is 2. This gives an expansion at this weight over generic $R$.
Indeed the valuation restricts to the ordinary $h$ valuation
over $\mathbb C(R)$ after adjoining rational powers. The extension
to the function field is finite and we can take Puiseux expansions.
In this entry $P\to1,\ Z\to1$ and $Q\to 1/(2Y)$, with $Y$ a
nonzero constant times $R$ by its rate. Thus in both entries at
$R=\infty$ the residue of $Q$ vanishes.

If $f$ or $w$ occurs, stop at $\beta_e=1/2$. Otherwise stop
at $\beta_e=2/3$. In both entries $\beta_*<\beta_e$. For
entry 2 in the presence of such a pair, use
$V/Y=-f/P^3$ and the direct cubic scaling $N/Y$, whose
index-three coefficient is a nonzero multiple of $w/P^5$
up to decaying terms. Hence $Ku$ vanishes in residue.

Follow the algebraic functions $P-1,Q,Z-1$ from the starting
weight, using [the matching lemma](../X160/continuation.md)
with base $h,K$ and constant field $\mathbb C$. Omit identically
zero entries. To recall why this is valid, the characteristic
polynomials of multiplication give finitely many rational
breaks in the Newton polygons as the weight varies. On an open
interval a leading term has form $c h^{-m(\beta)} R^{m'}$
with $m$ affine. Comparison in the two orders at a break,
first in $h$ and then at $R=0$ or $R=\infty$, gives the lists
from the left and right respectively. For simultaneous matching
one makes the same subdivision for the products of degree at
most twice the extension degree. Their initial power sums fix
the finite list of joint tuples by interpolation, including
multiplicities. This argument applies to the functions themselves.
At each selected weight (1) determines the actual derivative
on the Puiseux series anew.

On an outgoing interval all three functions have strictly
positive order in $h$, by their zero limits at $R=\infty$.
Take the first weight where one ceases to have positive order,
or the stop weight if earlier. In the matching expansion there
all three are bounded and their residues tend to zero at a common
place above $R=0$. In particular $P$ is a unit. In residue,
$\partial=P E$ with $E=2R\partial_R$, by (1). The derivation
preserves orders since $u$ has positive order and both logarithmic
derivatives of $h,R$ are bounded. All jets in (2) are therefore
bounded. Use the same letters for residues.

If $Q\ne0$ in residue then $2P-V_0 Q$ is a unit near $R=0$.
Thus $Y=1/(Q(2P-V_0 Q))$ is finite at generic $R$ and has a pole
at $R=0$. The polar coordinates have finite residues as well
by logarithmic differentiation of $p,G$, $b=(a-\lambda)/t$
and $s=Eb+\lambda b$. The projections are finite by $B=2Y/P$,
$F=-ZB$, $V/Y=-f/P^3$ and $U=ZV$. This gives a nonconstant
algebraic curve on the projected section. If $V_0\ne0$ there,
$t$ varies, impossible by [the moving-angle proof](zero_angle.md).
Otherwise $t=1$. In the [constant-angle proof](zero_stationary.md)
use its Euler variable $R$ and $g=R/Y$. Here $g=o(R)$ at $R=0$.
That proof excludes this case **before** using this scale argument.

We are left with $Q=0$. All $Q_i$ vanish by (2). The normalized
first row is $2(P_1+2P)/3$. Thus $EP=2(P-1)$ and $P=1+cR$.
Equations (1) give $Z=1+c'R$. The normalized second row now
reads
$$
                  -2P(P-1)^2-f/2=0 .
$$
Here $f$ is zero or a nonzero constant times $R^2$. Comparison
at $R^3$ gives $c=0$, hence $f=0$. The third row gives
$$
 -24(Z-1)-2V_0(b_{02}-b_{20}+I b_{11}+3/2)=0.
$$
Since $V_0$ is zero or a nonzero constant times $R^3$, this
forces $Z=1$. See [the reductions](shift_scale.txt).
Thus no deviation occurs before the stop weight. At
$\beta_e=1/2$ one has $V_0=0$ and the last row is $3w/5=0$,
contradicting the presence of at least one of those two pairs.

## First correction at $\beta=2/3$

Here $V_0=4R^3/A_+^2$, $u=2Rh^{1/3}/A_+$, $\ell=h^{2/3}/R$.
With the later pairs in $f,w$ absent we have just reached
$P=1,\ Q=0,\ Z=1$ in residue. The third row and reality imply
$$
                 b_{11}=0,\qquad b_{02}=b_{20}-3/2.
$$
Take the first common order of perturbation, the minimum of
$1/3$ and the positive orders of $P-1,Q,Z-1$. Write $p,q,d,U$
for the coefficients at this order in $P-1,Q,Z-1,u$, allowing
individual zeros. At least one is nonzero. In particular
$EU=2U$. Put $v=V_0$. Equations (1) give $Ed=2d+2v q$.
The linearized jet steps in (2) on these coefficients are
$$
 \begin{aligned}
 p_{i+1}&=(E-2(i+1))p_i-(i+1)(2p+InU)(-2)^i i!,\\
 q_{i+1}&=(E+4-2i)q_i .
 \end{aligned}
$$
The $h$ derivative cannot affect this order since it is multiplied
by $u$. In the first formula the base jets are constants and
$X\to-In$. The polynomial comparison in
[shift_linear.py](shift_linear.py) verifies the following
identities, [output](shift_linear.txt).
The [Laurent check](shift_audit.txt) varies the original scaled
jets of $p,jT$ separately before forming their difference.
All four linear forms agree coefficient by coefficient.

Write $L_1$ for $3/2$ times the normalized first row at this
order and $L_2$ for the normalized second. Then
$$
 \begin{aligned}
 L_1&=(E-2)p+4(E^2-4)q,\\
 (E-10)L_1-4L_2&=E(E-2)\{8(E+2)q+v q\}.
 \end{aligned}
$$
Thus $8(E+2)q+v q=c_0+c_1 R$ for constants $c_0,c_1$.
Any algebraic solution is rational. Indeed its normalized
trace solves the same equation, while a nonzero difference
would have logarithmic derivative $-2-v/8$, unbounded at
infinity. A rational solution has no finite pole off zero by
the derivative. Its least Laurent exponent is at least $-1$
by the multiplier $8(2m+2)$, but its greatest is at most
$-2$ by the cubic $v$. Hence $q=0$.

Now $Ep=2p,\ Ed=2d$. Thus $p,d,U$ are constant multiples
of $R$. The remaining rows have the form
$$
\begin{aligned}
 0&=v(p-InU)-48p-24d+
             (12In+24j\,\mathrm{pp}/n-48j I_2)U,\\
 0&=v(-4p/5+2InU/3)+256p/5+128d/5+
          (-64In/5-128j\,\mathrm{pp}/(5n)+256j I_2/5)U .
\end{aligned}
$$
The two terms of degree four force $p=U=0$ since $n\ne0$.
The first row then gives $d=0$, a contradiction. This rules
out both entries.
