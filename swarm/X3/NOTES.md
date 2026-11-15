# X3 NOTES

Status: FINISHED. Main stage10 question unresolved; no further promising tractable reduction found. Final account: `result.md`. Proved affine/normal-form reductions; validated computer-assisted stage9 certificate (33-dimensional real nonsymmetric family); three stage10 starting branches reached guard boundaries without a zero. Every run has finished; no process remains to poll.

## Scope and decisions
- Vacuum witness system: Lap chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1; local jets, C != 0 normalized to 1.
- M16's stage-10 count is not a proof. The symmetric locus and degenerate strata must be kept separate in any computation.
- Only write X3; import M16 read-only; Python via swarm/sw run X3. No network/packages.
- Initial route: reduce the high levels using their exact affine dependence, calibrate the reduced residual/Jacobian at stage 9, then search at stage 10 with explicit separation from symmetry and G0=0 / dF wedge dG=0. Investigate algebraic normal forms in parallel with reading, without launching other agents.
- Preserve all output and state in runs/. Final high-precision verification required for any promising candidate; float residual alone is a CLAIM.

## Next
Read remaining solver/reduction helpers, inspect saved jets, construct a gauge-controlled affine reduction. Check applicable analytic reductions for a usable invariant obstruction.

## Round 1 findings and implementation
- `inspect_jets.py`, `runs/inspect_jets.txt`: after |B0|=|X2|=1, d22 has strain ratio .95 but G0=-.0018 and |dF wedge dG|=2.4e-7. Angle-only checks obscure its weak magnetic variation relative to witness derivatives. New spatial normalization: ||Hess chi(0)||=1.
- `reduced.py`: independent sparse quadratic residual/Jacobian/Hessian, plus affine elimination of all levels > floor((L+1)/2); reduced derivative includes BOTH moving-projector terms. Fixed level 1 for initial searches (extra physical restriction, not all gauge).
- `check_reduced.py`, `runs/check_reduced.txt`: residual/Jacobian match M16 to roundoff at stages 5,9,10; contracted Hessian matches; projected derivative finite differences relative 2e-10,3e-8,5e-8. Stage-10 eliminates rank620 of640 high unknowns, leaving134 nonlinear coordinates with fixed1jet; no nonlinear conditions discarded.
- Small correction to inherited formulation: sum of levels is L+1, so affineness needs min high level h with 2h>L+1. At odd L, the statement "levels > L/2" is false (e.g. 5+5 contributes at stage9). We use high>=6 at BOTH stage9 and10.
- Next runs: reduced stage9 calibration from disturbed d27, followed by stage10 searches with H=1 normalization and lower-bound guard penalties for strain, signed G0 and |dF wedge dG| (one quarter start magnitudes). Penalty/bounded-stratum searches only produce numerical evidence, not an obstruction proof.

## Round 2 (ongoing)
- Stage9 calibration from a .001 perturbation of d27 converged: weighted residual2.57e-12, raw1.99e-11, sigma .521, Hnorm1, strain .503, G=-.0212, eFG=.167. `runs/cal9.json`; high-precision polishing prepared in `mp_polish.py` (not yet run).
- Stage10 `guard27` ongoing, 400-evaluation budget: weighted residual .014 -> <4e-6, sigma remains nonzero; eFG decreasing toward the explicit .0417 lower bound. No root/minimum claim; monitor to completion.
- Written proofs: `affine_reduction.md` Lemmas1-3 establish cutoff, exact affine elimination, moving-projector derivative. Lemma4 gives all stage2 solutions in B0=ez,u0=(a,0,1), a>0: 7 free derivative parameters; G0=-2a*h13 and strain^2=2(s^2+t^2). On G0!=0 spatial scale fixes h13=1. This is a normal form, not a stage10 obstruction.

## Round 3: new high-precision positive control
- `mp_polish.py` independently assembles harmonic coefficients as exact fractions and evaluates ALL raw witness equations with mpmath90 digits. Mixed-precision chord corrections use float only for the linear solver; raw multiprecision residual is authoritative.
- `runs/cal9mp.txt`, `runs/cal9mp_decimal.json`: stage9 refined in6 corrections to max raw3.45477386941e-79. Hnorm1, strain .5031036, G=-.0211725, eFG=.1668051. This is numerical CLAIM, not a formal existence theorem. Decimal coefficients are committed JSON (npy may be ignored).
- `guard27` finished400 evaluations: stage10 weighted residual2.58e-6, raw norm2.15e-5, max6.39e-6; strain .385, G=-.0952, eFG=.04175 just above guard .04170, max coefficient1.21. No root and no stationary minimum established (evaluation limit).
- Next: release the physical first-jet parameter a while retaining three fixed B0 coordinates and the u0 transverse-direction anchor; all projector terms retained. Continue from guard27 with guard fraction .99 to keep its existing bounds. Then other starts / boundary-stratum analysis if it stalls.

## Round 4: validated stage9 certificate; stage10 guard boundary
- `certify9.py` PASSED in3s after polynomial assembly: drop84 bracket-z rows using exact divergence identity; pick561 columns, fix33; interval110-digit residual/Jacobian plus conservative IEEE754 gamma_n bounds. Cnorm<190000, Hessian bound<17440, Fmax<3.46e-79, ||I-CJ||<2.2e-6. Radius1e-40 gives strict contraction and maps the box into itself.
- Full-box intervals exclude G0=0 and eFG=0. A6x6 minor of the six Killing columns K.chi lies in(1.0374e10,1.0375e10), so the exact finite magnetic jet has no Euclidean symmetry. `stage9_certificate.md` gives the complete argument and arithmetic hypotheses. Computational CLAIM for referee under protocol, not an open-set/infinite-series construction.
- Reproduction uses committed `runs/cal9mp_decimal.json`; proof center and selected columns are committed JSON. No reliance on ignored npy for certificate.
- Free-a stage10 run ended after600 calls: weighted2.4673e-6, max raw6.22e-6; strain .383, G=-.0951, eFG=.04133262 at guard boundary. Optimality1.2e-9, still not a certified min. `runs/free27.json` includes all coefficients.
- Next: independent b3 start with free a and strain/G/e guards; then inspect whether any useful algebraic/precision route remains. No stage10 zero or obstruction proof yet.

## Round 5 (final search comparisons)
- `freeb3`, a distinct M16 branch with free physical a, finished300 calls. Weighted residual .00444 ->3.81e-5; max raw7.40e-5. Strain hit its .00095879 lower guard, G=.538 and eFG=.664 remain substantial. This is approach toward symmetry arrested by the guard, not a root and not a minimum proof.
- `frees0` is the last planned comparison (300 calls). After it completes, package the result. The algebraic elimination still leaves134 nonlinear low coordinates before imposing the lower conditions; no factorization/nonvanishing identity has emerged. More unconstrained local paths reproduce the same boundary attraction, and no candidate merits a stage11 push.
- Certificate scope: computational validated-existence CLAIM for finite stage9 only; its written contraction/syzygy proof is complete given the implemented bounds. No stage10 obstruction proof is being claimed.

## Final verification and outcome
- `frees0` finished300 calls: weighted1.70 ->.02274; max raw.04349; strain at .03827 guard. No zero and no minimum proved.
- Stronger certificate rerun: use only degrees1..4 of K.chi. The6x6 determinant stays in(-1.880,-1.879) on the entire certified box; a strain component is also interval-separated from0. Thus highest-degree freedom is not responsible for non-symmetry. The certified square Jacobian plus IFT gives a smooth33-dimensional local stage9 family. `runs/certificate9_low.txt`, current `runs/certificate9.json`, `stage9_certificate.md`.
- `archive_checks.py` finished: saved endpoint JSON coefficients reproduce all reported raw residuals. Source stage9 jets archived as tracked JSON. All artifacts below2MB, and all computation output in runs/.
- Stop reason: no stage10 nonvanishing identity or coincidence component identified; available guarded local searches only repeat boundary attraction. The central question remains open. See result.md for exact hypotheses, evidence labels, reproducibility and remaining gaps.
