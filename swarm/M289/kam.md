# A sheared QS torus without the foliation

**Evidence.** Propositions K1–K4: **CLAIM**, internal proofs from standard theorems (Cauchy–Kovalevskaya, Holmgren,
the twist theorem), not refereed. The trace N1 they are applied to: **numerical** ([trace.py](trace.py), outputs
`trace_eps*.txt`). The extension at $\lambda=0$ and its twist, N2: **numerical** ([extend.py](extend.py), outputs
`extend_*.txt`). Together: numerical evidence for an exact force-free field without symmetry that has one QS
invariant torus with nonzero twist, surrounded by a Cantor family of invariant tori. It is **not** a filling or a
collar in the sense of the brief: no first integral with nested tori on an open set is produced.

## Traces

A **QS trace** is a pair $(S,X)$: a real-analytic embedded torus $S\subset\mathbb R^3$ and a real-analytic
nowhere-zero tangent field $X$ on $S$ with

1. $\beta=X^\flat|_S$ closed;
2. the flow of $X$ analytically conjugate to a linear flow of irrational slope $\iota$, preserving an analytic
   area form $\nu$ (then unique up to a constant);
3. $|X|=b(M\vartheta-N\varphi)$, $b$ nonconstant, in the angles given by the normalised primitives of $\beta$ and
   $\iota_X\nu$.

Equivalently an analytic embedding $x(\vartheta,\varphi)$ of $T^2$ solving (T) of [shear.md](shear.md). For a
regular torus of a filling with irrational transform this is the brief's definition of a QS torus
(Lemma 1 of shear.md).

## K1. Extension

Let $(S,X)$ be analytic with $\beta$ closed, $\lambda\in\mathbb R$. There is a neighbourhood $U$ of $S$ and a
unique real-analytic $B_\lambda$ on $U$ with
$$\operatorname{curl}B_\lambda=\lambda B_\lambda,\qquad\operatorname{div}B_\lambda=0,\qquad B_\lambda|_S=X .$$
$S$ is an invariant torus of $B_\lambda$. $B_\lambda$ is an exact equilibrium with constant pressure.

*Proof.* The system (curl $-\lambda$, div) is elliptic, so on $S$ the equations "tangential part of
$\operatorname{curl}B-\lambda B$ is zero" and "$\operatorname{div}B=0$" determine $\partial_nB$ from $B|_S=X$ and
its tangential derivatives. Solve the Cauchy problem for $\Delta B=-\lambda^2B$ (componentwise) with these
analytic data by Cauchy–Kovalevskaya. Put $E=\operatorname{curl}B-\lambda B$, $\delta=\operatorname{div}B$. Then
$$\operatorname{curl}E+\lambda E-\nabla\delta=0,\qquad\operatorname{div}E+\lambda\delta=0,$$
a determined elliptic first-order system for $(E,\delta)$ with analytic coefficients. On $S$: $\delta=0$ and the
tangential part of $E$ vanish by the choice of $\partial_nB$, and $n\cdot E=\operatorname{curl}_S\beta-\lambda
X\cdot n=0$ because $\beta$ is closed and $X$ is tangent. Holmgren gives $E=0$, $\delta=0$ near $S$. Uniqueness:
Theorem V of [flat.md](flat.md). $\square$

## K2. The torus is QS, and its twist

If $(S,X)$ is a QS trace, $S$ is a QS torus of every $B_\lambda$: the property refers to $(S,B_\lambda|_S)$ only.
If $\iota$ is Diophantine, $B_\lambda$ has near $S$ formal Boozer coordinates to every order (Birkhoff normal
form at an invariant torus of a volume-preserving analytic flow; $J\cdot\nabla\psi=\lambda B\cdot\nabla\psi$), and
the first twist coefficient is given by (S1):
$$\iota'(\psi_0)=T(\lambda):=(G+\iota I)\,(\lambda a_1-2a_2),\qquad
a_1=\Big\langle\frac1{|\nabla\psi|^2}\Big\rangle>0,\quad a_2=\Big\langle\frac{\tau_g}{|\nabla\psi|^2}\Big\rangle .$$
$a_1,a_2$ are computed from the trace ($|\nabla\psi|=|x_\vartheta\times x_\varphi|\,|X|^2/(G+\iota I)$). So
$T(\lambda)\ne0$ for all $\lambda$ except $\lambda_*=2a_2/a_1$, and every real value of the twist occurs.

## K3. Neighbouring tori

If $\iota$ is Diophantine and $T(\lambda)\ne0$: in Birkhoff coordinates of order $N$ the return map of $B_\lambda$
to a transversal annulus is an analytic area-preserving map with the invariant circle $S$, equal to an
integrable twist map up to $O(\psi^{N})$. By the twist theorem the invariant tori of $B_\lambda$ in a collar
$|\psi|<\delta$ have relative measure tending to one as $\delta\to0$. In general they do not fill the collar.

## K4. No symmetry

Let $\iota$ be irrational and $S$ not a torus of revolution. Then no nonzero Killing field commutes with
$B_\lambda$ on a neighbourhood of $S$. (This uses neither the twist nor the equation: it holds for any field with
an invariant torus on which every line is dense.)

*Proof.* Let $K$ commute with $B_\lambda$, with flow $g_t$. For small $t$, $g_t(S)$ is an invariant torus on
which every line is dense. Two such tori are equal or disjoint. If $K\cdot n$ took both signs on $S$, $g_t(S)$
would have points on both sides of $S$ for small $t\ne0$, hence meet $S$, hence equal $S$ for all small $t$,
and $K$ would be tangent to $S$: contradiction. So $K\cdot n$ has one sign. The flux of the divergence-free $K$
through the closed surface $S$ is zero, so $K\cdot n=0$: $K$ is tangent to the compact surface $S$, hence a
rotation field, and $S$ is a torus of revolution. $\square$

## N1. A QA trace on a torus that is not of revolution (numerical)

Surface: $X(t,p)=((R_0+r\cos t)\cos p,(R_0+r\cos t)\sin p,r\sin t)$, $r=r_0(1+\epsilon\cos(2t-p))$, $R_0=1$,
$r_0=0.3$: a cross-section of elliptical type turning once in two toroidal circuits. The first-order normal
displacement has $(m,n)=(2,1)$, which is not an infinitesimal rigid motion of the torus of revolution (those have
$n=0$ or $(m,n)=(\pm1,1)$), so for small $\epsilon\ne0$ the surface is not a torus of revolution.

Unknowns: Boozer angles as a diffeomorphism $t=\vartheta+A$, $p=\varphi+C$, and $\kappa=I/G$. Equations (T) for
QA with $\iota=(\sqrt5-1)/2$: $v\cdot Y=0$ and "$|v|^2$ independent of $\varphi$". Gauge: $A$ has no
$\varphi$-independent modes. (On the torus of revolution the rotation-invariant QA traces with a given $\iota$
form a family with one free function of $\vartheta$, the freedom of $|\nabla\psi|(\vartheta)$: any
parametrisation speed of the profile curve gives one. The gauge picks one member there; that it does so on
nearby surfaces is an assumption, supported by the full rank of the Jacobian in the runs.) Fourier–Galerkin,
Gauss–Newton with an exact (complex-step) Jacobian.

Results are in the table of [result.md](result.md) and in the output files. What the runs show for
$\epsilon=0.002$: the residual of (T) decreases with resolution to the level stated there, on a grid finer than
the solve grid; Fourier coefficients decay geometrically in both directions; $a_1,a_2$ are stable to nine digits.

Sanity check of the pipeline at $\epsilon=0$: $T(0)=13.74$ (label increasing inward), against the
large-aspect-ratio value $\iota/\psi=13.42$ for a field $G\nabla\phi$ plus the field of an axial current
($\iota\propto1/\psi$, $\psi=G(R_0-\sqrt{R_0^2-r_0^2})$).

What the runs do **not** show: existence for amplitudes that are not small. The linearised problem in the angle
$\vartheta$ has exponents with real part of order $\sqrt{|n|}$ (the principal part is a Jordan block in the
direction of $v$), so the response to a deformation is large and broad in the poloidal spectrum. At
$\epsilon=0.05$ the iteration did not converge at any resolution tried (the angle map approached a fold).

## N2. The extension and its twist, computed (numerical, $\lambda=0$)

[extend.py](extend.py) takes a saved trace, band-limits it, and computes the curl-free extension
$\mathbf B=\nabla\Phi$, $\Phi=\varphi+\kappa\vartheta+\sum_{k\ge2}f_k\rho^k$, to normal order 10 in the
coordinates $y=x(\vartheta,\varphi)+\rho\,n(\vartheta,\varphi)$ (Laplace's equation with the exact metric
$g-2\rho h+\rho^2k$; recursion in $\rho$, spectral in the angles). It then integrates six field lines started at
$\rho_0=\pm0.003,\pm0.006,\pm0.012$ over 300 toroidal turns and measures the transform by a weighted Birkhoff
average. The flux label of a line is estimated to first order by the average of $\rho\,|\nabla\psi|$, with
$|\nabla\psi|$ taken from the trace. The twist estimate from a pair $\pm\rho_0$ has error $O(\rho_0^2)$ and is
extrapolated from the two smallest pairs.

N2RESULTS

So K1 and K2 are confirmed on these traces at $\lambda=0$: the field exists near $S$ to the order computed, its
lines near $S$ have a transform that varies linearly with the flux label built from the trace, and the slope
is $T(0)$. The lines behave as lines on invariant tori over 300 turns (bounded $\rho$, label constant to
$O(\rho)$, the two half-run averages of the transform agree). This is consistent with K3 and does not test it:
gaps of the size expected at these amplitudes are far below what 300 turns of six lines can show.

## What follows, and what does not

For each $\lambda\ne\lambda_*$ the field $B_\lambda$ of K1 built on N1 is, up to the numerical error of the trace
and the assumption that the exact trace is analytic: an exact force-free equilibrium on a neighbourhood of $S$,
with no continuous symmetry there, having $S$ as a QA invariant torus with irrational transform and nonzero
twist, accumulated by invariant tori of positive measure.

It does not answer the brief's (A) or (S): those ask for nested tori on a collar. For constant $\lambda$ the
remaining question is now explicit: **is there an analytic QS trace whose extension $B_\lambda$ is integrable
near $S$?** The trace has a function of two variables of freedom (the surface) and integrability is a
condition at every rational slope near $\iota$.

With pressure there is no analogue of K1: the equations are not elliptic and the pressure needs the foliation.
