# X8: vacuum near-axis tower about a nonplanar closed axis

Working report; final numerical checks are still active. Evidence labels below are intentional.

## Outcome and scope

No exact quasisymmetric vacuum field was found, and no universal nonexistence claim is made. A regular nonplanar second-order formal construction reaches a terminal-equation residual of 3.62e-11. A third-order stationary residual is resolved in Fourier resolution in one stellarator-symmetric QA basin; allowing the axis amplitude to vary finds a lower positive stationary residual. The fourth-order sequence is not resolved: adding Fourier harmonics reduces its residual while higher-order geometry grows rougher. Consequently this lane does not establish the fourth-order obstruction proposed in the brief.

All computations fix I=p'=beta=0, G=G0>0, B0=1 and psi=r^2/2. The main basin has nfp=2, G0=1.0548405528299076, and starts from the QA axis in `refs/near_axis_quasisymmetry.tex`, Sec.5.2. The initial cylindrical coefficients are R=(1,.173,.0168,.00101), Z=(0,.159,.0165,.000985). The baseline amplitude a0=.174495619564039 is the first radial Fourier coefficient of the axis in P2's rotating **Boozer** frame, not the original cylindrical coefficient .173. Other axis coefficients, eta and all retained QS constants are relaxed. Every numerical search uses stellarator symmetry. These results do not survey QH axes, nonsymmetric coefficients, or every QA basin.

P_N tests physical QS through order N-1. The principal residual is the **terminal-reduced** system defined below; its norm is not P2's original full residual and is not a physical Boozer-breaking field amplitude. All finite-stage residuals include lower-order equations. In particular a nonzero N5 residual cannot be assigned purely to fourth order when N4 was not solved exactly. Each order and amplitude is separately relaxed: matching amplitude between N4 and N5 does not mean identical axis shape or identical lower-order geometry.

## Proved formal statements (LEMMA)

1. **Terminal completion.** For N>=2, smooth periodic vacuum lower coefficients satisfying E1 through N-2 and E2/E3/E4 through N-1, a nonzero axis tangent and invertible first-order transverse section, a smooth periodic x_N and generally phi-dependent B_N complete the next stage iff

       C_N = E2_N|xN=0 - (1/N) dtheta E1_(N-1)|xN=0 = 0.

   E1 fixes the tangential x_N, E2 supplies C_N, the normal E4 map is an onto homogeneous-polynomial divergence, and E3 determines B_N. If the axis curvature never vanishes, the proof is strengthened: an arbitrarily prescribed B_N (including QS) is possible, since E3 fixes the curvature-normal projection and the remaining binormal displacement still solves E4. Proof: `terminal_reduction.md`. This is an equivalence for smooth formal terminal coefficients, with no finite-Fourier restriction on their reconstruction and no convergence claim. For any terminal extension, the same proof file establishes ||R_terminal|| <= sqrt(2)||R_full P_N||; the norms are not equal.

2. **Explicit compatibility and harmonic cancellation.** With D_a=x_(a,phi)+sum iota_(2j)x_(a-2j,theta),

       N C_N = sum_(a+b=N; a,b>=1) [a D_a.x_(b,theta) - b D_(a,theta).x_b].

   Its highest theta harmonics +/-N cancel term by term, so C_N has N-1 coefficient functions, in H_(N-2). Proofs: `terminal_reduction.md`, `function_count.md`. At N5 the pairs are (1,4),(2,3),(3,2),(4,1), involving only iota0,iota2. The proof file gives the explicit theta-mode1/mode3 equations (two complex or four real functions), independently audited to1.7e-14 by `verify_fourier.py`. This identifies the exact conditions but does not eliminate lower geometry to obtain an axis-only factorization.

3. **Odd-order transform gauge.** For odd N>=3, iota_(N-1) appears in the vacuum P_N tower only as iota_(N-1)*dtheta(E1_0) in E3_N. It is undetermined on the lower constraint set and may be set to zero until the next even stage. Proof: `method.md`. Early full-P3 runs allowed this coefficient to grow to 12688/33917 and are discarded as conditioning artifacts, not obstruction evidence.

4. **Exact norm compression and circular control.** `method.md` proves the Fourier projection is an isometry on the stellarator-symmetric vacuum residual and gives the exact circular vacuum B=e_phi/R control with iota=0. This resonant, axisymmetric control does not satisfy the requested absence of Euclidean symmetry.

The nominal function count in `function_count.md` gives cumulative balances +1,-1,-4 at physical orders2,3,4. The mission's balanced third-order assertion would need an additional identity among C4 conditions; none is supplied in the cited setup. The generic block-rank explanation assumes nonzero curvature and a nonsingular section. **This bookkeeping is not a proof of independence on all solution strata and is not a nonexistence theorem.**

## Controls and numerical validation (CLAIM / TOOL)

- Random norm/JVP tests at N2..5 agree with raw P2 to <=4.5e-16 relative; doubling the angular grid changes compressed residuals by <=2.4e-15 (`runs/validate_projection.txt`). No modes within the known polynomial support are omitted.
- Terminal cancellation/reconstruction at N2..5 agrees to <=2.4e-15; the odd-transform identity agrees to <=6.4e-16 (`verify_terminal.py`, `runs/verify_terminal.txt`). These numerical audits support the separate written proofs.
- Circular control P3/P4/P5 residuals are <=1.7e-15. Perturbing iota to .3 returns to |iota|<=1.7e-16 in one Newton step (`runs/circular_control.txt`).
- Fixed QA first-order controls reproduce P2's iota=.4183069102 to6.5e-8, and the literature seed gives iota=-.4237226 (opposite orientation to the rounded reference +.424). A mild-axis first-order construction reaches9.98e-11. These are controls, not second-order QS solutions.

The main second-order continuation gives:

| nf | terminal N3 residual |
|---:|---:|
| 9 | 1.9543e-6 |
| 13 | 1.8776e-8 |
| 17 | 3.62279e-11 |

At nf17: iota=-.41809971, eta=.6171880, axis z-sine=.1484845, min curvature=.4744, max torsion=1.7173, min section Jacobian=1.05484055, maximum geometry coefficient1.474. The doubled-grid residual is3.6227897e-11 with coefficient difference1.2e-15. This is a bounded nonplanar finite formal control; it is not an exact all-orders field. The nf5/7 N3 attempts are incomplete descents along a family and are excluded from a floor comparison.

A bounded affine lift to full finite-Fourier P3 has residual7.66e-8 at nf17, dominated by high modes (`lift_lit_N3_nf17.*`). This illustrates why the smooth terminal completion and a finite-Fourier full lift must be distinguished.

## Third order (numerical CLAIM)

At fixed a=a0 the terminal N4 sequence is:

| nf | residual | residual in toroidal modes >nf |
|---:|---:|---:|
| 5 | 1.3168e-4 | see summary.csv |
| 7 | 1.6312e-5 | see summary.csv |
| 9 | 1.28008749e-5 | 3.20e-7 |
| 13 | 1.27826206e-5 | 4.29e-9 |
| 17 | 1.27826178e-5 | 6.83e-11 |

The nf13 exact-AD Hessian of (1/2)||R||^2 is numerically positive: minimum eigenvalue5.97e-8, maximum2.69e4, gradient norm7.55e-14, no negative eigenvalues. Its residual-Hessian symmetry error is1.23e-18 and directional finite differences agree to8e-14 absolute (`audit_N4_nf13.txt`). This supports a strict local minimum in the fixed-amplitude finite-dimensional SS problem; it is not an interval-certified lower bound or a global minimum. The regularity diagnostics remain bounded along nf9/13/17.

The amplitude continuation is not monotone: F(.10)=5.9726e-6, F(.12)=7.6579e-6, F(.14)=8.9494e-6, F(.21)=1.7048e-5, F(.25)=1.2926e-5 (nf17), F(.27)=5.8401e-6. Toward a=.10 the transform drops to-.10055 and higher coefficients grow to6.06. Toward a=.2912 the residual rises to6.48e-5 and coefficients grow to9.68, so that continuation was stopped. The failed large jump .14->.10 is excluded; the reported .10 result uses small-step continuation.

An envelope-gradient solve with all axis amplitudes free finds a=.2669485658 and F=4.636596e-6 at nf17, with full gradient~7e-14, iota=-.69629, eta=.58237, min curvature.295 and max coefficient1.48. Its531-variable objective Hessian has no negative eigenvalues numerically. The unscaled minimum5.09e-11 is small compared with the maximum5.36e4, so the scaled audit matters: scaling by inverse Jacobian-column norms gives minimum2.78e-12 and maximum6.07. The physical curvature in its weakest scaled direction is5.5054e-10, independently matched by residual finite differences to7e-16 at step.001. This supports a shallow local minimum; it is not an interval certificate. The nf21 resolution check is pending.

## Fourth order (numerical CLAIM; unresolved)

At fixed a=a0 the total terminal N5 residuals are:

| nf | residual | toroidal modes >nf |
|---:|---:|---:|
| 5 | .0130805720 | .000795 |
| 7 | .0123737496 | .00102 |
| 9 | .0120750445 | .000691 |
| 13 | .0116262999 | .000889 |
| 17 | .0107460501 | .001367 |
| 21 | .00826544961 | .001434 |

The nf13 Hessian is numerically positive (minimum7.91e-7, maximum3.88e5;615 variables; gradient norm1.85e-8), with directional checks agreeing to3e-10 absolute (`audit_N5_nf13.txt`). A local minimum at one truncation is not evidence of convergence as nf increases. The larger-resolution fits use progressively more short-wavelength geometry. Final nf21/nf25 and amplitude diagnostics pending. An exact-Hessian trust-region experiment at nf21 reduced the objective but remained nonstationary after30 steps; TRF was resumed from its improved checkpoint. No stopped optimizer run is labelled a resolved minimum.

The measured derivative norms concern the coordinate coefficients of the formal expansion. Their growth is evidence against identifying the tested sequence with one resolved smooth expansion; it is not by itself a coordinate-invariant field-singularity theorem or proof of an unbounded limit.

| nf | x4 L2 norm | first derivative L2 norm | third derivative L2 norm | mean toroidal mode | max axis torsion |
|---:|---:|---:|---:|---:|---:|
| 9 | 2.725 | 8.216 | 674 | .970 | 2.249 |
| 13 | 3.001 | 17.658 | 4266 | 1.716 | 2.889 |
| 17 | 4.020 | 48.046 | 14611 | 4.588 | 4.181 |
| 21 | 5.358 | 93.763 | 42228 | 7.626 | 5.962 |

The derivatives include the rotating-frame connection and are with respect to physical Boozer phi. Mean toroidal mode is weighted by Fourier L2 energy, with harmonic k corresponding to k*nfp. The nf21 fit is stationary (gradient infinity4.08e-10). Its lower total residual therefore reflects an actual change of the optimized geometry as harmonics are added. These residuals remain far above the third-order control's positive residual and do not reveal a third-order root.

## Comparison with M13

M13's final QA radius scan reports quartic-dominant behavior at its sampled moderate radii **and** a small cubic m=1 term (approximately7.8e-7*rho^3 versus2.5e-5*rho^4; crossover near.03). Thus the premise that M13 established exact third-order QS is too strong. Our positive third-order local residual is qualitatively compatible with its later cubic observation. The axes, optimization variables, normalizations and residuals differ, so no coefficient magnitude or exponent is inferred from our tower norm. Our unresolved N5 sequence does not independently validate a resolved quartic obstruction.

## Reproduction and remaining questions

Use only `swarm/sw run X8` from the repository. Heavy commands set `MALLOC_ARENA_MAX=2`, which avoids virtual-address allocation failures under the unchanged3GB cap; sw sets the core/thread limits. Scripts and logs are all in this directory. `chain1.sh`..`chain11.sh` preserve the experiments, including deliberately interrupted/failed attempts; they are history, not a single unattended successful pipeline. The authoritative selected data are `runs/summary.json` / `.csv`, and the plotted comparison is `runs/floors.png` / `.pdf`.

Remaining open: exact existence of third-order solutions outside the tested basin or on exceptional strata; a smooth bounded limit of the falling N5 sequence; fourth-order compatibility after genuinely solving the lower orders; axis-only symbolic elimination of the C5 conditions; analytic convergence and the complete physical acceptance tests. No candidate reaches the latter tests, so no FOUND is reported.

Representative rechecks (all outputs remain in X8):

```sh
MALLOC_ARENA_MAX=2 swarm/sw run X8 swarm/X8/verify_terminal.py
MALLOC_ARENA_MAX=2 swarm/sw run X8 swarm/X8/verify_qs_completion.py
swarm/sw run X8 swarm/X8/verify_fourier.py
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/vacuum_tower.py 4 13 swarm/X8/runs/recheck_N4_nf13.pkl --input swarm/X8/runs/term_lit_N4_nf9.pkl --nfp 2 --amp .174495619564039 --terminal --solver trf --iters 100
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/audit_stationary.py swarm/X8/runs/term_N4_profile_nf17.pkl --free-amplitude
```

`vacuum_tower.py` is the validated direct solver; `amplitude_scan.py` and `profile_minimize.py` perform continuation/profile stationarity. `validate_saved.py` doubles the angular grid; `series_diagnostics.py` measures coefficient and derivative growth. `reduced_vacuum.py` is an abandoned experimental variable-projection implementation and is **not** an evidence source. Failed/partial runs and the reasons for rejecting them are recorded chronologically in `NOTES.md`.
