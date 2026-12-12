# Bending a radial reference with arbitrary phases

**CLAIM, written proof for review.** This extends the finite-modulation
argument in [finite.md](finite.md). Both the reference and the
perturbed cells may lack reflection symmetry. The new ingredient
is a pole test on the formal streamline relation.

## 1. Scope

Use the same setting as [finite.md §1](finite.md), now allowing
arbitrary sine, cosine and mean modes of $v$ through a fixed
cutoff $K$. The straight radial limit, up to an additive constant,
is
$$
 V(r,t)=\sum_k q_k(t) X_k,\qquad X_k=I_0(kr),\quad Z_k=I_1(kr),
 \qquad
 q_k=A_k\sin kt+B_k\cos kt,\qquad p_k=q_k'/k .
$$
Sums run over $1\le k\le K$, with some active term. As there,
assume the actual section graphs at $t=0$ converge in $C^1$
to a circle $r=r_*>0$, and the potentials converge smoothly on
a common neighborhood of the closed disk to this reference.
The assertion uses two additional hypotheses.

* $t=0$ is a strict local extremum of the reference line radius,
  with $L=1+V_t>0$ on the line near this time.
* Its stream value $C$ defined below is nonzero.

These hold after choosing a suitable section on a regular
nonconstant periodic radial tube of positive angular speed on
the filled disk and a collar. Indeed at a maximum of the radius
the section is as required and $C=\int_0^{r_*}sL(s,0)\,ds>0$.
One needs the common neighborhood at this chosen section.

Then no sequence with $\delta=1/n\to0^+$ can have a common
QP waveform, even just locally in time about the section. As in
[finite.md §1](finite.md), convergence of section graphs
upgrades to smooth convergence from a fixed potential-time
trace. We use $J=V_r$, $b^2=L^2+J^2$, so
$$
 \begin{split}
 L&=1+\sum k p_k X_k,\qquad J=\sum k q_k Z_k,\\
 S&=L_r=J_t=\sum k^2p_k Z_k,\quad
 U=L_t=-\sum k^2 q_k X_k,\quad J_r=-U-J/r,\\
 \Psi&=r^2/2+r\sum p_k Z_k=C.                               \tag{1}
 \end{split}
$$
The reference line has $r'=J/L$. The radial mean mode is constant
by regularity. The proof of [finite.md §§2–3](finite.md) that (1)
is the only algebraic relation in $r,X_k,Z_k,z=e^{it}$ applies
without change. In fact the coefficients $p_k$ are Laurent
polynomials and the same linear primitivity proof applies. The
nonconstant radius permits using $r$ as local parameter off the
turning point.

## 2. Displacement equation on the formal streamline

Consider an angular mode $m\ge1$, with metric variation $d r$
in that mode, $d=0$ unless $m=1$. Write
$$
 W=b_0 r^m+\sum f_k(t) I_m(kr)
                  -\frac d2(r V+r^2 J),                    \tag{2}
$$
where $f_k$ are arbitrary combinations of $\sin kt,\cos kt$.
These are exactly the regular first variations by the linearized
vacuum equation, using [finite.md (1)](finite.md) and allowing
the harmonic mean mode. In the function field of (1) use
$D=\partial_t+(J/L)\partial_r$, which preserves (1). The
waveform and tangency equations [finite.md (2)](finite.md)
read
$$
 \begin{split}
   D W-\alpha W + (D J-\alpha J)Y&=d r L,\qquad
    \alpha=(L D L+J D J)/(L^2+J^2),\\
   D Y&=(W_r+J_rY)/L-J(W_t+S Y)/L^2+2d rJ/L .                \tag{3}
 \end{split}
$$
The coefficient $D J-\alpha J=b(J/b)'$ is not identically
zero on the line, by the extremum and nonconstancy. Thus the
displacement $Y$ is rational in this function field and satisfies
both equations there. This is the same elimination and lifting
as in [finite.md §3](finite.md).

## 3. Two or more active reference frequencies

Put
$$
  N=(L^2+J^2)(D J-\alpha J)
     =(L^2-J^2)S-2LJ U-LJ^2/r .
$$
Over $\mathbb C(r,z)$ the only restriction on the $Z_k$ is
$\sum p_k Z_k=C/r-r/2$, and the $X_k$ are free. In particular
$J$ varies freely (as a linear coordinate on this affine
hyperplane) and $S$ is generically nonzero. The columns
$(k p_k)$ and $(-k^2 q_k)$ are independent as vectors, since
the logarithmic derivatives $p_k'/p_k$ for distinct active
frequencies cannot agree identically. Thus $L,U$ are independent
affine coordinates in the $X_k$.

At the generic divisor $N=0$ with $LJ\ne0$, solve for
$$
 U=\frac{(L^2-J^2)S}{2LJ}-\frac{J}{2r},\qquad
 D L=U+JS/L=\frac{(L^2+J^2)S}{2LJ}-\frac{J}{2r}=:E_0 .
                                                                    \tag{4}
$$
The divisor is transverse to $D$ at its generic point. To check
this, on (4) $D J=J E_0/L$, so differentiation gives
$$
 D N=(L^2-J^2)D S-2LJ D U-J^2 E_0/r+J^3/r^2.
$$
Let $L\to0$ formally at fixed generic $r,z,Z_k$ with
$X_k=g_k/L+O(1)$ satisfying the specified affine coordinates.
We may take
$$
   \sum k p_k g_k=0,\qquad -\sum k^2 q_k g_k=-JS/2,
              \qquad \sum k^3p_k g_k\ne0.
$$
Indeed the first two constraints are independent, and the
third linear form is not proportional to the first, so it need
not vanish on that affine set. The bounded and higher terms
can be chosen by the same two independent coordinates. Now
$D S=\partial_t S+(J/L)(\sum k^3 p_k X_k-S/r)$,
$D U=-\sum k^3 p_k X_k-(J/L)\sum k^3q_k Z_k$.
The sole order $L^{-2}$ term in $D N$ is
$-J^3(\sum k^3 p_k g_k)/L^2$. This proves transversality.

A pole of $Y$ on this divisor would increase in order under
$D$ since $DN$ is generically nonzero, contradicting the second
line of (3), whose coefficients are regular there. Equivalently,
in coordinates using $N$ instead of $U$ the leading derivative
of a term $aN^{-j}$, $j>0$, is $-j a (D N)N^{-j-1}$.
Thus the first equation gives on (4), where $\alpha=E_0/L$,
$$
           L W_t+J W_r-E_0 W-d r L^2=0 .                    \tag{5}
$$

By the Bessel recurrence, $W$ is affine linear in the combined
$X_k,Z_k$ over $\mathbb C(r,z)$. In the same formal limit
$X_k=g_k/L+O(1)$, the order $L^{-2}$ term of (5) comes only
from $-E_0 W$. Consequently the row of $X$ coefficients of $W$
vanishes on every $g$ satisfying the first two constraints above.
Their linear span is the entire kernel of the first row because
the second prescribed value is nonzero. Hence the $X$ part of
$W$ is proportional to $L-1$. For $m=1$ that row is
$-d r(q_k)/2$ by (2). The vectors $(q_k)$ and $(k p_k)$ are
not proportional. If $q_i/q_i'=q_j/q_j'$ identically for two
active indices, $q_i/q_j$ would be constant, impossible.
Thus $d=0$ in all modes.

Write $W=\lambda L+D_0$ with $\lambda\in\mathbb C(r,z)$
and $D_0$ affine linear in $Z_k$. On (4), (5) becomes
$$
  L^2\lambda_t+J L\lambda_r+L\partial_t D_0+
                    J\partial_r D_0-E_0 D_0=0.              \tag{6}
$$
At fixed $L,U$ vary the remaining $X$ coordinates. Only
$\partial_r D_0$ can depend on them, with $X$ coefficients
$k$ times the $Z_k$ coefficients of $D_0$. Thus the latter
coefficients lie in the span of $(p_k),(k q_k)$. This is a
statement over $\mathbb C(r,z)$ by linear algebra, valid also
when $K=2$. On the streamline we therefore have
$$
             W=\lambda L+\beta J+\gamma,
                  \qquad \lambda,\beta,\gamma\in\mathbb C(r,z).
$$
Use $D$ to differentiate this equality on the streamline.
On $N=0$ both $D L=E_0$ and $D J=J E_0/L$, so (5) reduces to
$$
  L^2\lambda_t+LJ(\lambda_r+\beta_t)+J^2\beta_r
             +L\gamma_t+J\gamma_r-E_0\gamma=0 .
$$
The $1/L$ term forces $\gamma=0$. Since $L,J$ are free we
get $\lambda_t=\beta_r=\lambda_r+\beta_t=0$. It follows that
$\lambda_r=-\beta_t$ is constant, hence zero since the derivative
$iz\partial_z$ of a rational function cannot be a nonzero
constant. Thus $\lambda,\beta$ are constant.

Compare $X$ coefficients again, writing
$I_m(kr)=P_m(kr)X_k+Q_m(kr)Z_k$. For $m=1$, $P_1=0$, so
$\lambda=0$, and
$\sum(f_k-\beta k q_k) Z_k+b_0 r=0$ on (1).
For this to be a multiple of
$\sum p_k Z_k-(C/r-r/2)$, the multiplier must depend only
on $z$ by comparison of $Z_k$ coefficients. The constant
term and $C\ne0$ force both the multiplier and $b_0$ to vanish.
Thus $W=\beta J$ identically. For $m\ge3$, $P_m$ is nonconstant
of degree $m-2$ in $1/(kr)$, so
$f_k P_m=\lambda k p_k$ forces $\lambda=0$ and all $f_k=0$.
Then $b_0 r^m=\beta J$ forces both constants to vanish.
For $m=2$, $P_2=1$, $Q_2=-2/(kr)$, so $f_k=\lambda k p_k$
and (1) gives
$$
            W-\lambda L=b_0 r^2-2\lambda C/r^2=\beta J .
$$
Again all constants vanish. This finishes the fixed-mode test
with at least two active frequencies.

## 4. A single active reference frequency

Let $i$ be the active positive integer index in this paragraph.
At the turning point $J(r_*,0)=0$, so $q_i=a_i\sin it$ with
$a_i\ne0$. Decompose the linearized equations (3) by reflection.
The sine part of $W$ pairs with the even part of $Y$ and the
metric forcing, while the even part of $W$ (including the mean)
pairs with the odd part of $Y$ and zero metric forcing. Indeed
$r,L,b$ are even, $J$ is odd, and $D$ switches parity.
[finite.md §4](finite.md) applies
to the first pair, so $d=0$ and the only surviving sine variation
is translation in mode one.

For the second pair, on the generic formal section $t=0$
we have $J=0$, $U=0$, $Y=0$, and $DY=W_r/L$ by (3).
Here $Y=0$ follows directly from the first equation there, with
$S\ne0$. Differentiate that equation once along $D$. Since
$D^2 W=W_{tt}+S W_r/L$ and
$D\alpha=L_{tt}/L+2 S^2/L^2$, we get
$$
       L^2 W_{tt}+2 S L W_r-(L L_{tt}+2 S^2)W=0.
$$
This is polynomial in $X_k,Z_k$ with coefficients rational in
$r$. Thus we may set $L=0$ **after** clearing the denominators.
Now $X_i=-1/(i a_i)$, $Z_i=(C/r-r/2)/a_i$, and
$S=i^2(C/r-r/2)$ is nonzero generically. We get $W=0$ under
this specialization. Comparing the free $X_k,Z_k$ for inactive
indices kills all their cosine coefficients. The remaining
identity is
$$
    b_0 r^m+\frac{f_i(0)}{a_i}
       \left(-P_m(ir)/i+Q_m(ir)(C/r-r/2)\right)=0 .
$$
The recurrence gives $Q_m$ of degree $m-1$ in $1/(ir)$ with
nonzero leading coefficient. The $r^{-m}$ term and $C\ne0$
give $f_i(0)=0$, hence also $b_0=0$. There is no even
potential variation. This use of $i$ as an index is unrelated
to the imaginary unit in $z=e^{\mathrm i t}$.

In both §§3 and 4, substitution into (3) shows that $W=\beta J$
in mode one gives $Y=-\beta$, and zero $W$ gives zero $Y$.
Uniqueness follows as in [finite.md §4](finite.md).

## 5. Nonlinear conclusion

We spell out how to combine the nonlinear arguments already proved
for the two special cases. First shift the section by a small
time so that the varying centered radial reference has exactly zero
radial velocity there. As in [cyclic.md §5](cyclic.md), for each
candidate shift take the shifted actual section, center it, and
solve on a common larger disk about that center for straight
coefficients with the actual outer data, using the shifted time
origin. This is possible for all sufficiently small shifts by the
fixed collar. The comparison radial derivatives at the mean radii
and shifted time zero converge uniformly in the shift to
$J(r(t),t)$, since the limiting shifted section is the circle of
radius $r(t)$ and the straight limit solves the Dirichlet problem
on the comparison disk. They are continuous in the shift.
The strict analytic extremum makes the limiting derivative
change sign across its isolated zero. We may thus take shifts
tending to zero with the required property. A common shorter
time interval still remains.

Now apply the normalization in [finite.md §5](finite.md) with
$E$ the maximum of $\delta$, all shape coefficients, and all
nonzero angular coefficients of the straight correction at the
mean radius, including both sine and cosine and the temporal mean.
For angular mode $m$ the mean radial factor is $(r/r_0)^m$.
The same collar interpolation, quadratic Taylor bound and smooth
convergence of the metric correction apply. Equation (2) includes
the full first-variation forcing for each mode. Sections 3 and 4
therefore give $\delta/E\to0$, zero normalized mode one after
centering, and exclude all bounded maximizing frequencies exactly
as in [finite.md §5](finite.md).

For a maximizing $m\to\infty$ use the high-frequency argument of
[finite.md §5](finite.md) with the non-even rescaling of
[cyclic.md §5](cyclic.md). In detail $D_a=r(t)-r_0$ at the moving
radial reference now has zero constant and linear term. Some Taylor
coefficient of order $2$ through $2K+1$ has nonzero limit since
$J(r_*,t)$ is a nonzero trigonometric polynomial of degree $K$
vanishing at $0$ and the equation is $r'=J/L$. Use precisely the
two maxima in [cyclic.md §5](cyclic.md) with $\mu=m/r_0$,
so $m\sigma^2$ is bounded below. Expand through degree $K$ in
$k^2/m$, including $k=0$. All positive coefficients are $O(1/m)$
as shown in [finite.md §5](finite.md), and the remainder costs
$O(m^{-K-1}\sigma^{-2K})=o(1)$. Thus (13) of [weak.md](weak.md)
holds, and after multiplying the scaled displacement by the
constant $L(r_*,0)>0$ the same polynomial contradiction follows.
This proves the assertion without a regularity assumption on
the parameter dependence of a proposed branch.

At finite modulation the reference still has to be radial. The
restriction to finitely many cell frequencies is essential in the
Bessel and Taylor arguments as given here.
