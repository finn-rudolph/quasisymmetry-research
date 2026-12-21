# A sheared QS torus without the foliation

**Evidence.** Propositions K1–K4: **CLAIM**, internal proofs from standard theorems (Cauchy–Kovalevskaya, Holmgren,
the twist theorem), not refereed. The trace N1 they are applied to: **numerical** ([trace.py](trace.py), outputs
`trace_eps*.txt`). The extension at $\lambda=0$, its twist and a scan across the $2/3$ resonance, N2:
**numerical** ([extend.py](extend.py), outputs `extend_*.txt`, `scan_*.txt`, `lock_eps005.txt`). Together they
are numerical evidence for an exact force-free field without symmetry that has one QS invariant torus with
nonzero twist, surrounded by a Cantor family of invariant tori. It is **not** a filling or a collar in the
sense of the brief: no first integral with nested tori on an open set is produced, and the computed field has
a resonant layer at $\iota=2/3$.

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

What the runs do **not** show: existence for amplitudes that are not small. The response to a deformation is
large and broad in the poloidal spectrum. In [trace_probe.py](trace_probe.py) at $\epsilon=0.005$, the largest
corrections sit in the modes $(m,-1)$ with $m$ up to about 10. My heuristic reading is a degenerate principal
part (a Jordan block along $v$). I did not analyse it. At $\epsilon=0.05$ the iteration did not converge at any
resolution tried: the angle map approached a fold.

## N2. The extension and its twist, computed (numerical, $\lambda=0$)

[extend.py](extend.py) takes a saved trace, band-limits it, and computes the curl-free extension
$\mathbf B=\nabla\Phi$, $\Phi=\varphi+\kappa\vartheta+\sum_{k\ge2}f_k\rho^k$, to normal order 10 in the
coordinates $y=x(\vartheta,\varphi)+\rho\,n(\vartheta,\varphi)$ (Laplace's equation with the exact metric
$g-2\rho h+\rho^2k$; recursion in $\rho$, spectral in the angles). It then integrates six field lines started at
$\rho_0=\pm0.003,\pm0.006,\pm0.012$ over 300 toroidal turns and measures the transform by a weighted Birkhoff
average. The flux label of a line is estimated to first order by the average of $\rho\,|\nabla\psi|$, with
$|\nabla\psi|$ taken from the trace. The twist estimate from a pair $\pm\rho_0$ has error $O(\rho_0^2)$ and is
extrapolated from the two smallest pairs.

| trace ($\epsilon$; orders) | band limit (pol., tor.) | residual of (T) after band-limiting | $T(0)$ from the trace | pairs $\pm0.003$, $\pm0.006$, $\pm0.012$ | extrapolated | ratio $-1$ | output |
|---|---|---|---|---|---|---|---|
| 0; 24, 1 | 20, 1 | 1e-13 | 13.738612 | 13.740104, 13.744582, 13.762517 | 13.738611 | −3.8e-8 | extend_eps0.txt |
| 0.002; 48, 6 | 24, 3 | 1.1e-5 | 13.750276 | 13.751640, 13.755731, 13.772055 | 13.750276 | 2.7e-8 | extend_eps002.txt |
| 0.005; 64, 8 | 24, 4 | 1.1e-4 | 13.814478 | 13.815661, 13.819205, 13.822571 | 13.814480 | 1.4e-7 | extend_eps005.txt |

Along the lines the first-order label $\rho|\nabla\psi|$ varies by $2\cdot10^{-4}$ to $9\cdot10^{-4}$ (relative) at
$\epsilon=0$, by 0.2% to 1.6% at 0.002 and by 0.7% to 6% at 0.005, growing with $\rho_0$ as a second-order
term should. The averages of the transform over the two halves of the run agree to $10^{-10}$ at $\epsilon=0$
and to $10^{-7}$ or better for the non-axisymmetric traces, with two exceptions at $\epsilon=0.005$: the line
from $\rho_0=+0.012$ has transform $0.66661$, next to $2/3$, and its two half-run averages differ by
$7\cdot10^{-4}$; the line from $-0.012$ (transform $0.57205$, next to $4/7$) by $9\cdot10^{-6}$. For that pair
the twist estimate also leaves the $\rho_0^2$ law. These two lines are not quasi-periodic at the accuracy of
the others.

**Scan across $2/3$.** `extend.py <trace> 24 4 10 400 scan=0.0116,0.0124,33` traces 33 lines with $\rho_0$ in
$[0.0116,0.0124]$ for 400 turns ([scan_eps005.txt](scan_eps005.txt), $\epsilon=0.005$). For
$0.011625\le\rho_0\le0.0121$ the transform stays within $\pm3.3\cdot10^{-4}$ of $2/3$. It is not monotone in
$\rho_0$: it rises to $2/3+3.3\cdot10^{-4}$, falls to $2/3-3.3\cdot10^{-4}$ and rises again. The two half-run
averages differ by up to $1.4\cdot10^{-3}$. Outside this interval the transform increases monotonically.

This is the signature of an island chain whose libration period is longer than the run. From the width,
$\delta\iota\approx3.3\cdot10^{-4}$, the period is of order $2\pi/(3\,\delta\iota)$ radians, about 1000 turns.
Inside the island the column "d iota/d psi^" of the output carries no information: lines drift along the local
twist relation.

Robustness:

- Normal order 12 instead of 10 changes the transform at the 33 points by at most $2\cdot10^{-7}$
  ([scan_eps005_K12.txt](scan_eps005_K12.txt)).
- 256 RK4 steps per turn instead of 128 (option `steps=256`) change it by at most $1.3\cdot10^{-6}$
  ([scan_eps005_h256.txt](scan_eps005_h256.txt)).
- A band limit of the trace of (32, 6) instead of (24, 4) changes it by up to $2\cdot10^{-5}$ and moves the
  extreme deviations from $\pm3.3\cdot10^{-4}$ to $\pm3.46\cdot10^{-4}$. The interval stays at
  $[0.011625,0.0121]$ ([scan_eps005_b32.txt](scan_eps005_b32.txt)).
- Amplitude, inconclusive. At $\epsilon=0.002$ the 2/3 surface is at $\rho_0\approx0.01351$
  ([scan_eps002_b.txt](scan_eps002_b.txt), 41 lines in $[0.0130,0.0140]$). On an interval of width about
  $3.5\cdot10^{-4}$ the half-run differences rise to $1.8\cdot10^{-4}$, against $10^{-6}$ outside, and the
  slope of the transform drops by 38%. But the transform stays monotone at 400 turns. An island of width
  proportional to $\epsilon$ would have a libration period of about 2500 turns, beyond the run. Control:
  [scan_eps002.txt](scan_eps002.txt), with $\rho_0\in[0.0116,0.0124]$ and no low-order rational, is monotone,
  with half-run differences at most $3.5\cdot10^{-7}$.
- Locking ($\epsilon=0.005$, 17 lines with $\rho_0\in[0.01155,0.01235]$, 2000 turns,
  [lock_eps005.txt](lock_eps005.txt)).
  - The 12 lines with $\rho_0\in[0.0116,0.01215]$ have averaged transform $2/3$ within $3\cdot10^{-5}$, ten of
    them within $3\cdot10^{-6}$, against up to $\pm3.3\cdot10^{-4}$ at 400 turns.
  - The lines at $0.01155$ and from $0.0122$ on are quasi-periodic: half-run differences about $10^{-6}$,
    transforms $0.66569$ and $0.66752,\dots$, about $10^{-3}$ from $2/3$.
  - Inside, the half-run differences stay between $8\cdot10^{-6}$ and $8\cdot10^{-4}$, as expected when each
    half covers about one libration period.
  - So the layer is an island chain at $2/3$, $5.5$–$6.5\cdot10^{-4}$ wide in $\rho_0$ along
    $\vartheta=\varphi=0$. Three lines near its edges deviate by about $2\cdot10^{-5}$ with large half-run
    differences. They may lie in a thin chaotic layer at the separatrix. Not resolved.

The comparison of the three files was read off the printed tables. A short script for it was not run (see
NOTES.md, 12:45).

Origin of the resonance. The deformation has toroidal number 1. The first-order perturbation of the field
therefore resonates only at $\iota=1/m$, and there is no such value between 0.57 and 0.67. The $(3,2)$
harmonic needs toroidal number 2, so it is of order $\epsilon^2$, and the island width is of order $\epsilon$.
The line from $-0.012$ lies next to $4/7$, which needs toroidal number 4. Its two half-run averages differ by
$9\cdot10^{-6}$, much less than at $2/3$, as the order $\epsilon^4$ of that harmonic leads one to expect.

So K1 and K2 are confirmed on these traces at $\lambda=0$. The field exists near $S$ to the order computed.
Its lines near $S$ have a transform that varies linearly with the flux label built from the trace, and the
slope is $T(0)$. Away from low-order rationals the lines behave as lines on invariant tori over 300 turns:
$\rho$ stays bounded, the label is constant to $O(\rho)$, and the two half-run averages of the transform
agree. At $2/3$ there is a gap. This is the structure of K3: invariant tori with gaps at rationals. The
harmonic extension of this trace is not integrable near $S$.

## What follows, and what does not

For each $\lambda\ne\lambda_*$ the field $B_\lambda$ of K1 built on N1 is, up to the numerical error of the trace
and the assumption that the exact trace is analytic: an exact force-free equilibrium on a neighbourhood of $S$,
with no continuous symmetry there, having $S$ as a QA invariant torus with irrational transform and nonzero
twist, accumulated by invariant tori of positive measure.

It does not answer the brief's (A) or (S): those ask for nested tori on a collar. For N1 the extension at
$\lambda=0$ is not integrable (N2: island chain at $2/3$). For constant $\lambda$ the remaining question is
now explicit: **is there an analytic QS trace whose extension $B_\lambda$ is integrable near $S$?** The free
data are a function of two variables (the surface) and one of one variable (the profile). Integrability
imposes conditions at every rational slope near $\iota$, one for each resonant harmonic. A numerical attack
would add to the surface a $(3,2)$ deformation tuned to close the $2/3$ island of N2, and then do the same
at the next rationals.

With pressure there is no analogue of K1: the equations are not elliptic and the pressure needs the foliation.
