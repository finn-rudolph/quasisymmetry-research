# X5 result: the chart has regular zeros at every order; no toroidal FOUND

**Lane complete.** Outcome (a) holds for the stated normalised chart equations:
there are exact regular stage11 and stage12 jets, and an analytic germ extending
them to all orders. The zero comes from X4's translation-invariant magnetic field,
with a non-Killing pressure-normalised u and pressure shifting under translation.
It is therefore **not** a magnetic field without Euclidean symmetry and **not**
a toroidal solution. The local chart's earlier identification with magnetic
non-symmetry was too strong.

No positive infimum or degeneration-only alternative can hold for the entire
chart class: zero is attained at a regular analytic germ. Whether any of M15's
original branches reaches that locus, or another genuinely non-symmetric zero,
remains open. The numerical valleys do not prove nonexistence.

## 1. Exact regular chart zero — LEMMA, written proof

Starting from X4's exact field

    B=A e_phi+A alpha r(phi+k log r+ell)e_z,
    p=A²[alpha z-log r-alpha²r²(phi+k log r+ell)²/2],
    u=-curl B, C=A² alpha k!=0, D=0,

`exact_seed.md` constructs analytic (p,b,s) coordinates and fixes exactly the
rotation, origin and residual s-gauge of M2. At v0=-3/4, A=4/5,
h=(104/125)^(1/4), r0=h, alpha=1/h, k=1, it has b0=e_s(0)=1,
C0=.670114696..., |u0|=1.202973704..., and beta0 nonzero. The implicit
coordinate gauge is analytic by a nonzero scalar Jacobian. Every equation holds
at every order, so the conclusion is not based on a floating-point root.

Independent checks with `chart_seed.py`:

| Case | Full equation residual | Evidence |
|---|---:|---|
| stage11, NumPy Taylor arithmetic | 1.92e-15 | float64 |
| same coefficients, original JAX chart | 1.97e-15 | independent implementation |
| stage12, negative-v branch | 1.885e-70 | mpmath, 70 digits |
| stage12, positive-v branch | 2.278e-70 | mpmath, 70 digits |

The positive-v branch has C0/|u0|=16/45 and e_s/|u0|⁴=1480/6561; the
negative-v branch has 16/(5sqrt(33)) and 520/1089. Both are regular, with finite
coefficients. Decimal coefficients are saved in `runs/seed_*_coefficients.txt`.

Global failures are explicit: B has translation symmetry; its angular formula
is multivalued around a full cylindrical annulus; p_z!=0 excludes compact
regular pressure surfaces. No FOUND is claimed.

## 2. Exact reduced Hessian — calculus LEMMA, numerically validated implementation

`reduced_hessian.md` proves the affine-fiber Schur-complement formula for the
Riemannian Hessian of the stage11 least-squares value on the stage10 low base.
`exact_hessian.py` computes it with AD, without finite differences of gradients.
At b1 it costs 0.18 s after compilation; uncomplicated full Newton steps take
roughly 17–30 s, with rejected trials taking longer. M15's Hessian alone cost
approximately 4 min per step.

Corrected finite differences agree with the Hessian to 4.4e-5/6.2e-5 relative
at h=.002/.0005, and with the gradient to 8.2e-4/5.6e-5. The smaller-step
Hessian check is limited by constraint correction and round-off. The leading
negative eigenvalue is stable. Logs: `runs/validate.txt`.

An implementation issue was corrected: after a stage10 constraint correction,
the high fiber must be reoptimised before using the envelope derivative.
At M15's saved b1 endpoint, a high-fiber move of norm .01146 leaves the objective
unchanged but changes the projected gradient by 81.4%. This is an endpoint audit,
not a claim that every earlier gradient had that error.

The physically normalised objective (rescale to |u0|=1) and its state-dependent
weights are also differentiated exactly. Direct field/coordinate rescaling
validates the weighted fiber value to 1.9e-11/2.6e-9 relative at two scale factors.
Its Hessian-vector FD checks agree to 1.3e-5/4.4e-5. See `diagnostics.md`,
`check_scaling.py`, `runs/check_scaling.txt`.

## 3. Continuation and degeneration — numerical CLAIMs, no minimum theorem

Eight b1 Newton steps gave:

| Quantity | Start | End |
|---|---:|---:|
| raw stage11 residual | 3.929e-5 | 2.003e-5 |
| residual at unit u norm | 4.224e-5 | 6.239e-5 |
| u norm | .9919 | .8937 |
| C0 divided by u norm | .6567 | .5229 |
| e_s divided by fourth power of u norm | 1.033 | 1.567 |
| normalised finite-jet growth proxy | 4.476 | 5.975 |

Constraints stayed around 1e-12; the Hessian retained negative curvature. Raw
improvement was not improvement of the physically normalised residual. This
finite segment establishes neither a limiting degeneration nor a positive
minimum. A finite-degree coefficient ratio is not a certified convergence radius.
Files: `continue.py`, `runs/b1.txt`, `runs/b1.jsonl`, saved checkpoints.

## 4. The exact zero's extra directions — numerical quadratic/cubic audit

At the exact zero, stage 10 remains regular with M10 rank 572, compatibility
rank 46 and fiber rank 233. The 19 stage-11 conditions have differential rank 3
on the eight-dimensional base, leaving five low tangent directions. Stage12
adds no detected linear condition on them. Three directions belong to the
explicit analytic family; two are additional. See `seed_tangent.py`.

The extra two directions have one indefinite quadratic obstruction. Both real
null combinations pass the full stage12 quadratic test to the control floor.
This is a tangent result, not a nonlinear branch. See `quadratic_audit.md`.

At cubic order both directions have nonzero quotient obstructions:

| Stage, rho | Cone0 | Cone1 |
|---|---:|---:|
| 11,.3 | 1.17e-5 | 7.91e-8 |
| 12,.3 | 2.00e-5 | 1.72e-7 |
| 12,.4 | 1.88e-4 | 8.69e-7 |

All second-order high-fiber freedoms were included. At stage12, first-order
family drift and mixed cubic terms were also tested. Controls are at 1e-13 to
7.4e-12. The necessary constant-rank interpretation and numerical rank choices
are explicit in `cubic_audit.md`. **This is strong float64 evidence, not an exact
or interval-certified exclusion theorem.**

A pinned amplitude .05 solve off the known family lowered the stage-11 residual
from 1.38e-8 to 2.92e-10 in 12 steps; it did not reach zero or a confirmed minimum.
Its B-only Killing defect is nonzero (smallest/largest singular value .0136),
while the exact seed's is 4.0e-16. Thus the approximate jet breaks magnetic
symmetry but fails the exact equations. Files: `pinned.py`, `killing.py`,
`runs/pin_a05.txt`, `runs/killing_audit.txt`.

## Reproduction

All commands run from the repository root, with output redirected inside X5:

    SW_TIMEOUT=900 swarm/sw run X5 swarm/X5/chart_seed.py --N 12 --dps 70 > swarm/X5/runs/repro_seed.txt 2>&1
    SW_TIMEOUT=900 swarm/sw run X5 swarm/X5/seed_tangent.py > swarm/X5/runs/repro_tangent.txt 2>&1
    SW_TIMEOUT=900 swarm/sw run X5 swarm/X5/seed_quadratic_full.py --N 12 > swarm/X5/runs/repro_quadratic.txt 2>&1
    SW_TIMEOUT=900 swarm/sw run X5 swarm/X5/seed_cubic.py --N 12 --rho .3 > swarm/X5/runs/repro_cubic03.txt 2>&1
    SW_TIMEOUT=900 swarm/sw run X5 swarm/X5/seed_cubic.py --N 12 --rho .4 > swarm/X5/runs/repro_cubic04.txt 2>&1
    SW_TIMEOUT=1800 swarm/sw run X5 swarm/X5/validate.py > swarm/X5/runs/repro_validation.txt 2>&1

The scripts write their generated coefficients only inside X5. For a valley
rerun use `continue.py ... b1_rerun --its 8 --tr .06`; the old `b1.stop` file
records the intentional pivot to the exact seed. `pinned.py` now defaults to a
tighter 1e-14 constraint tolerance than the original logged pinned run.

## Open / handoff

- No genuinely magnetic-symmetry-breaking exact stage11 jet or toroidal field
  was established here. The explicit all-orders zero is magnetically symmetric.
- Certify the cubic obstruction at both cone roots exactly, retaining all
  first-order family and second-order lift freedoms. X4's independent full-MHS
  finite-field calculation is the natural next step.
- Local equality of the solution germ with the explicit family, and global
  nonexistence away from it, require arguments not supplied by these numerics.
- M15's original branches remain undecided; none of their finite residual
  decreases proves a positive infimum, zero, or degeneration-only limit.

All X5 runs have ended. No files outside `swarm/X5/` were edited directly;
git and bulletin writes used `swarm/sw`.
