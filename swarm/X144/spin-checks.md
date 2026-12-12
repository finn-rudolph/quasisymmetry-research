# Checking the transverse construction

From the repository root run

~~~sh
swarm/sw run X144 swarm/X144/spin_check.py
swarm/sw run X144 swarm/X144/identities.py
~~~

[Transverse output](spin_check.txt) and [deformation output](identities.txt). The checks are **exact**, internally checked. They test algebra used by the analytic existence proof. There is no claim of a specific threshold integer $m$ or a finite numerical equilibrium. The deformation check uses arbitrary second derivatives and arbitrary first derivatives after rotating the velocity to a coordinate axis. The radial check permits an extra term $-\beta\partial_\tau w$ in (31) of collar.md, which vanishes for the actual time-independent $w$. The last line of identities.txt belongs to the separate resonant example only.

## Explicit leading correction

Write $u=\sigma=\kappa$, $x=y_1,\ y=y_2$, $\xi=x-i y$. With $a=1/5$ and $E$ from (2) of [transverse.md](transverse.md),
\[
 E(s)=a e^{is}+(1-a^2)\frac{e^{-is}}{1+a e^{-2is}} .
\]
Consider the limiting derivative applied to the forcing at order $u$. The seed gives zero projected bulk forcing at this order, and $F$ on the circle has coefficient $\cos(s+t)-1/4$. Choose $\dot A=1/a,\ \dot d=1/4$, with dots now denoting first-order coefficients. For the mean displacement choose $\Pi\eta=\zeta(r)(x,y)^t/4$ and $\Pi v=0$. For the oscillatory part take
\[
 \eta_{\rm osc}=\operatorname{Re}\big(e^{it}\nabla q(\xi)\big),\qquad
 v_{\rm osc}=\operatorname{Re}\big(-3i e^{it}q(\xi)\big),\qquad
 q(\xi)=\frac{1/a-a}{2a^2\xi^3}
       \left[a\xi^2-\log(1+a\xi^2)\right].
\]
This $q$ is analytic past the disk by the logarithm series. It has only negative angular modes, and $q/\xi$ tends to $(1/a-a)/4$. Equation (6) at zero gives $\dot U=R(t)\eta$, $\dot Z=v-(J(x,y)^t)\cdot\eta$. These formulas satisfy (9) and the mean gauge. On the circle
\[
 \xi q'(\xi)+3 q(\xi)=(1/a-a)\frac{\xi}{1+a\xi^2}
                         =E(s)/a-e^{is}.
\]
Thus all angular rows of the first-order strength trace are matched. The singular homogeneous pair of (10) is set to zero here. The proof of (11) is independent of this choice.

[spin_check.py](spin_check.py) starts from the Cartesian columns, checks (1), (2), the linear forcing and full first-order waveform by the closed generating function, and the high-mode inverse matrix, low-mode exception set and coframe arithmetic. Its first-order calculation differentiates the determinant and covector expressions directly for arbitrary $q,q',q''$. Time averaging removes the purely radial gauge correction from the two projected equations. No finite truncation of the phase or angular grid is needed.

## Scope of nesting and shear

For the full nonlinear example the map and its derivative estimates hold in **disk Cartesian** variables, including $y=0$. The slope of the section relative to the standard meridional frame is controlled on the entire disk by the $C^1$ estimate at fixed physical azimuth. Hence the whole disk is embedded, simultaneously for every azimuth. The radial evolution continues the same solution past $r=1$. The flux adjustment in §5 of transverse.md is supported in this regular region away from zero. It maps each ray increasingly to itself, fixes the requested torus and leaves the regular core unchanged. This proves full nestedness through the core and a positive-width exterior collar. All field lines are regular circles of a product fibration and the transform is the integer $m$ on **every** such torus. Therefore $d\iota/d\psi=0$ in this example. Neither the angle normalization nor any smooth regular flux relabeling can change that conclusion.
