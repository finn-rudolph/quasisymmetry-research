# A cheaper phase calculation and its error

The [matched comparison](phase.md) uses only local pitch integrals, with a phase change from one period to the next. The physical inputs and launch conventions are those of [the mirror score](mirror.md). This is an intermediate approximation between the full projected bounce and a single-surface drift norm. The latter averages a drift velocity and loses phase information from one bounce to the next. A design can change whether repeated radial shifts reinforce one another at relevant pitches.

## Why use the discrete phase?

**X166 CLAIM.** Use the smooth compact wells, vacuum equations, finite toroidal spectrum and notation of [horizon §1](horizon.md#1-setup-and-claims), without any resonance condition. Keep $s_0,y(q)$ fixed as the width $\eta$ changes. Use uniform phase, a fixed regular pitch distribution and both tips in each of $n$ bounces. Define $D_{\mathrm{advance}}$ by [tip (3)](tip.md#1-formula-and-proof) with
$$
  \widehat b_k=\frac{2\eta}{|w|}A_{1,k},\qquad
  \widehat a_k=\widehat b_k/2,\qquad
  \widehat z_k=\exp\left(ik\eta\,\frac{2Z_0}{w|w|}\right).
  \tag{1}
$$
$A_{1,k}$ includes the off-target amplitudes, $w=\iota(s_0)-N$. For any fixed finite $T_*>0$, uniformly over $n\ge1$ with $n\eta\le T_*$ and sufficiently small $\eta>0$,
$$
 |D_{\rm tip}-D_{\mathrm{advance}}|\le C_{T_*}\eta^2.
 \tag{2}
$$
This is absolute error of the RMS **first variation**. Moreover for actual mirror RMS $L_n$ in $B=B_0+\epsilon f$ and the two linear scores applied to $f$,
$$
 |L_n-\epsilon D_{\mathrm{advance}}|\le C_{T_*}(\epsilon\eta^2+\epsilon^2)
 \tag{3}
$$
for small positive $\epsilon$. This concerns a bounded exposure $n\eta$, including many bounces as $\eta$ decreases. No estimate here is uniform as $T_*\to\infty$ or as the maximum frequency grows.

### Proof

The projected equations [(1) in orbit](orbit.md#equations-and-internal-checks) in variables $(s,t,\phi,\xi)$ extend smoothly to signed $\eta$ near zero. Use initial $\phi=0$ at the left root $t_-$ and denote the two subsequent crossing times by $\tau_R,\tau_L$. All the maps below are smooth with uniform derivatives by smooth ODE dependence and transversality. At each mirror the conserved momentum forces $s=s_0$. At the left return $t=t_-$, $\phi=\Delta(\eta)$, $\xi=0$. Reverse the projected orbit by sending $\tau$ to $\tau_L-\tau$, $\xi$ to $-\xi$, and subtract $\Delta$ from $\phi$. The reversed curve solves the projected equations at $-\eta$ with exactly the original initial point. In particular $\Delta(-\eta)=-\Delta(\eta)$ in the lift.

Fix $k>0$, let $z=e^{ik\Delta}$ and use $a,b$ for the left-to-right and full-return coefficients in [tip (1)](tip.md#1-formula-and-proof). The momentum weight $\xi^2/B_0+1/(2y)$ is even in $\xi$. The Fourier factor picks up $z^{-1}$ and the prefactor changes sign. The first leg becomes the reversed second leg. Hence
$$
 b(-\eta)=-z^{-1}b(\eta),\qquad
 a(-\eta)=-z^{-1}(b(\eta)-a(\eta)).
$$
Thus $e^{-ik\Delta/2}b$ is odd, while $e^{-ik\Delta/2}(a-b/2)$ is even and vanishes at zero. This uses no stellarator reflection symmetry. With [the first derivatives in horizon (3)](horizon.md#3-shrinking-the-phase-per-bounce), put $\omega=e^{ik\Delta/2-ik t_-/w}$. We obtain
$$
 b=\omega\widehat b+O(\eta^3),\qquad
 a=\omega\widehat a+O(\eta^2),\qquad
 \Delta=\eta\,2Z_0/(w|w|)+O(\eta^3).
 \tag{4}
$$
The phase $\omega$ is common to both events for this harmonic at this pitch. It does not change the squared score.

Write $S_j(z)=\sum_{h<j,\ h\ge0} z^h$. For $j\le n$,
$$
  |z^j-\widehat z^j|\le Cj\eta^3,\qquad
  |S_j(z)-S_j(\widehat z)|\le C j^2\eta^3 .
$$
The full-return prediction $S_j b$ therefore differs from $\omega S_j(\widehat z)\widehat b$ by at most $C(j\eta^3+j^2\eta^4)$. The opposite-mirror term $z^j a$ costs an additional $C(\eta^2+j\eta^4)$. The claimed uniform absolute error follows by the triangle inequality for the pitch, phase and event norm, or Parseval and the finite spectrum. This proves (2).

For (3), use [the smooth maps of horizon §4](horizon.md#4-control-of-the-actual-displacements). All increments of the perturbed left return, including the angular increment, vanish identically at zero width. Its radial increment and that of either mirror vanish also at $\epsilon=0$. The drift in starting $s$ is therefore bounded by $C n\eta\epsilon$ and the cumulative deviation in phase from projected rotations by $C\epsilon (n\eta+(n\eta)^2)$. Small $\epsilon$ keeps the iterates in the fixed compact neighborhood. In each radial increment the linearization in $\epsilon$ costs $O(\epsilon^2\eta)$, and replacing the starting coordinates by those on the projected orbit adds at most $C_{T_*}\epsilon^2\eta$ by the coordinate derivative bounds. Their sum over $n$ periods and a possible half gives $O_{T_*}(\epsilon^2)$ at every event. Combine with (2).

The extra order for $b$ and $\Delta$ in (4) is important. Summing generic second-order errors over $O(1/\eta)$ periods would give only first-order accuracy. For a single bounce even (2) need give only an $O(\eta)$ **relative** error when the leading RMS is of order $\eta$. At a cancellation the bound can lose all relative significance. The [two spectra with different radial phases](radial_phase.md) give an extreme example where (1) vanishes on the reference surface and misses the width-dependent motion.

## Using an equilibrium

[advance.py](advance.py) uses [metric.py](metric.py), NumPy and SciPy. Read [mirror input](mirror.md#input) for units, mode convention, pitch band, radial nodes and vacuum assumptions. Use the same [example](annulus.json) as for the finite-width estimate.

~~~sh
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/advance.py swarm/X166/annulus.json --refine --gradient
~~~

With only local data, call the Python function directly in the same directory.

~~~python
from advance import build

op, phase = build(table, iota, N, projected_ds, shear, eta, b_ref,
                  turns=32, band=(.09, .91), pitch_nodes=192, bounce_nodes=896)
score_squared, g = op.cost_gradient()
~~~

Here table uses both signs of each complex wave $e^{i(m\theta-n\phi)}$, as in [the radial score](use.md). Give **all and only** projected modes $(m,mN)$, including the mean, in projected_ds, differentiated in $s=\psi/\psi_c$ at fixed angles in the **original** units. Give $d\iota/ds$ as shear. Include explicit zeros where necessary. Compute with a common strength normalization when differencing, including $d B_{00}/ds$. The file interface interpolates amplitudes and transform as polynomials in $\sqrt{s}$ and differentiates them. Verify interpolation and derivatives separately. The projected advance array is $\eta\,2Z_0/(w|w|)$ at ascending Gauss nodes. In particular a small shear alone does not imply a small phase.

For each pitch and $k>0$, multiply $|\widehat b_k|^2$ by
$$
 \frac1n\sum_{j=0}^{n-1}\bigl(|S_j+\widehat z_k^j/2|^2+|S_{j+1}|^2\bigr).
$$
This includes both signs of $k$ and both tips. Average uniformly in fractional height. The code uses the [same projected integral and guard](use.md#what-the-program-checks) as for the drift, with the changed phase and pitch weights. It compresses the columns in each frequency block by QR. The gradients use $dD_{\rm advance}^2=\Re\sum \bar g\,dc$ for the **off-target** complex amplitudes with $k>0$. The file outputs the corresponding real derivatives at every input radius, including the interpolation weights. As for the other scores, this holds at fixed projection, transform, projected derivatives and physical inputs. Refresh them after changing the equilibrium.

A large $k\eta$ or inaccurate $Z_0$ can spoil this approximation. The local test does not check the width of the actual orbit, persistence of the well in the annulus or orbit loss. Resolve rapidly varying phases with additional pitch nodes. Check a proposed design by recalculating both the projected and the full trajectories.

## Checks

**Numerical CLAIM, float64.** [Example output](advance_example.txt). The local result at 192 pitches, 896 nodes per leg and 16 bounces is $0.00134328209$ against the [finite-width result](annulus.txt) $0.00133979466$. Doubling both quadrature counts to those values moved the local result by less than $10^{-16}$, with no change to radial sampling.

[Script](advance_check.py), [base](advance_check.txt), [fine](advance_check_fine.txt). Across the two checks, the relative norm difference in 18 real gradient entries against centered differences was below $4.8\,10^{-14}$. An angle translation with unit and poloidal basis change preserved the cost to $6.6\,10^{-14}$ relatively. For zero projected radial derivatives and shear, the computed phase was exactly zero and the expected squared response ratio $(2n+1)(4n+1)/15$ to the one-bounce response at $n=16$ was reproduced to $5\,10^{-16}$ relatively. At fixed exposure, dividing width by 1, 8 and 64 while multiplying bounce count by the same factor gave relative local-to-finite-width RMS discrepancies of .002603, .00003976 and .00000069. This is consistent with (2).

Using the central surface of each starting field with its full finite spectrum and projected derivative, the standalone calculator and [the design kernel](phase.py) with those same inputs agreed to $1.2\,10^{-13}$ relatively or better in squared score, with phase-range endpoints within $8\,10^{-14}$ radians. This uses 96 and 192 heights, both with 640 integration nodes. It checks a constant-input comparison. The actual optimization additionally interpolates off-target sensitivities and amplitudes from three different radii. On the finer grid the standalone assembly took about 1.1 s QA0 and 1.2 s QH0 for 2,088 and 2,494 independent complex entries. Median times of twelve calls including the frozen gradient were .69 ms and .86 ms. These timings exclude field solves and are machine dependent.

~~~sh
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/advance_check.py
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/advance_check.py --fine
~~~
