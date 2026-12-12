# Uniform exclusion for finitely many reversible harmonics at small modulation

**CLAIM for review.** The proof uses a moving-plane argument and a
linearization about round *straight* cells. It allows the harmonic
coefficients to be general analytic functions in the transverse
variables, including nonalgebraic functions. In particular there is
no hypothesis of an analytic branch in the small parameters, or of a
lower bound on the bending relative to any power of the modulation.

## 1. Statement

Use the scaled cylindrical coordinates and potential
$$
 \delta=1/n,\qquad q=(x,y)=(n(R-1),nz),\quad t=n\phi,\quad h=1+\delta x,
 \qquad n\chi=t+a v(q,t),\quad v=\sum_{k=1}^K u_k(q)\sin kt .
$$
Here $n$ is a positive integer, $K$ is fixed, and the vacuum equations are
$$
  \Delta u_k+\delta h^{-1}\partial_x u_k-k^2 h^{-2}u_k=0.
$$
Consider a sequence $a\to0^+$, $\delta\to0^+$. Let $D$ denote
the initial section domain at $t=0$, with smooth embedded boundary,
converging in $C^2$ to a smooth bounded Jordan domain $D_*$.
Suppose the $u_k$ are uniformly bounded and solve these equations
on a fixed open neighborhood of $\overline{D_*}$, with a nonzero
limiting modulation. Precisely, we can take a subsequence on which
$u_k\to U_k$ smoothly on compact subsets of a connected neighborhood,
with at least one $U_k$ nonzero on $D_*$. This compactness follows
from interior elliptic estimates given a nonvanishing lower bound
on some $\sup_{\overline{D_*}}|u_k|$.

**Assertion.** The swept boundaries cannot have the QP trace
$F=|B|^2=f(\chi)$ along this sequence. In particular, taking $n$
arbitrarily large at each small $a$ cannot circumvent the stress
obstruction in this class. The hypotheses ensure $h>0$, positive
angular speed, and a swept disk with a collar for all large indices.
Indeed the cell equation
$$
 q'=a h^2\nabla v/(1+a v_t),\qquad q(0)=q_0                   \tag{1}
$$
has excursions $O(a)$, and is reversed by $t\mapsto2\pi-t$.
The return is identity each cell. All transverse gradients use
scaled coordinates.

## 2. The limiting domain must be round

Suppose the trace holds. By [stress.md](stress.md), $\delta=O(a^3)$.
Along lines write
$$
 \tau=n\chi=t+a v(q(t),t),\quad
 F=\frac{(1+a v_t)^2}{h^2}+a^2|\nabla v|^2,
 \qquad T=\left\langle\frac{h^2}{1+a v_t}\right\rangle_t ,
$$
where $\langle\cdot\rangle_t$ is mean over $[0,2\pi]$.
Both $F$ at fixed $\tau$ and $T$ must agree for all starting
points $q_0\in\partial D$. For $T$ this follows also from
$T=\langle1/F\rangle_\tau$ by (1). At first order
$(F-1)/(2a)\to\sum k U_k(q_0)\cos(k\tau)$, so $U_k$ has
constant boundary value $c_k$ on $\partial D_*$. The inverse time
change and the ODE are smooth because their denominators stay
uniformly positive. The formula (5) of [stress.md](stress.md) for
$\delta=0$, and smooth dependence with $O(\delta)$ error at fixed
$v$, give
$$
  \frac{T-1}{a^2}\to
  \tfrac12\sum_k (k^2 U_k^2+|\nabla U_k|^2) .
$$
Thus $\sum_k|\nabla U_k|^2$ is constant on $\partial D_*$.

In $D_*$ each $U_k$ solves $(\Delta-k^2)U_k=0$. Terms with $c_k=0$
vanish. For the remaining indices put $P_k=U_k/c_k$, so
$0<P_k<1$ inside and $P_k=1$ on the boundary. Write
$d_k=\partial_\nu P_k>0$ for the outward derivative, using the
boundary point lemma. The condition is
$\sum c_k^2 d_k^2=\mathrm{const}$.

For clarity, here is the moving-plane proof for this last condition.
Choose any direction as the first coordinate $s$ and reflect the cap
$s>\lambda$ into $s<\lambda$, starting just below the largest $s$.
Stop at first contact away from the plane or when the plane meets
the boundary orthogonally. These are the usual two stopping events.
Indeed near the extreme end the boundary is a graph in the $s$
direction with outward normal having positive $s$ component,
uniformly in a band at the end by compactness. Start there, and
continue while the reflected open cap stays inside, there is no
boundary contact off the plane, and the outward normals at the cut
still have positive $s$ component. With strict positivity at the cut
a neighborhood of it is covered by the same local graph argument.
Off that neighborhood the reflected compact cap stays strictly
inside unless there is contact. Thus without either event one could
continue, and one must stop before passing the opposite end.

For $V_k=1-P_k$ the difference $w_k=V_k(\mathrm{reflected})-V_k$
is nonnegative on the cap and solves $(\Delta-k^2)w_k=0$. If one
difference vanishes identically on a cap component, all its
off-plane boundary reflects to the boundary because $V_k>0$ inside.
The component and its reflection, joined across the interior cut
points in its closure, then form a relatively open and closed subset
of the connected domain. This gives symmetry. Otherwise all the
differences are strictly positive inside each component. At contact
off the plane the outward derivative of $w_k$ is strictly negative.
Tangency there makes this $d_k(\mathrm{original})-
d_k(\mathrm{reflected})$, contradicting the constant sum of
squares.

At an orthogonal cut point take an interior tangent disk of radius
$r$ whose center lies on the plane. In the cap half of its annulus
$r/2<d<r$, with $d$ distance to the center, compare $w_k$ from below
with
$$
 \epsilon(s-\lambda)(\exp(-A d^2)-\exp(-A r^2)).
$$
For large $A$ its image under $\Delta-k^2$ is nonnegative
(the Laplacian contributes the factor $4A^2d^2-8A$ on the exponential).
On the inner semicircle the comparison holds for small $\epsilon>0$
by positivity and the boundary point lemma at its endpoints.
It holds on the remaining sides by nonnegativity. At the corner
the gradient of $w_k$ is zero, and the two pure second derivatives
vanish by odd reflection. Taking an inward diagonal gives
$\partial_s\partial_\nu w_k<0$. This derivative is
$-2\partial_s\partial_\nu V_k=2\partial_s d_k$ there, since
$e_s$ is tangent and $\nabla V_k$ is normal. Again the derivative
of the constant sum of squares gives a contradiction. We have
symmetry in every direction, with each plane through the centroid.
A bounded Jordan domain with these symmetries is a disk.

Hence $D_*$ has radius $r_*>0$ and all $U_k$ are radial about its
center. Their radial derivatives at $r_*$ are nonzero whenever
$c_k\ne0$. Convergence of $\partial D$ in fact holds in every
$C^j$. Choose one such $k$, take the $k$th cosine coefficient in
$\tau$ of $(F-1)/(2a)$ from any nearby starting point, and use
that it converges smoothly to $kU_k$ on a fixed annulus. The
boundary is a level of this function, and the radial derivative
is bounded away from zero there. The implicit function theorem
gives the stated convergence.

## 3. A normalization of all remaining defects

Shift the transverse origin close to the limiting center so that
$\partial D$ is $r=r_0+\rho(\theta)$ with zero first Fourier modes
of $\rho$ and $r_0$ the mean radius. This shift exists by the
implicit function theorem since changing center on a circle changes
the radial function to first order by minus the shift dotted with
the radial unit vector. Write $h=1+\delta(c+x)$ in the shifted
coordinates with bounded $c$. Throughout the proof $r_0\to r_*$.
In a disk of radius $r_*+\gamma$ about the shifted origin, for
fixed sufficiently small $\gamma>0$, replace $u_k$ by the solution
of $(\Delta-k^2)\tilde u_k=0$ with the same outer Dirichlet data.
On any slightly smaller disk this costs $O(\delta)$ in each fixed
$C^j$ by the equation, the maximum principle and interior estimates.
Decompose
$$
 \tilde v=\sum_k\tilde u_k\sin kt=V(r,t)+W(r,\theta,t),
 \quad V=\sum_k V_k(r)\sin kt,
$$
where $V$ is the angular mean and
$$
 W=\sum_{m\ne0} e^{im\theta}\sum_k w_{km} L_{k,|m|}(r)\sin kt,
 \qquad L_{k,m}(r)=I_m(kr)/I_m(kr_0).
$$
This follows by regularity at the center and separation of the
modified Helmholtz equation. Let $\rho_m$ be the Fourier coefficients
of $\rho$ and define
$$
 E=\max\{\delta/a^2,\ \sup_m|\rho_m|,\ \sup_{k,m}|w_{km}|\}.
$$
Then $E\to0$, $E>0$. Below all constants are uniform along the
sequence after passing to a subsequence.

On a fixed small collar of $r_*$, $W$ in any fixed $C^j$ norm is
$O(E^{3/4})$. Indeed at a larger fixed radius the Fourier
coefficients are bounded. The positive series
$$
 I_m(kr)=\frac{(kr/2)^m}{m!}
  \sum_{p\ge0}\frac{(k^2r^2/4)^p}{p!(m+1)\cdots(m+p)}       \tag{2}
$$
bounds $|w_{km}|$ by $C e^{-c_0|m|}$ for some $c_0>0$.
Interpolate this with $|w_{km}|\le E$ and take the collar
small enough that growth $(r/r_0)^{|m|}$ consumes less than
$e^{c_0|m|/4}$, with a strict margin for derivatives. The same
$O(E^{3/4})$ estimate holds for $\rho$ using the uniform bounds on
every derivative and Fourier interpolation. In particular if a
mode $m$ attains $E$ then
$$
             E^{1/2}(1+|m|)^j\to0
            \quad\text{for each fixed } j.                 \tag{3}
$$

For the straight metric $h=1$, use two maps of the potential and
the initial radial graph, given by
$$
       \mathcal P=(F-1)/(2a)\quad\text{at fixed }\tau,
       \qquad \mathcal Q=(T-1)/a^2.
$$
They extend smoothly to $a=0$ by the formula for $F$ and the
exact formula (5) in [stress.md](stress.md). Let $P_m,Q_m$ denote
their derivatives at the round reference $(V,r_0)$ applied to
$(W,\rho)$, in angular mode $m$. Only $w_{km},\rho_m$ enter
by rotation invariance. For every $m\ge1$, QP implies
$$
 \begin{split}
   P_m(\tau)&=O(E^{3/2}+\delta/a),\\
   Q_m+\mathbf 1_{m=1}r_0\delta/a^2
      &=O(E^{3/2}+(a+\|\rho\|_\infty+\delta)\delta/a^2).    \tag{4}
 \end{split}
$$
Here and below time errors are uniform. To verify the estimates,
first compare the true metric with the straight one at fixed $v$.
For $F$ this costs $O(\delta)$. For $T$ the explicit difference
at $a=0$ is $2\delta(c+x_0)+O(\delta^2)$ with
$x_0=(r_0+\rho)\cos\theta$, and the remainder in the difference
is $O(a\delta)$ by smooth dependence. Replacing $v$ by $\tilde v$
in the straight maps costs $O(\delta)$ after division since both
maps extend smoothly. Taylor expansion of the straight maps at
$(V,r_0)$ now has uniform quadratic remainder $O(E^{3/2})$.
For these Taylor bounds one only needs bounded derivatives through
a fixed order on a collar. More explicitly, along the segment in
data, the first two variational equations of (1) have bounded
coefficients, their forcing bounded respectively by $C N$ and
$C N^2$ after the first variation is bounded by $C N$, where
$N=\|W\|_{C^4}+\|\rho\|_\infty$. The same bounds hold for
the time inversion by its positive derivative and for the divided
straight maps by their regular formulas. Taking nonzero Fourier
coefficients gives (4), since the reference outputs are radial.

In mode one $\rho_1=0$. At $a=0$ the $K$ cosine coefficients of
$P_1$ are $k w_{k1}$, so uniformly for small $a$ these coefficients
control all $w_{k1}$. Also $|Q_1|\le C\max_k |w_{k1}|$. The first
line of (4) gives $\max_k|w_{k1}|\le C(E^{3/2}+a\delta/a^2)$.
In the second line absorb terms with small coefficients times
$\delta/a^2$ since $r_0\to r_*>0$. Hence
$$
   \delta/a^2+\max_k|w_{k1}|=O(E^{3/2}).
$$
For all large indices a mode $m\ge2$ must therefore attain $E$
(up to conjugation). Divide its data by $E$, writing
$A=\rho_m/E$, $w_k=w_{km}/E$. We have
$$
 \max(|A|,\max_k|w_k|)=1,\qquad
    |P_m|/E+|Q_m|/E=O(E^{1/2}).                             \tag{5}
$$
The rest of the proof shows that no such sequence of normalized
linear variations exists, including $m\to\infty$.

## 4. Exact straight-cell variations

Use physical cell time $t$ for the reference line $r(t)$ with
$r(0)=r_0$, and abbreviate
$$
  L=1+a V_t,\quad J=a V_r,\quad b=(L^2+J^2)^{1/2},
  \quad r'=J/L,\qquad
  W_m(r,t)=\sum_k w_k L_{k,m}(r)\sin kt.
$$
All functions in the following equations are evaluated at $r(t)$.
Partial derivatives keep the other coordinate fixed, primes
differentiate along the reference line. The radial displacement $Y$
at fixed $t$ satisfies
$$
   Y'=\frac{a}{L}(W_{m,r}+V_{rr}Y)
           -\frac{aJ}{L^2}(W_{m,t}+V_{rt}Y),\qquad Y(0)=A.     \tag{6}
$$
Angular displacement has no first-order effect on any radial
reference quantity. Linearizing $(F-1)/(2a)$ at fixed potential time
gives
$$
   P_m(\tau(t))/E
     =L b\left[(W_m/b)' + (V_r/b)'Y\right].                 \tag{7}
$$
Indeed at fixed $t$ the variation is
$L(W_{m,t}+V_{rt}Y)+J(W_{m,r}+V_{rr}Y)$.
Since $d\tau/dt=b^2/L$, the change in $t$ at fixed $\tau$ is
$-aL(W_m+V_rY)/b^2$, giving (7). Finally $Q_m/E$ is the variation
of $\langle (V_t^2+V_r^2)/L\rangle_t$ by (5) of
[stress.md](stress.md). Explicitly it is
$$
 \left\langle
  \left(\frac{2V_t}L -\frac{a(V_t^2+V_r^2)}{L^2}\right)
                    (W_{m,t}+V_{rt}Y)
       +\frac{2V_r}L (W_{m,r}+V_{rr}Y)
 \right\rangle_t.                                         \tag{8}
$$

Set $\mu=am/r_0$. Pass to subsequences for its limit, and for
limits of the normalized $A,w_k$. Write $V^*$ for the limiting
radial potential and
$$
         D(t)=\int_0^t V^*_r(r_*,v)\,dv.
$$
This is a nonconstant even trigonometric polynomial of degree $\le K$
by §2. Smoothly, $(r(t)-r_0)/a\to D(t)$.

## 5. Bounded $\mu$

If $\mu\to0$, (2) gives $L_{k,m}(r(t))\to1$ and its first radial
derivative is $O(m)$ there. Equation (6) gives $Y=A+o(1)$, and
(7) implies in the limit
$$
               w_k=-A (V^*_k)'(r_*).
$$
Here $V^*_k$ denotes the coefficient of $\sin kt$ in $V^*$, and
$A,w_k$ in limit formulas denote their limits. Thus $A\ne0$. For
bounded $m$ pass to a constant value and let
$\lambda_{k,m}=k I_m'(kr_*)/I_m(kr_*)$. Equation (8) limits to
$$
    A\sum_k ((V^*_k)'(r_*))^2(\lambda_{k,1}-\lambda_{k,m}).
$$
Indeed $(V^*_k)'$ is proportional to $I_1(kr)$, and the variation
of the $V_t$ term vanishes in the limit. The difference in
parentheses is strictly negative for $m\ge2$. For instance the
radial equations for the positive functions $R_j=I_j(kr)$ give
$(r(R_m'R_1-R_1'R_m))'=(m^2-1)R_mR_1/r>0$ with zero value of
the Wronskian expression at zero. If $m\to\infty$, divide (8)
by $m$ instead. By (2), $L_{k,m}'(r(t))/m\to1/r_*$ uniformly
and the limit is $-A\sum_k ((V^*_k)'(r_*))^2/r_*$. Both conclusions
contradict (5).

If $\mu\to\mu_0\in(0,\infty)$ then $m\to\infty$.
By (2), $L_{k,m}(r(t))\to e^{\mu_0D(t)}$ in $C^1$ and
$L_{k,m}'(r(t))/(m/r_0)$ has the same limit in $C^0$. Put
$Q(t)=\sum w_k\sin kt$ with the limiting coefficients.
The limits in (6) and (7) give
$$
    Y'=\mu_0 e^{\mu_0D} Q,\qquad
    (e^{\mu_0D}Q)' + D''Y=0.                               \tag{9}
$$
The passage to the limit uses only continuous dependence for the
linear ODE. If $Q=0$ then $Y=A=0$, impossible. Otherwise put
$H=\mu_0D$ and $Z=Y/\mu_0$. We have
$$
            Z'=e^H Q,\qquad (e^H Q)' + H''Z=0.              \tag{10}
$$
These equations are impossible for a nonconstant real trigonometric
polynomial $H$ and a nonzero sine polynomial $Q$ (complex coefficients
allowed). Indeed set $U=Q'+H'Q$. Elimination gives
$$
        (U'+H'U)H''-U H'''+(H'')^2 Q=0.                    \tag{11}
$$
The term $(H')^2 H'' Q$ alone has the largest positive frequency,
with nonzero coefficient. This proves the contradiction. We will
also use that (10) is impossible for ordinary polynomials $H,Q$
with $\deg H\ge2$, $Q\ne0$. In this case the same term has
strictly largest degree.

## 6. Unbounded $\mu$

Here the radial factors can vary exponentially. Work near $t=0$
on a shrinking interval chosen from the first $K$ even Taylor
coefficients of $D_a(t)=(r(t)-r_0)/a$. This function is even by
(1). Write $d_{2j}$ for its Taylor coefficients and set
$$
 \sigma=\left(\max_{1\le j\le K}
                      |\mu d_{2j}|^{1/(2j)}\right)^{-1}.
$$
At least one $d_{2j}$ has nonzero limit since $D$ is a nonconstant
sum of the $1-\cos kt$, $1\le k\le K$ (Vandermonde matrix).
We have $\sigma\to0$, $\mu\sigma^{2K}=O(1)$,
$\sigma\ge c_1\mu^{-1/2}$ for a fixed $c_1>0$, and therefore
$m\sigma^2\to\infty$. On $t=\sigma s$ with $|s|\le1$, pass
to a subsequence so that
$$
     H_a(s)=\mu D_a(\sigma s)\longrightarrow H(s)
$$
in $C^2$, with $H$ a nonconstant even polynomial vanishing at zero.
Indeed the scaled coefficients are bounded with one of modulus one,
and the uniform Taylor remainder tends to zero by
$\mu\sigma^{2K+2}\to0$. In particular
$$
 r(\sigma s)=r_0(1+H_a(s)/m),\qquad
 \mu\sigma V_r(r(\sigma s),\sigma s)=L\partial_s H_a(s).    \tag{12}
$$

Let $b_{2j-1}$ be the Taylor coefficients of $\sum w_k\sin kt$.
Normalize by
$$
 N=\max\left\{\frac{|A|}{\mu\sigma},              \max_{1\le j\le K}|b_{2j-1}|\sigma^{2j-1}\right\}.
$$
The odd coefficients through order $2K-1$ are an invertible
linear map of the $w_k$, again by Vandermonde. Thus
$\max|w_k|/N\le C\sigma^{-(2K-1)}$, and $1/N$ grows at most
polynomially in $m$ by (5) and the lower bound on $\sigma$.
After a subsequence
$$
  S_a(s)=\sum_k w_k\sin(k\sigma s)/N\to Q(s),
    \qquad  A/(\mu\sigma N)\to A_0,
$$
where $Q$ is an odd polynomial of degree at most $2K-1$ and at
least one of $Q,A_0$ is nonzero. The convergence of $S_a$ holds in
each fixed $C^j$ by its Taylor series.

We need the following limits on this interval, with partial
derivatives taken before restriction to the line:
$$
 \begin{split}
   W_m/N &\to e^H Q\quad\text{in } C^1_s,\\
   W_{m,r}/((m/r_0)N)&\to e^H Q,\qquad
      \sigma W_{m,t}/N\to e^H Q'\quad\text{in } C^0_s.       \tag{13}
 \end{split}
$$
A separate relative error estimate on each $k$ would not by itself
justify these limits, since the sine moments may cancel. To verify
them write (2) as $(kr/2)^m/m!$ times $J_m(r,z)$ at $z=k^2/m$,
where
$$
 J_m(r,z)=\sum_{p\ge0}
     \frac{(zr^2/4)^p}{p!}\prod_{i=1}^p \frac{m}{m+i}.
$$
For $r$ near $r_*$ this family and its $r$ derivatives are uniformly
bounded on a fixed small complex $z$-disk, and the value stays
close to one there. Thus $L_{k,m}$ is $(r/r_0)^m$ times
$J_m(r,z)/J_m(r_0,z)$. The normalized radial derivative
$(r_0/m)L_{k,m}'$ has the same power times the factor
$$
 \frac{r_0}{r}\frac{J_m(r,z)}{J_m(r_0,z)}
      +\frac{r_0}{m}\frac{\partial_r J_m(r,z)}{J_m(r_0,z)}.
$$
The constant terms of these factors at $z=0$ are $1$ and
$r_0/r$, respectively. Expand through $z^{K-1}$ with remainder
$O(|z|^K)$, uniformly also for one $s$ derivative of the factors.
The common power tends to $e^H$ in $C^1_s$ by (12).
In a term of order $p\ge1$, summing the sine combination with
$k^{2p}/m^p$ gives $(-1)^p(m\sigma^2)^{-p}S_a^{(2p)}$, which
vanishes in each fixed norm in the limit. The same reasoning holds
with $S_a'$ for the partial time derivative. Remainders cost at most
$C m^{-K}\sigma^{-(2K-1)}=o(1)$. This proves (13).

Put $Z_a(s)=Y(\sigma s)/(\mu\sigma N)$. In (6) the leading
forcing after this rescaling is
$W_{m,r}/((m/r_0)NL)$, and the term with $W_{m,t}$ is bounded
by $C a |J|/(\mu\sigma)$ using (13). The coefficient multiplying
$Z_a$ is $O(a\sigma)$. Hence $Z_a\to Z$ in $C^1$ with
$Z'=e^H Q$ and $Z(0)=A_0$. Multiply (7) by $\sigma/N$.
Its left side tends uniformly to zero by (3), (5).
On the right, $L,b\to1$ in $C_s^1$ and
$\mu\sigma V_r\to H'$ in $C_s^1$ by (12). Using (13) yields
$$
                  (e^H Q)' + H'' Z=0 .
$$
Thus (10) holds for ordinary polynomials $H,Q$. If $Q$ vanishes,
$Z$ must vanish too since $H''$ does not vanish identically,
contradicting the normalization. If $Q$ is nonzero, (11) is
impossible by degree. This finishes all cases and the proof.

## 7. Scope

The first-mode equation in §3 is where the Euclidean bend enters.
The equal-period equation removes the translation freedom only
after centering the section. The other modes cannot supply an
asymmetry to balance that bend, even if their index grows along
the sequence. Finiteness of $K$ is used especially in §§5–6.
The argument leaves unbounded harmonic content, degenerating
scaled sections or loss of the fixed collar, and finite modulation
with several nonalgebraic harmonics open.
