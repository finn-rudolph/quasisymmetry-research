# Axis tests for the remaining periodic waveforms

X140, R21. CLAIM pending review. The arguments concern (54) in
[flat.md](flat.md) and also the centre of nonzero degree in
[individual.md §4](individual.md), where the rank-one disk map may
have folds. Use the least magnetic orbit, unit axis speed and arclength
period $\mathcal L$. Thus the waveform frequency in potential time is
$\Omega=2\pi j/(q\mathcal L)$ with $j,q$ coprime and positive, using
the **local** order $q$. Write $H=B(G)$ here.

**Conclusions.**

* In rank one the oriented axis determines the normalized field uniquely.
  No common nonlinear waveform or profile $h$ has to be prescribed.
  In particular a nonzero-degree centre of either rank cannot have
  **any improper Euclidean symmetry of its axis**, even allowing folds.
* If the axis is preserved by a proper Euclidean motion acting by the
  arclength shift $\mathcal L/n$ on it, then
  $$
                  \frac{qn}{\gcd(j,n)}\le3 .                       \tag{66}
  $$
  Rank one requires the bound two. In rank two, if the left side is
  three, the field inherits this symmetry and the first nonradial
  order in [regularity.md](regularity.md) is precisely three.
  In particular for $q=2,3$ in rank two one needs $n\mid j$.

Use the single-valued complex function $\xi=e^{i\Omega t}z(a)$
on the tube about this orbit. By (54),
$(F,G)=\mathcal F(\xi)$ with a fixed analytic plane map having
invertible derivative at zero. As in flat.md §2 this gives
$H=h(F,G)$ with analytic $h$, $h_F=-\Omega^2$, $h_G=0$ at $(1,0)$.
This is true also at a rank-one centre, since the plane map does not
involve $dz$. On each physical normal plane the function $\xi$ has
isolated zero of local degree $+1$ or $-1$, with the same degree all
along the axis. Indeed projecting along $Y=B/F$ to the section is
a local transverse diffeomorphism, and the phase factor has a
continuous local argument.

## 1. Uniqueness in rank one

The zeros of curvature are simple zeros of the vector $T'$ for
unit tangent $T$. On the arclength cover they occur precisely at
the zeros of a real sinusoid $p$ of frequency $\Omega$, by
[flat.md §2](flat.md). These assertions use only rank one of $dz$.
Thus the spacing determines $\Omega$ and $p'/p$. Use the signed
Frenet frame near a zero, with $T'=k e_1$, $k=p\beta$ for a positive
analytic $\beta$ and a choice of amplitude of $p$. The frame extends
analytically since $T'$ has a simple zero. As in (55), where $p\ne0$,
$$
     \nabla F=2k e_1,\qquad \nabla G=2 p'\beta e_1 .
$$
These formulas extend through the zero by continuity. The matrix
$A=DB$ is determined on the axis. Its action on $T$ is given by
$T'$, its action on $e_1$ follows from
$\nabla G=A\nabla F+D_B\nabla F$ on the moving arcs, and it is
symmetric and trace free.

Compare two fields with this same oriented axis. Tildes denote
the second field. If they differ, take the first nonzero homogeneous
transverse term $P$ of the harmonic potential difference after matching
the additive constant. Its degree is $N+1$ with $N\ge2$ by equality
of $A$ along the axis. Use coordinates $a,b$ along $e_1,e_2$. As in
(17), $P$ is planar harmonic, $F-\widetilde F=O(\delta^{N+1})$,
and the degree $N$ term of $G-\widetilde G$ is $2k P_a$. The tangent
derivative in a Frenet tube with torsion $\tau$ is
$(\partial_L+\tau(b\partial_a-a\partial_b))/(1-ka)$, so it preserves
degree bounds even with the signed frame. Write $\mathcal D$ for the
operator induced on a homogeneous term by $B$, namely $\partial_L$
plus the linear transverse variational velocity acting on $a,b$.
It is analytic through the zero. The degree $N$ term of $H-\widetilde H$
is
$$
                   \mathcal D(2k P_a)+2p'\beta P_a .                \tag{67}
$$
Indeed the second summand is the degree $N$ part of
$(B-\widetilde B)\widetilde G$.

On the other hand $H-\widetilde H=h(F,G)-\widetilde h(\widetilde F,
\widetilde G)$. Replacing the two arguments of $\widetilde h$ by
$F,G$ costs order at least $N+1$, since $\widetilde h_G(1,0)=0$.
All terms of $h-\widetilde h$ below degree $N$ in $(F-1,G)$ vanish.
Otherwise the first would give that degree in physical coordinates
somewhere, by substitution of $(2ka,2p'\beta a)$, since $p'/p$
takes an interval of values. Hence (67) is a scalar multiple of
$a^N$ for every $L$, including zero as a possible scalar.

Take $L=0$ at a curvature zero and the first nonzero Taylor coefficient
$P=L^s P_*+O(L^{s+1})$ in $L$. The coefficient of $L^s$ in (67) is
$$
                       2k'(0)(s+2)\partial_a P_* .
$$
It is nonzero and planar harmonic of degree $N\ge2$. It cannot be a
multiple of $a^N$. This proves the uniqueness.

Suppose now an isometry with linear part $O$ maps the axis onto itself,
acting by $L\mapsto\epsilon L+L_*$ for $\epsilon=\pm1$. Denote the
isometry by $R$. The field $\widetilde B=\epsilon O^t B\circ R$
has the same oriented axis and the same rank-one property. This follows
also directly from the two displayed gradients, since the sinusoid
$p(\epsilon L+L_*)$ has the same zeros. The new profile for $H$ is
$h(F,-G)$ in case of a reversal. By uniqueness $F\circ R=F$ and
$G\circ R=\epsilon G$. The induced target map of $\xi$ is therefore
$\mathcal F^{-1}\circ L_\epsilon\circ\mathcal F$,
where $L_\epsilon(v,w)=(v,\epsilon w)$.
It has degree $\epsilon$. But $R$ between oriented normal planes
has degree $\epsilon\det O$. The nonzero degree of $\xi$ forces
$\det O=1$. In rank two the improper case was already excluded by
the torsion integral in flat.md §3. Finally a shift $\mathcal L/n$
must preserve the curvature zeros in rank one, hence $2j/(qn)$
is integral. This gives the claimed bound two.

## 2. Cyclic shifts in rank two

Let $R$ be a proper isometry acting by the shift $\Delta=\mathcal L/n$.
Here $k>0$. Use the notation of flat.md §3, writing $a_0,d_0$ for the
coefficients there to distinguish them from transverse variables $a,b$.
Thus $x=k'/k$ and
$$
 \nabla G/2=k(a_0e_1+d_0e_2),\quad
 d_0=c/k^2,\quad a_0'=-\Omega^2-a_0^2-d_0^2+2\tau d_0,\quad
 A_\perp=\begin{pmatrix}a_0-x&d_0-\tau\\ d_0-\tau&x-a_0\end{pmatrix}.
$$
Here $4c=W|_\Gamma\ne0$ is constant. Each field pulled back by $R^s$
has the same $d_0$, since $k$ and torsion are invariant under this
shift. It also has the same $a_0$. Indeed a shift of $a_0$ solves the
same scalar Riccati equation. Two different solutions are strictly
ordered by uniqueness, impossible for a shift of a periodic function.
Thus all these fields agree through their first derivatives along
the axis. They have the same profile $h$ since the shift preserves
orientation.

If $A_\perp=0$ identically, $a_0=x$, $d_0=\tau$, and the complex
function $K=k\exp(i\int\tau\,dL)$ satisfies $K''=-\Omega^2 K$.
Indeed the imaginary part of $K''/K$ is $2x\tau+\tau'=0$, and
the real part is the Riccati equation. Thus $k^2$ is a constant
plus a real sinusoid at frequency $2\Omega$. It cannot be constant,
since constant curvature and constant nonzero torsion would give a
nonclosing helix. So $2j/(qn)$ is integral, proving even the bound
two here.

Suppose $A_\perp$ is not identically zero. Compare the original field
and each pullback as in §1. If there is a first difference $P$ of
degree $N+1\ge3$, the degree $N$ term in $H-\widetilde H$ must vanish
because $h$ is common and $h_G(1,0)=0$. It is
$$
              \mathcal D(2kP_a)+2k(a_0P_a+d_0P_b).
$$
Use $\zeta=a+i b$, $P=\operatorname{Re}(C(L)\zeta^{N+1})/(N+1)$
and $Q_0=(a_0-x)+i(d_0-\tau)$. The linear variational velocity is
$-i\tau\zeta+Q_0\bar\zeta$ in these coordinates. Dividing by $2k$
gives the identity
$$
 \operatorname{Re}\left[
 (C'+(x+a_0+i(d_0-N\tau))C)\zeta^N+
       N Q_0 C |\zeta|^2\zeta^{N-2}\right]=0.                      \tag{68}
$$
If $N\ge3$, separation of harmonics gives $Q_0 C=0$, impossible on
an arc with $Q_0\ne0$. Thus any difference starts at $N=2$. There
$\operatorname{Re}(Q_0 C)=0$ and the first coefficient in (68)
vanishes. In particular $C$ lies in a fixed real line at any chosen
point with $Q_0\ne0$ and cannot vanish there, by the scalar linear
ODE. The corresponding covector difference is
$$
                 d(W-\widetilde W)=4k^2 d(P_{ab})
                        \quad\text{at the point}.
$$
This follows by differentiating the cross product, as in flat.md §3.
It is nonzero for a nonzero harmonic cubic. Consequently all these
covector differences lie in one real line, and a vanishing difference
of covectors implies equality of fields.

Let $J_*=\det D\mathcal F$ and let $J_z$ be the signed mode Jacobian
on the section. We have $W=F J_*(\xi)J_z(a_*)$ in flow coordinates
$(a_*,t)$. At the chosen axis point $L$ and the point shifted by
$s\Delta$, the pullback gives the same first derivatives of $F,G$
and hence of $\xi$. The disk covector from $J_z$ in this formula
is $dJ_z(0)$ applied to $e^{-i\Omega L}d\xi$ for the first point
and to $e^{-i\Omega(L+s\Delta)}d\xi$ for the shifted one. These
use the same initial section on the cover. The terms from
differentiating $F J_*(\xi)$ cancel. Thus if $dJ_z(0)\ne0$ and
the rotation through $\Omega\Delta$ has order at least three, the
two covector differences for $s=1,2$ are linearly independent. This
follows since three distinct points of a circle are not collinear,
and $d\xi$ is invertible on the normal plane. That contradicts (68).

Therefore if that rotation has order at least three, the field is
invariant under $R$. Indeed $dJ_z(0)=0$ and the covector differences
vanish. Now $\xi\circ R=\xi$ and $R$ advances potential time by
$\Delta$, since it preserves $B^\flat$ with that advance on the axis.
It follows from the formula for $W$ that $J_z$ is invariant under
rotation of $z$ by $-\Omega\Delta$. The nonradial term through degree
three required by flat.md §2 forces the order to be at most three.
At order three that term has degree three. The order is exactly
$qn/\gcd(j,n)$, proving (66).
