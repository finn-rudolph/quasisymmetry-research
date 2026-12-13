# Computing a finite-width mirror-point objective

[mirror.py](mirror.py) and [metric.py](metric.py) plus NumPy and SciPy suffice. The algorithm implements [tip (3)](tip.md#1-formula-and-proof), the mean square of the first-order changes in normalized toroidal flux from launch to successive mirror points. It is for a smooth near-QA or near-QH **vacuum** annulus, one dominant well, positive charge, no electric field, fixed energy and a finite number of bounces. It is an objective to test, not a loss estimator. A different [local calculator](use.md) is available for the zero-width magnetic drift.

## Input

* Use regular Boozer surfaces at increasing **positive** $s=\psi/\psi_c$, bracketing the entire projected orbit, with $\psi_c$ a fixed toroidal flux **per radian**. Obtain $\iota$ and the real signed or complex spectrum of $b=|\mathbf B|$ on each. The model uses **vacuum longitude** $\mathbf B=G\nabla\phi$, $G>0$, i.e. $I=0$ and zero radial covariant component. A residual radial covariant flux function $K(\psi)$ can be absorbed by $\phi\mapsto\phi+\int K\,d\psi/G$ with the corresponding change of spectral phase. A radially varying arbitrary toroidal shift left in the data would affect this calculation. Use smooth, consistently phased poloidal angles too. Keep the same modes at each radius, including explicit zero pairs for possible design variations. Verify the transform, mode conversion, radial phase convention, fit and unresolved tail at off-grid radii.
* Use the convention and rows of the [single-surface input](use.md#inputs-and-example), i.e. $C\cos(m\theta-n\phi)+S\sin(m\theta-n\phi)$ once per real wave with physical $n$ per full turn. Supply $[0,0,B_{00},0]$ also. For the complex API provide both signs of every pair. Use a fixed signed target $(1,N)$, $\iota-N$ of one sign, and one strength unit for **all** the spectra and the constant reference strength $b_*$.
* Set the physical width parameter $\eta=m_*v_0G/(e_* b_*\psi_c)$ in [orbit (1)](orbit.md#equations-and-internal-checks). Use a consistent unit system, e.g. SI, with particle mass $m_*$, speed $v_0$, positive charge $e_*$, and $G$ in tesla metres. Hold the physical inputs fixed when comparing designs, updating $\eta$ if $G$ changes. The synthetic example uses $b_*=1$, $\eta=0.075$. Neither is a recommended design setting.
* Choose a launch surface $s_0$, number of **full** bounces $n$ and interior band in fractional turning strength, with uniform weights in this band, launch phase and the next $2n$ mirrors. These weights represent a chosen test. Physical particle weights require a separate model. The result $D_{\rm tip}$ is dimensionless in $s$. Multiply by $\psi_c$ to convert to flux per radian.

## Example

[annulus.json](annulus.json) is synthetic angular data on an annulus. It includes sine components, shear and both signs of $mN-n$ in the real rows. From the repository root run

~~~sh
SW_THREADS=1 swarm/sw run X166 -u swarm/X166/mirror.py swarm/X166/annulus.json --refine --gradient
~~~

[Output](annulus.txt). With 96 pitches, 320 nodes per half bounce and 16 full bounces, $D_{\rm tip}=0.00133979466$. The absolute change on doubling both quadrature counts was $5.7\,10^{-15}$. This excludes radial and orbit-integration errors. In a script alongside these two modules one may use

~~~python
import json
from pathlib import Path
from mirror import build
from metric import from_real

d = json.loads(Path(__file__).with_name("annulus.json").read_text())
data = d["surfaces"]
rows = [v["modes"] for v in data]
op = build([v["s"] for v in data], [from_real(r) for r in rows],
           [v["iota"] for v in data], d["N"], d["s0"], d["eta"], d["b_ref"],
           turns=d["turns"], band=d["band"], pitch_nodes=96, leg_nodes=320)
cost, g = op.cost_gradient()
real_derivatives = op.real_gradient(rows)
~~~

For $k=mN-n>0$ retain raw complex coefficients in a matrix with one row per surface and columns in op.keys order. The cost equals $D_{\rm tip}^2$. Its frozen differential is $\Re\sum_{i,j}\bar g_{ij}\,dc_{ij}$. In the real interface there is one group per surface, with off-target rows $[m,n,\partial_C D_{\rm tip}^2,\partial_S D_{\rm tip}^2]$ in original order. Multiply by the spectrum Jacobian for a design gradient. For several launches or bands one can sum weighted costs and sum the weighted gradients. One can also multiply the response factors by a compact basis of realizable spectrum perturbations before forming a small quadratic program, as in [the redesign](tip.md#2-protocol-before-the-comparison).

## What is frozen and what can fail

The kernel interpolates $\iota$ and all complex amplitudes by a single polynomial in $\sqrt s$ over the selected interval. Choose a local, well-conditioned radial grid and check interpolation by changing it. The reference strength retains $mN=n$. For each pitch DOP853 tracks **one** orbit on this projection to the next two simple zeros of parallel velocity. The strength and phase along the orbit enter two Gauss integrals per harmonic and radial basis function. QR compression of the finite sums in [tip (2)](tip.md#1-formula-and-proof) and then the pitch blocks gives a sum of squared norms by $k$. All launch phases are included by Parseval. This works also at exact return of a toroidal phase. Fast oscillations may need many more quadrature nodes than in the example.

An off-target amplitude update can be scored cheaply by op.cost_gradient(c). This function keeps the projected spectrum, transform, particle inputs, band and orbits frozen and **does not rerun any well or trajectory checks**. Use a trust region, recompute the equilibrium, and rebuild the operator and validate actual orbits for promising changes. A change of symmetric coefficients or transform requires rebuilding the kernel. No derivative through those inputs is supplied. The model can fail badly at a cancellation, at large ripple or after many periods.

The code screens the finite launch series by the [dominant-harmonic and root guards](use.md#what-the-program-checks), checks the interpolated transform for zeros, and checks orbit domain, energy, mirror positions, transversal crossings and return on the **projection**. These are numerical checks. They cannot establish regular surfaces, sufficient spectral resolution, retention of the well in the asymmetric orbit, absence of islands, or confinement. The storage limit is on the product of key count, surface count and pitch count. If splitting a large operator by $k$, include all projected modes in each part and group each full $k$ block together. Check the launch guard separately on the combined field. Do not discard small entries selectively without convergence tests.

## Internal tests

[mirror_check.py](mirror_check.py), [output](mirror_check.txt), **numerical CLAIM**, float64. In the three-surface example the relative norm discrepancy of all 18 off-target real derivatives against centered differences was $4.84\,10^{-14}$ or less for the frozen quadratic. The homogeneity identity $\Re\sum\bar c g=2D_{\rm tip}^2$ held to $4\,10^{-16}$ relatively. Constant angular translations, replacing $\theta$ by $\theta-3\phi$ with the corresponding change of transform and target and multiplying all strengths including $b_*$ by seven preserved the cost within $1.1\,10^{-13}$ relatively. With projected modes only, the cost was zero. A missing reality condition, a transform crossing, a negative normalization and excessive width were rejected.

For a second comparison use the QA0 and QH0 fits on seven radial nodes. Retain every projected wave but only the off-target block $|m|\le3$, $1\le |k|/P\le5$ with $P$ field periods, for 35 independent complex amplitudes per radius. Compare this generic operator against the [design implementation](tip.py) using its full radial polynomial for those waves. With 24 pitches, 320 nodes per leg and 16 bounces the relative differences in the squared score were below $6.2\,10^{-12}$ in both cases. The two methods share integration software and physical conventions. This checks assembly and normalization of the specified finite problem. For a separate analytic comparison see [the radial phase example](radial_phase.md).

The following includes the source-field tests and hence requires the [regenerable sensitivity cache](redesign.md#replay). Using the standalone calculator itself does not need that cache.

~~~sh
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/mirror_check.py
~~~

### Full finite spectra

**Numerical CLAIM.** [Base](mirror_full.txt) and [refinement](mirror_full_fine.txt). Apply the same comparison to **all** retained amplitudes including zeros in the rectangular $(m,k)$ table at every radius. Use 32 bounces at the nominal radius and width. At seven radii, 96 heights and 512 nodes per leg, the largest relative difference in squared cost between the two calculations was $5.60\,10^{-10}$. At nine radii, 192 heights and 960 nodes per leg it was $4.37\,10^{-12}$. The RMS estimates themselves changed by less than $5.3\,10^{-9}$ relatively. This leaves the source spectra and model assumptions fixed.

| Starting field | $D_{\rm tip}$, fine | Independent complex variables | Kernel time | Median cost and gradient |
|---|---:|---:|---:|---:|
| QA0 | .00295233528 | 18,792 | 11.3 s | 13.6 ms |
| QH0 | .03104248775 | 22,446 | 12.3 s | 16.2 ms |

The median is over twelve calls to the dense frozen operator. The variable count includes every input radius. These timings exclude obtaining the torus fits and raw coefficients. The [local phase operator](advance.md#checks) eliminates the radial input columns from this part of the calculation and is substantially cheaper here.

~~~sh
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/mirror_check.py --full --pitch 96 --leg 512 --turns 32 --tol 1e-10
SW_THREADS=4 SW_TIMEOUT=3500 swarm/sw run X166 -u swarm/X166/mirror_check.py --full --grid fine --pitch 192 --leg 960 --turns 32 --tol 2e-12
~~~
