# The closure web of the conic family is a Painlevé III structure

**M292 · CLAIM throughout: proofs written here, not refereed; every statement checked numerically by the lane's own
scripts (internally checked, not independent).** This file is the home of the statements and proofs.
[result.md](result.md) is the summary.

The family: arclength curves with $K=k^2=A+\sqrt{A^2-1}\cos2\omega(l-l_0)$, $\tau=\alpha-\omega/K$, $A=\cosh\rho>1$,
$\omega>0$ ([BRIEF](BRIEF.md)). Closure depends on $(A,\omega,\alpha)$ only. Nothing in §§1–6 uses the QS rows.

## 0. Variables

Put $\varphi=\omega(l-l_0)$ and

```math
a=\frac{e^{\rho/2}}{\omega},\quad b=\frac{e^{-\rho/2}}{\omega},\quad p=\frac{a+b}2=\frac{\cosh(\rho/2)}{\omega},\quad
q=\frac{a-b}2=\frac{\sinh(\rho/2)}{\omega},\quad r=\frac\alpha\omega .
```

- $p,q$ are the amplitudes of the brief's two-frequency Bishop curvature $e^{ir\varphi}(p\,e^{-i\varphi}+q\,e^{i\varphi})$
  (in units of $\omega$), and $r\mp1$ its two frequencies.
- **One-harmonic frame** $B=(E_1,E_2,T)$ of [X312 harmonic.md](../X312/harmonic.md): $B'=B\,\widehat c$,
  $c=(b\sin\varphi,\ a\cos\varphi,\ r)$, prime $=d/d\varphi$. SU(2) lift: $\Psi'=\Psi\,(-\tfrac i2)\,c\cdot\sigma$.
- **Cell** $=\varphi\mapsto\varphi+\pi$. Since $c(\varphi+\pi)=Dc(\varphi)$, $D=\mathrm{diag}(-1,-1,1)$, one has
  $B(\varphi+\pi)=QB(\varphi)D^{-1}$ with $Q=B(\pi)D$ for $B(0)=1$. Its lift is $M=\Psi(\pi)(-i\sigma_3)$. Write
  $M=\exp(-i\Theta\,e\cdot\sigma)$, $\Theta\in[0,\pi]$: $Q$ is the rotation by $2\Theta$ about the unit vector $e$.
  $\Theta$ is the brief's meeting angle $\theta$ up to $\theta\mapsto\pi-\theta$.
- **Pitch** $z=e\cdot Y$, $Y=\int_0^\pi T\,d\varphi$: the translation of the cell's screw motion along its axis, in
  units of $1/\omega$. The lines meet iff $z=0$ (for $\sin\Theta\ne0$). Closure after $q$ cells iff $z=0$ and
  $\Theta=\pi p/q$.
- **Painlevé variables** $x=\sqrt{a^2-b^2}=2\sqrt{pq}$, $s=\log x$, $U=\log(p/q)$. In the brief's variables
  $x^2=2\sqrt{A^2-1}/\omega^2$ and $U=\log\coth(\rho/2)$, so $\sinh U\sinh\rho=1$ and $A=\coth U$.

**Remark (first-order cross-section; exact, [local.py](local.py) (b)).** In the frame $(E_1,E_2)$ the brief's matrix
$[[1/k,0],[k\sigma,k]]$ is the **fixed** ellipse $X=e^{-\rho/2}\cos(\vartheta-\varphi)E_1+e^{\rho/2}\sin(\vartheta-\varphi)E_2$.
This contains the brief's observation 1. With $\vartheta=\vartheta_0+nl$ a field line sits at the angle
$\vartheta_0+(\lambda-1)\varphi$ of that ellipse: for $\lambda=1$ ($\Gamma_0,\Gamma_1$) the first-order field lines are
rigid in the one-harmonic frame.

## 1. The pitch is the derivative of the angle in the torsion offset (Sym formula)

**Theorem 1.** $\ \partial_rM\,M^{-1}=-\tfrac i2\,Y\cdot\sigma$. Hence, where $\sin\Theta\neq0$,
$$z=2\,\partial_r\Theta\qquad(\text{in arclength units: pitch}=2\,\partial\Theta/\partial\alpha).$$

*Proof.* $\Xi=\partial_r\Psi\,\Psi^{-1}$ has $\Xi'=\Psi(-\tfrac i2\sigma_3)\Psi^{-1}=-\tfrac i2\,T\cdot\sigma$ and
$\Xi(0)=0$, so $\Xi(\pi)=-\tfrac i2Y\cdot\sigma$, and $\partial_rM\,M^{-1}=\Xi(\pi)$. For $M=\cos\Theta-i\sin\Theta\,e\cdot\sigma$
the component of $\partial_rM\,M^{-1}$ along $e\cdot\sigma$ is $-i\,\partial_r\Theta$. ∎

So $r=\alpha/\omega$ is the spectral parameter of the Zakharov–Shabat system with potential
$p\,e^{-i\varphi}+q\,e^{i\varphi}$, $\Theta$ is its quasi-momentum over a cell, and the **meeting surface is the critical
set of the quasi-momentum in the spectral parameter**. Equivalently the Euclidean frame system is the rotation system
over the dual numbers, $r\mapsto r+\varepsilon$.

Evidence: [sym.py](sym.py) → [sym.txt](sym.txt), mpmath 40 digits, three points, $|z-2\partial_r\Theta|<4\cdot10^{-25}$.

## 2. An algebraic vector field that preserves the angle

**Theorem 2.** Let
$$V=(a-rb)\,\partial_a+(b-ra)\,\partial_b+ab\,\partial_r
   \;=\;(1-r)p\,\partial_p+(1+r)q\,\partial_q+(p^2-q^2)\,\partial_r .$$
Then $V\Theta=0$. Along $V$, $x^2=a^2-b^2$ grows like $e^{2s}$, so $s=\log x$ is the time, and
$$U_s=-2r,\qquad r_s=\tfrac12x^2\sinh U,\qquad\text{i.e.}\qquad U_{xx}+\frac{U_x}x+\sinh U=0,\quad r=-\tfrac12xU_x .$$
In the brief's variables: $\ \rho_s=2r\sinh\rho,\quad(\log\omega)_s=r\cosh\rho-1,\quad r_s=\omega^{-2}$.

This is Painlevé III of type $D_6$ with $\theta_0=\theta_\infty=0$ (for $w=e^{U/2}$:
$(\alpha,\beta,\gamma,\delta)=(0,0,-\tfrac14,\tfrac14)$), the radial sinh-Gordon equation $\Delta U+\sinh U=0$ with the
oscillating sign.

*Proof.* In $x_*=e^{i\varphi}$ the system is $\Psi_{x_*}=\Psi A$, $A=A_0+A_1/x_*+A_2/x_*^2$ with
$A_0=-\tfrac12(\tfrac b{2i}\sigma_1+\tfrac a2\sigma_2)$, $A_1=-\tfrac r2\sigma_3$,
$A_2=-\tfrac12(-\tfrac b{2i}\sigma_1+\tfrac a2\sigma_2)$: two irregular singular points of Poincaré rank one, and
$A_1$ has zero diagonal in the eigenbases of $A_0$ and of $A_2$ (zero formal monodromy). Put
$\mathcal B=\dot r\,\big[(\tfrac i{4a}\sigma_1-\tfrac1{4b}\sigma_2)x_*+(\tfrac i{4a}\sigma_1+\tfrac1{4b}\sigma_2)x_*^{-1}\big]$.
The zero-curvature equation $\dot A=[A,\mathcal B]+\partial_{x_*}\mathcal B$ holds identically iff
$\dot a=\dot r\,(1/b-r/a)$, $\dot b=\dot r\,(1/a-r/b)$; the solution space of the linear system for
$(\dot a,\dot b,\dot r,\mathcal B)$ is one-dimensional ([isomono.py](isomono.py), exact, all 20 residuals zero). With
$\dot r=ab$ this is $V$. So there is $\Psi(\varphi,t)$ solving both $\Psi_\varphi=\Psi W$ and $\Psi_t=\Psi\mathcal B$.
Since $W(\varphi+\pi)=\sigma_3W\sigma_3$ and $\mathcal B(-x_*)=\sigma_3\mathcal B(x_*)\sigma_3$,
$\tilde\Psi=\Psi(\varphi+\pi,t)(-i\sigma_3)$ solves the same two equations, so $\tilde\Psi=M\Psi$ with $M$ constant in
$\varphi$ and $t$. The normalised cell matrix is a conjugate of $M$. ∎

Evidence: [isomono.txt](isomono.txt): $\cos\Theta$ constant to $10^{-13}$ along three orbits while the pitch changes.

**Remarks (derived, not checked by a computation).**
- $2\cos\Theta$ is, up to sign, the Stokes multiplier of the system at $x_*=0$ in the $\mathbb Z_2$-symmetric
  normalisation: the monodromy about $0$ is $-M^2$, with trace $-2\cos2\Theta=2+s_1s_2$.
- In $\xi=x_*^2$ with the gauge $\Psi x_*^{-\sigma_3/2}$ the system has two ramified irregular points with nilpotent
  leading matrices (the Lax form of Painlevé III $D_8$). Its scalar equation is a Mathieu equation with one apparent
  singularity at $\xi=-q/p=-\tanh(\rho/2)$, a complex zero of $K$. So $\Theta/\pi$ is a characteristic exponent of
  Mathieu type; the brief's "doubly confluent Heun" reading is correct.
- $\Delta U+\sinh U=0$ with radial symmetry is the Gauss equation of Smyth's constant-mean-curvature planes with
  intrinsic rotational symmetry; the frame system in $\varphi$ is their loop-parameter equation. Heuristic; not used.

## 3. The angle is the exponent of the orbit at the origin

**Theorem 3.** Every orbit of $V$ with $pq\ne0$ converges, as $s\to-\infty$, to a point $(a,b,r)=(0,0,r_0)$ with
$-1<r_0<1$, and
$$\Theta=\tfrac\pi2\,(1+r_0).$$
Equivalently $U=-2r_0\log x+c_0+o(1)$ at $x\to0$: **$\Theta/\pi=\tfrac12-\tfrac\kappa4$, where $\kappa=-2r_0$ is the
exponent of the Painlevé transcendent at the origin.** In particular $\Theta\in(0,\pi)$: successive extremal normals
are never parallel (a second proof of [X312 jacobi.md](../X312/jacobi.md#no-one-cell-frame-return-including-exceptional-ratios)), so $q=1$ is impossible.

*Proof.* (i) $E=r^2+\tfrac12(a^2+b^2)$ has $VE=a^2+b^2\ge0$. Backward in $s$ the orbit is therefore bounded, $E$
converges, $\int_{-\infty}(a^2+b^2)\,ds<\infty$, and since $(a^2+b^2)_s$ is bounded, $a^2+b^2\to0$. Then $r^2\to E_-$,
so $r\to r_0$.
(ii) If $r_0>1$ then $p_s=(1-r)p$ makes $|p|$ grow backward, so $p\equiv0$; if $r_0<-1$ then $q\equiv0$.
(iii) Suppose $r_0=1$ and $pq\ne0$. $D=p^2+(1-r)^2$ has $D_s=2(1-r)q^2$, so $|(\sqrt D)_s|\le q^2$, and
$q_s=(1+r)q$ gives $q=O(e^{(2-\epsilon)s})$. Hence $\sqrt D=O(e^{(4-2\epsilon)s})$, $\int_{-\infty}|1-r|\,ds<\infty$,
and $\log p$ has a finite limit: $p\not\to0$, a contradiction. $r_0=-1$ is symmetric.
(iv) $\cos\Theta=\tfrac12\operatorname{tr}M$ is entire in $(a,b,r)$ and constant on orbits (Theorem 2). At $a=b=0$,
$M=\exp(-\tfrac{i\pi}2(r_0+1)\sigma_3)$. ∎

Evidence: [exponent.py](exponent.py) → [exponent.txt](exponent.txt): 16 points, $|\Theta-\tfrac\pi2(1+r_0)|\le10^{-9}$
(float64; typically $10^{-14}$). [exponent_mp.py](exponent_mp.py) → [exponent_mp.txt](exponent_mp.txt): two points,
agreement in all 28 digits printed. In the brief's Frenet terms: [frenet_check.txt](frenet_check.txt).

**The fixed line and resonance.** $\{a=b=0\}$ is a line of fixed points of $V$, repelling with rates $1-r_0$ and
$1+r_0$. The leaf $\{\Theta=\tfrac\pi2(1+r_0)\}$ is the unstable manifold $W^u(r_0)$ of $(0,0,r_0)$. **The angle is
rational, $\Theta=\pi p/q$, exactly when the two rates are commensurable**: $(1-r_0):(1+r_0)=(q-p):p$. Then the orbit
is a convergent power series in $x^{4/q}$ at the origin.

**Proposition 3′ (coordinates on the set of orbits).** For every orbit with $p,q>0$ the limit
$c_0=\lim_{s\to-\infty}(U+2r_0s)$ exists, and the map orbit $\mapsto(r_0,c_0)$ is a bijection onto
$(-1,1)\times\mathbb R$. The coordinates are canonical: $dr\wedge dU=dr_0\wedge dc_0$ on every slice $s=$ const (the
flow in $(U,r)$ is Hamiltonian with $H=-r^2-\tfrac12e^{2s}\cosh U$, and at $s\to-\infty$ it is the free flow).

*Proof.* Since $pq=e^{2s}/4$, an orbit is determined by $(U,r)$ as functions of $s$. By Theorem 3, $r\to r_0$ with
$|r_0|<1$, so $p=O(e^{(1-r_0-\epsilon)s})$, $q=O(e^{(1+r_0-\epsilon)s})$ and $\varrho:=r-r_0=\int_{-\infty}^s(p^2-q^2)$
is $O(e^{2(1-|r_0|-\epsilon)s})$, integrable. As $U_s+2r_0=-2\varrho$, $c_0$ exists, and
$$\varrho(s)=\int_{-\infty}^s\tfrac12e^{2s'}\sinh\Big(c_0-2r_0s'-2\!\int_{-\infty}^{s'}\!\varrho\Big)ds'.$$
Conversely, for given $(r_0,c_0)$ the right side maps the ball
$\{\varrho:\ \sup_{s\le s_*}|\varrho|e^{-2(1-|r_0|)s}\le R\}$, $R=e^{|c_0|+1}/(4(1-|r_0|))$, into itself and is a
contraction there for $s_*$ negative enough: $|e^{2s}\sinh(c_0-2r_0s+\delta)|\le e^{|c_0|+|\delta|}e^{2(1-|r_0|)s}$ for
$s<0$, the inner integral is at most $Re^{2(1-|r_0|)s_*}/(2(1-|r_0|))$, and the Lipschitz constant carries the same
small factor. So there is exactly one solution near $-\infty$ with these data, and
it continues to all $s$ because $E_s\le2E$. ∎

The reflection $(U,r,r_0,c_0)\mapsto-(U,r,r_0,c_0)$ is the mirror image of the curve ($\Theta\mapsto\pi-\Theta$); the
physical family is $U>0$.

## 4. The pitch is a Jacobi field; meetings are conjugate points

**Theorem 4.** Along an orbit let $J$ be the solution of the linearised equation
$$J''+\frac{J'}x+\cosh(U)\,J=0,\qquad J(0)=1\ \ (\text{no }\log x\text{ term}).$$
Then $z=\pi J(x)$. Moreover $J=\partial r_0/\partial r|_{a,b}=\partial U/\partial c_0|_{x,r_0}$.

*Proof.* $r_0$ is a first integral of the area-preserving flow on the $(U,r)$-plane. The vector
$\xi=(\xi_U,\xi_r)=(\partial_rr_0,-\partial_Ur_0)$, dual to $dr_0$ under $dr\wedge dU$, is therefore transported by the
linearised flow: $(\xi_U)_s=-2\xi_r$, $(\xi_r)_s=\tfrac12e^{2s}\cosh U\,\xi_U$. So $J:=\xi_U$ satisfies
$J_{ss}+e^{2s}\cosh U\,J=0$. $r_0=\tfrac2\pi\Theta-1$ is real-analytic near the fixed line and equals $r$ on it, so
along an orbit $\partial_rr_0\to1$ and $\partial_Ur_0=\tfrac12(p\partial_p-q\partial_q)r_0\to0$ as $s\to-\infty$:
$J\to1$, $J_s\to0$, which singles out one solution because $e^{2s}\cosh U$ is integrable at $-\infty$. By Theorem 1,
$z=2\partial_r\Theta=\pi\,\partial_rr_0=\pi J$. The second expression for $J$ is the same statement in the canonical
coordinates $(r_0,c_0)$. ∎

Evidence: [jfield.py](jfield.py) → [jfield.txt](jfield.txt): 16 points, signed agreement, max error $8\cdot10^{-13}$.

**Corollary 5 (Sturm).** Since $\cosh U\ge1$, on every orbit $J$ has infinitely many zeros $x_1<x_2<\dots$, all
simple, and $x_m\le j_{0,m}$, the $m$-th zero of the Bessel function $J_0$ (Sturm comparison with $y''+y'/x+y=0$,
$y=J_0$; at the singular end by the Picone identity, both solutions tending to 1). So:
- every orbit carries infinitely many meetings, the first at $2\sqrt{A^2-1}/\omega^2=x_1^2\le j_{0,1}^2=5.783\ldots$
  (the bound $x_m\le j_{0,m}$ holds at all 216 resolved recorded meetings, [datacheck.txt](datacheck.txt) (a));
- **the meeting surface is $S=\bigsqcup_{m\ge1}S_m$, $S_m=\{x=x_m(r_0,c_0)\}$, each sheet a graph over the orbit space
  $(-1,1)\times\mathbb R$**; $S$ has infinitely many components, so it is not algebraic;
- on $S_m$ the angle is the coordinate $r_0$: $(r_0,c_0)$ are coordinates on each sheet in which the closure web is
  the family of lines $r_0=2p/q-1$.

**Corollary 6 (all closed curves of the family).** Up to similarity and reflection the closed curves of the conic
family are in bijection with triples $(p/q,\,c_0,\,m)$: $0<p/q<1$ in lowest terms, $c_0\in\mathbb R$, $m\ge1$. The curve
is the point $x=x_m$ of the orbit with data $(2p/q-1,c_0)$, or its mirror image where $U<0$ there; it closes after
$q$ cells. (By Proposition 3′ and Theorems 3, 4.) Evidence: [closed.py](closed.py) → [closed.txt](closed.txt): 63 curves with
$p/q\in\{1/2,1/3,2/3,1/4,3/4,2/5,1/7\}$, frame check $|\Theta/\pi-p/q|,|z|<10^{-11}$.

## 5. Contact structure, envelopes, and the differential of the angle at a meeting

The plane field $\Pi=\mathrm{span}(\partial_r,V)$ is the kernel of
$$\eta=dU+2r\,ds=-\frac{y(1-rA)\,dA+r(A^2-1)\,dy}{y(A^2-1)}\qquad(y=\omega^2),$$
the canonical contact form of the 1-jet space of functions $U(s)$, with $-2r$ as the slope coordinate. It is
algebraic in $(A,r,y)$.

**Theorem 7.** At a meeting $\ d\Theta=\tfrac\pi4\,J_s\,\eta$, with $J_s=xJ'(x)\ne0$ of sign $(-1)^m$ on $S_m$.
Consequently:
- $S$ is transverse to $\Pi$, and its characteristic foliation $TS\cap\Pi$ is the level foliation of $\Theta|_S$:
  **the closure web is the set of leaves with rational label of the characteristic foliation of the meeting surface
  in an algebraic contact structure.** Every web curve is Legendrian.
- Fix $r_0$. The web curves in the leaf $W^u(r_0)$ are the 1-jets of the **envelopes** of the one-parameter family of
  graphs $s\mapsto U(s;r_0,c_0)$, $c_0\in\mathbb R$: a closed curve with angle $\pi p/q$ is a point where a solution
  graph touches the $m$-th caustic of its family, and $r$ is minus half the slope of the caustic there.
- Along any curve with tangent $t$ through a meeting, $d\Theta/dt=\tfrac\pi4J_s\,\eta(t)$: an algebraic factor times
  one transcendental scalar. $\Theta$ is stationary along the curve there iff $\eta(t)=0$.

*Proof.* At a meeting $\partial_rr_0=J=0$, and $Vr_0=0$ gives $\partial_sr_0=2r\,\partial_Ur_0$, so
$dr_0=\partial_Ur_0\,(dU+2r\,ds)$ with $\partial_Ur_0=-\xi_r=\tfrac12J_s$. The envelope condition for the family is
$\partial U/\partial c_0=0$, which is $J=0$; along the envelope $dU=U_s\,ds=-2r\,ds$. ∎

Evidence: [local.py](local.py) → [local.txt](local.txt): the gradient of $\Theta$ in $(A,r,y)$ by differences of the
frame angle against $\tfrac\pi4J_s\eta$ at six meetings of $\Gamma_0,\Gamma_1$, relative agreement $10^{-6}$ to
$10^{-9}$; the sign rule holds at all of them.

## 6. The connection formula at large $A$ (numerical CLAIM; the formula was guessed)

Along every orbit $U\to0$ oscillating as $x\to\infty$, which is the end $A\to\infty$, with
$x\,(U^2+U_x^2)\to c^2$. Numerically
$$c^2=\frac{16}{\pi}\log\frac{\cosh(c_0'/2)}{\cos(\pi r_0/2)},\qquad
  c_0'=c_0-6r_0\log2+2\log\frac{\Gamma(\frac{1-r_0}2)}{\Gamma(\frac{1+r_0}2)},$$
that is
$$\sin\Theta=\cosh(c_0'/2)\;e^{-\pi c^2/16}.$$
Evidence: [connection.py](connection.py) → [connection.txt](connection.txt) and [connection2.py](connection2.py) →
[connection2.txt](connection2.txt): the window mean of the energy at $X=3000$ and $12000$ differs from the formula by
amounts in the ratio $4.00$ (six orbits, $|r_0|\le0.85$), so the difference is $O(1/X)$, of relative size $4\cdot10^{-5}$
at $X=12000$. The row $r_0=0.95$ is not converged at the start of the orbit and is no evidence either way. At seven
recorded meetings of $\Gamma_0,\Gamma_1,\Gamma_3$ the two sides agree to $10^{-4}$–$10^{-7}$
([datacheck.txt](datacheck.txt) (b), amplitude measured at $X=6000$). The formula
is of the type known for Painlevé III connection problems; I did not locate it in the literature. Its linearisation is
exact: for small $U$, $U=c_1J_0(x)+c_2Y_0(x)$ with
$$r_0=-\frac{c_2}\pi=r\,J_0(x)-\tfrac12xU\,J_1(x),\qquad J(x)=J_0(x)+O(U^2).$$
