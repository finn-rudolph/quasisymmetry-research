# Separated flux and return

X146, internal derivation (CLAIM). Notation from [sections §§1–2](sections.md). This argument gives the transform hypotheses, and applies even to closed lines whose displayed level might leave the regular chart elsewhere.

## 1. Three Abelian differentials

Put
$$
 a=x+y,\quad d=x-y,\quad z=2K+2i(\tau-K'/2),\quad
 H=k^2s^2,\quad \alpha=(1-k)^2,\quad\beta=(1+k)^2 .
$$
In the definitions of $P,E$ view $\lambda,\nu,\mu$ as functions of $a,d,z$ respectively, with axis offsets retained. Define
$$
 Q(a)=-\left(\frac{\mathrm{sn}' w}{\mathrm{sn} w}\right)^2,\qquad
 w=K+a/2+iK'/2 .
$$
The Jacobi quartic gives $Q'^2=Q(Q-\alpha)(\beta-Q)$. Its periods are $4K,2iK'$ (the reciprocal shift leaves $Q$ unchanged). It is even, $Q(0)=\alpha$, $Q(2K)=\beta$, $Q(iK')=0$, $Q(2K+iK')=\infty$. It increases strictly on $[0,2K]$ since the only real critical points are multiples of $2K$. To check this, note that $|\mathrm{sn}w|^2=1/k$ by the reciprocal shift, and real or purely imaginary $\mathrm{sn}w$ occurs just at those multiples by the addition formula. The zero and pole are double, once each per period parallelogram, seen also from the zeros/poles and stationary points of $\mathrm{sn}$. Further,
$$
 Q(z)=\Lambda^2/(r^2 c^2)\ge\beta
$$
for real $\tau$, with equality at $\tau=K'/2\bmod K'$ and poles at $K'\mathbb Z$.

Suppress the common factor $\sigma/\kappa^2$ in the flux form in $x,y,\tau$ coordinates. The remaining form is
$$
 \frac14 ds\wedge(\lambda\,\omega_a+\nu\,\omega_d+\mu\,\omega_z),\quad
 \omega_a=\frac{A}{2s_d}da,\quad
 \omega_d=\frac{A}{2s_a}dd,\quad
 \omega_z=-\frac{2b}{s_x}d\tau .
$$
Here $s_d,s_a$ are partials at fixed other two coordinates. This follows by matching coefficients using the two cancellations in sections §1. On $s=\mathrm{const}$ we have
$$
 \omega_a+\omega_d+\omega_z=0,\qquad
 \omega_j^2=\frac{dj^2}{H-Q(j)},\quad j=a,d,z. \tag{2}
$$
The first identity follows by setting the three weights equal. For the second, the divergence cancellation holds for independent arbitrary weights. Hence each $\omega_j$ is closed on the level, so its coefficient locally depends just on $s,j$. For $a,d$ we can compute at $\tau=0$ and extend the squared identities analytically (vary the remaining coordinate in an open set at the section, then use closedness to extend off it).

In detail, there $p=\mathrm{sn}(w+b_0),q=\mathrm{sn}(w-b_0)$ with $b_0=d/2-iK'/2$. Set $W=\mathrm{sn}w$, $T=\mathrm{sn}b_0$. Then
$$
 A=2WT'/(1-mW^2T^2),\quad s=-2TW'/(1-mW^2T^2).
$$
Differentiation gives $(2s_d/A)^2=(W'/W)^2+m s^2$. Interchanging $y$ and $-y$ gives the formula for $d$. Direct substitution gives
$$
 \omega_z=\frac{2rc\,d\tau}{\Lambda\sqrt{1-H r^2c^2/\Lambda^2}} .
$$
All square roots here have positive sign in real nonsingular denominators. In particular $1-Hr^2c^2/\Lambda^2=J^2/(d_p d_q)>0$ with $J$ from sections §1. On any nonaxial compact orbit or torus covering $\zeta$ we therefore have $\alpha<H<\beta$.

On the real level, $a,d$ lie on the ovals $w_j^2=H-Q(j)$ over $[-a_H,a_H]$, $Q(a_H)=H$, by $|a|,|d|<2K$. The lift uses $w_a=2s_d/A,\ w_d=2s_a/A$. At simple turns $dj/w_j$ extends smoothly as $-2\,dw_j/Q'(j)$ on the level. Thus (2) and the field-line equation
$$
 \lambda\,\omega_a+\nu\,\omega_d+\mu\,\omega_z=0 \quad\text{along } B \tag{3}
$$
extend through turns. Both identities are meromorphic on complexification, using a finite cover for the label or the square roots as needed.

## 2. Actual return

On a displayed torus the $\tau=0$ section runs once around each oval in opposite orientations. Indeed $\omega_a=-\omega_d$ there, the weighted form is nonzero on the section tangent by transversality, and $a=0$ has just two points by radial monotonicity and $y=-x$. Choose positive $\omega_a$ there. The two periods of the closed form in (3) are
$$
 T(H)=2\int_{-a_H}^{a_H}
 \frac{\lambda(t)-\nu(t)}{\sqrt{H-Q(t)}}\,dt,\qquad
 L_b(H)=\int_0^{4N_fK'}\mu\,\omega_z .
$$
For the longitudinal period use the closed path $y=0,\ x>0$ on the level, where both oval windings vanish ($s_a=s_d=s_x/2>0$). From the flux form $2\pi I'=T/(4\kappa^2)$ and $2\pi J_{\rm pol}'=-\sigma L_b/(4\kappa^2)$, derivatives in $s$. In the coordinate on the section given by the integral of the weighted form divided by $T$, return is precisely rotation by $-L_b/T$ modulo 1, since the form is closed and kills $B$. This also specifies its lift with the preceding ribbon. An irrational return makes every orbit dense by the suspension description. On a rational level all lines close with the same number of circuits. These analytic period functions determine the transform without sampling.

In fact on **any** closed line in the chart with $H>\alpha$, let $b_0^*>0$ be its number of circuits, and $n_a,n_d$ the two oval degrees. The unweighted integral of $\omega_z$ vanishes over a circuit by antiperiodicity through $K'$. Thus (2) gives $n_d=-n_a$. If $n_a\ne0$ each whole oval is visited and the corresponding geometric weights are regular there. Equation (3) gives
$$
 n_a T(H)+b_0^* L_b(H)=0. \tag{4}
$$
If $n_a=0$ then $L_b(H)=0$ even when $T$ is undefined, since the two weighted oval integrals along degree-zero loops vanish (a loop omitting poles lies in an arc, or the form has no poles on that oval).

**The two times on closed lines.** For a displayed rational rotation in lowest terms with positive denominator $b_0^*$, the least period in potential time is $4\pi N_f b_0^*/(\kappa k)$. This follows from first return and the increment on a real section. To see the dependence of magnetic time on the full waveform, write $W_0=b^2+e^2-2h_0be+A^2$ and follow
$$
 \frac{dx}{d\tau}=\frac{b-h_0 e}{A},\qquad
 \frac{dy}{d\tau}=\frac{e-h_0 b}{A}.
$$
Over $0\le\tau\le4N_f b_0^* K'$ the strength in potential time is given parametrically by $F=W_0/D$, $d\Phi=W_0\,d\tau/(\kappa A)$. The least magnetic period and second magnetic-time strength moment are
$$
 \oint \frac{d\Phi}{F}=\int\frac{D}{\kappa A}\,d\tau,\qquad
 \oint F^2\,dt_{\rm mag}=\int\frac{W_0^2}{\kappa A D}\,d\tau .
$$
They must agree between lines of a transverse QS torus because the entire profiles agree up to translation in $\Phi$ and the generator commutes with both flows. The point of using the derivatives in [lift §3](lift.md) is that agreement of a few integrals by itself would not produce this translation. For parallel QS each waveform is constant, possibly with different line values.

A smooth invariant torus on which $s$ is nonconstant supplies uncountably many such $H$ by regular values of the restriction, whose components are closed magnetic lines. Thus one of countably many integer relations holds on a set with an interior accumulation point, hence identically on an interval by analyticity. A compact torus with constant $s$ must itself be a full displayed torus since its section curves are closed radial graphs by radial monotonicity and the convex chart about the axis. Where irrational displayed levels are dense, any other smooth first integral near a full displayed torus is constant on nearby such levels by density and hence on all by continuity. More locally, even if given only on an invariant open neighborhood, that neighborhood contains entire sufficiently close displayed tori by compactness and smooth dependence. Regular relabeling preserves the section test.

## 3. Paraboloidal formula

For $N_f>1$ the sum of $\mu$ against the alternating quarter-period signs vanishes, so return is identity. For $N_f=1$ the orientation in §2 gives
$$
 \frac{L_b}{T}=
 \frac{\cos(\pi\delta/K')}{\cosh u_0\cosh v_0\cosh(2K/\kappa)}. \tag{5}
$$
Here the even part of $\lambda-\nu$ is $4\cosh u_0\cosh v_0\cosh(a/\kappa)$ and $L_b$ is $16\cos(\pi\delta/K')$ times
$\int_0^{K'}\sin(\pi\tau/K')/\sqrt{Q(z)-H}\,d\tau$.
To compare, integrate $\cosh(a/\kappa)\,da/\sqrt{H-Q(a)}$ on the rectangle $|\Re a|\le2K,\ |\Im a|\le K'$ slit over $[-a_H,a_H]$. Choose square root $+i\sqrt{Q-H}$ on the right real segment. The square root exists off the slit by the paired simple zeros, and its reciprocal vanishes at the corner poles. On the upper lip the square root is positive, on the lower negative. On the two horizontal edges it is real with opposite signs by reflection, while the numerator also flips ($K'/\kappa=\pi/2$). Thus those integrals cancel. On the vertical edges the roots are opposite, $+i\sqrt{Q-H}$ at right and its negative at left. The outside integral equals twice the integral across the upper lip and also equals $4\cosh(2K/\kappa)$ times the sine integral above. This gives (5).

## 4. Ellipsoidal transform cannot be a nonzero constant

Write $N=N_f$, $\mu(\tau)=\mathrm{dn}^2((\tau-\delta)/(2\kappa)+K_t/2|1-m_g)$. Put
$$
 w(\tau)=\sum_{j=0}^{4N-1}(-1)^j\mu(\tau+jK'),\qquad
 W(\tau)=[w(\tau)-w(-\tau)]/2 .
$$
Then $L_b=2\int_0^{K'} W(\tau)\,d\tau/\sqrt{Q(z)-H}$, by the alternating signs and folding about $K'/2$. The meromorphic $w$ is even about $\delta-NK'/2$, antiperiodic under $K'$, with double poles at
$\delta-NK'/2+jK'+2i\kappa(2l+1)K_g$, alternating in sign (each occurs twice with equal sign in the sum). Hence its real periods are $2K'\mathbb Z$. Thus $W=0$ identically exactly for $\delta=NK'/2\bmod K'$, i.e. a real section aligns with a metric reflection.

Let $P_e(a)$ be the even part of $\lambda(a)-\nu(a)$. By changing variable $t=Q$ in the periods, ignoring fixed nonzero multipliers, we obtain
$$
 \begin{split}
 T&\ \propto \int_\alpha^H
 \frac{P_e(a(t))\,dt}{\sqrt{t(t-\alpha)(\beta-t)(H-t)}},\\
 L_b&\ \propto \int_\beta^\infty
 \frac{W(\tau(t))\,dt}{\sqrt{t(t-\alpha)(t-\beta)(t-H)}} ,
 \end{split} \tag{6}
$$
using $0<a<2K,\ 0<\tau<K'/2$. The second integral is analytic for real $H<\beta$. It vanishes identically only for $W=0$, by expanding at $H=0$ and using density of polynomials in $1/t$ on the compactified interval (the weighted measure is finite).

Suppose $T$ and $L_b$ proportional with nonzero ratio on any open interval where the entire radial ovals are regular. The first positive real pole of $P_e$ is $4\kappa R_0$ with $R_0=(u_0+v_0)/4$. The term $\nu$ has no real poles. This pole must be **beyond** $2K$. Otherwise continuation from below to the first pole gives divergence of $T$ while $L_b$ stays finite, or at equality gives power divergence versus at worst logarithmic divergence for $L_b$ (in (6) $P_e$ then has a simple pole in $\beta-t$). The regular ovals under consideration necessarily precede that first pole.

It suffices to compare logarithms at $H=\beta-\epsilon$. In the first integral set $x=\beta-t$. Its local kernel is $1/\sqrt{x(x-\epsilon)}$ from $\epsilon$ up to a small fixed $d_0$. The analytic part in $x$ of $P_e(a(t))$ is its even part about $2K$, since $Q$ is even there with simple quadratic turning. Its half-integer powers after multiplication by the analytic weight give only analytic terms in $\epsilon$, by $x=\epsilon+u^2$. In the second integral set $x=t-\beta$. The kernel is $1/\sqrt{x(x+\epsilon)}$ from zero to $d_0$, and $W$ is even about $K'/2$ so its numerator is analytic in $x$.

For a numerator $x^j$, the coefficients of $\log(1/\epsilon)$ in the two local integrals are respectively $\binom{2j}{j}4^{-j}\epsilon^j$ and $\binom{2j}{j}4^{-j}(-\epsilon)^j$. Indeed for $j=0$ use $x=\epsilon\cosh^2 v$ or $\epsilon\sinh^2 v$. For $j\ge1$ integrate the derivative of $x^{j-1}\sqrt{x(x\mp\epsilon)}$ to obtain the recurrence multiplying the previous coefficient by $\pm\epsilon(1-1/(2j))$. The upper boundary terms are analytic, and the decompositions sum normally for analytic numerators because for $|\epsilon|<d_0/2$ the analytic terms of the recurrence are bounded by a constant times $d_0^j$, with $d_0$ inside the Taylor radius. The parts away from the endpoint are analytic as well.

The opposite signs account precisely for the opposite choices of $x$ around $\beta$. Thus matching all logarithmic coefficients gives proportional Taylor series in $t-\beta$. Cancel the common analytic factor $1/\sqrt{t(t-\alpha)}$ and continue to get the meromorphic identity, up to a nonzero constant,
$$
 P_e(2K+2i(\tau-K'/2))+P_e(2K-2i(\tau-K'/2))\ \propto\ W(\tau).
$$
The left side has a pole at distance $2\kappa R_0-K>0$ vertically from $\tau=K'/2$, from the real $\lambda$ pole. Any other real $\lambda$ poles add with the same sign and $\nu$ is regular at real argument. The right side has no poles within imaginary distance $2\kappa K_g$, larger since $R_0<K_g$. This contradiction proves the assertion.

Thus on ellipsoids either a real section aligns and the return is identity, or no nonzero constant transform interval and no zero interval exist. In the latter case (4) precludes *any* compact invariant torus with varying $s$, and density makes the test on a displayed torus independent of the filling. In the former case $C\ne0$ is impossible by [sections §2](sections.md), and unless all real sections align the same section argument excludes both other cases. Only full alignment, $N=1,\ \delta=K'/2\bmod K'$, requires a further ellipsoidal argument.
