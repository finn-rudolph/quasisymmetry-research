# X1: closed field lines around a regular axis, weak quasisymmetry (W): the local decision M7 could not reach

Codex lane (round 3, continued; continues M7, queued earlier as "M17"). Protocol: `swarm/README.md`, all sections,
with your ID X1. Your cores are 8-11 (`swarm/sw run X1 ...` pins them). Memory: up to `SW_MEM_GB=6`; single runs at
most 3 h (`SW_TIMEOUT=10800`).

## The question

Is there a (W)-quasisymmetric MHS equilibrium (grad p != 0) whose toroidal field lines are all closed around a
regular magnetic axis on which |B| = B0 varies (L2's branch "B0 varying along the axis": lines close after one turn,
axis curvature vanishes where B0' = 0, no symmetric member)? If this branch is inconsistent, it is inconsistent
already LOCALLY near one axis point, because the function count is local (M7, below). That would be a clean theorem:
no analytic solution of this branch exists even on a small piece of the axis.

## What is known (read these first)

- L2 (`swarm/L2/closed_line_near_axis.md`, refereed in `swarm/ORCH/referee_round2.md` section L2): the closed-line
  form (a)-(e) of the equations near the axis and the order-n condition Phi_n; Galerkin function count: +1 free
  function per order after Phi_4, -1 after Phi_5 (planar axis: 0 and -2).
- M7 (`swarm/M7/result.md`, `swarm/M7/NOTES.md`; refereed in `swarm/ORCH/referee_round3.md` section M7):
  - `tpsa_tower.py` (generic axis point) and `tpsa_infl.py` (at a curvature zero): the near-axis tower in truncated
    power series in s = th - th0, validated against an independent Cartesian recomputation (`check_cart.py`).
  - `rank.py`: float64 Jacobian ranks of the Phi-conditions w.r.t. the Taylor coefficients of the data and free
    functions. Null dimension through Phi_5 at a generic point: 83, 79, 75 at Taylor degree K = 14, 18, 22 (slope -1
    per degree); at a curvature zero the pointwise conditions are independent and the slopes are unchanged.
  - So the local solution set through Phi_5 has about 50 free constants, and the jet system becomes overdetermined
    (expected inconsistent) only from Taylor degree about 63 (66 at a curvature zero; planar through Phi_6: about 30).
    In float64 the singular values decay continuously from K ~ 26 (planar ~22): exponential ill-conditioning of
    Taylor jets with ~10 nested derivatives. A decision needs exact or 60+ digit arithmetic. Not done.
  - Periodic solvers (closure in th, axis closure not imposed): the eliminated scheme is unusable (residual ~k^8);
    the uneliminated solver `unel_solve.py` converges spectrally on the count +1 control (planar orders <= 3 + Phi_4:
    6.2e-6 at M = 8, 1.0e-8 at M = 12). The last M = 12 runs (`swarm/M7/runs/drive3.txt`, now finished) did NOT
    discriminate: planar orders <= 4 + Phi_5 (count 0) 1.9e-6 after 1200 evaluations, still falling; planar <= 5 +
    Phi_6 (count -2) 9.5e-6 at the time limit, still falling; general <= 4 + Phi_5 (count -1, M = 8) 1.45e-4, still
    falling. LM is too slow there (about 25 min per 1200 evaluations at M = 12).

## Tasks, in order of priority

1. **Exact local decision (main task).** Port M7's tower (`tpsa_tower.py`, generic point; then `tpsa_infl.py`) to
   exact arithmetic: rationals (Python `fractions`/`sympy`) or, better for speed, arithmetic modulo a large prime
   (Python ints; `flint` and `gmpy2` are NOT installed and cannot be installed), or mpmath with 60-100 digits.
   Calibrate first: reproduce M7's null dimensions at K = 14, 18, 22 exactly, and show a control that must stay
   solvable (the planar system through Phi_5, slope 0) stays solvable past the degree where the general one is
   expected to fail. Then decide the general system through Phi_5 at Taylor degree 60-75:
   - linear level: exact rank of the Jacobian at many random points (mod p at two primes) up to K ~ 75: does the
     null dimension reach 0 near K ~ 63 as the count says (or does a hidden identity keep it positive)?
   - nonlinear level (the actual question): does the jet system itself have solutions at that degree? Use the
     triangular structure (at each degree, check whether the new equations are affine in the newest Taylor
     coefficients, as M2's exact elimination found for the chart) to reduce it to finitely many conditions on the
     ~50 low-order constants, then decide whether those have a common solution (Newton in 60+ digits from many
     starts with exact or high-precision Jacobians, a mod-p consistency argument, or an exact elimination).
   An obstruction must be shown not to be an artefact of truncation or conditioning (state what is exact).
2. **Same at a curvature zero** (`tpsa_infl.py`), and the planar system through Phi_6 (decision near degree ~30,
   cheaper: a good first nonlinear test case).
3. **Optional, only if 1-2 are done or blocked:** a resolved periodic floor (faster Gauss-Newton with an exact
   Jacobian, e.g. via jax, resumed from M7's checkpoints `swarm/M7/u_c_N{N}_M{M}_p{p}.npz`), read against the
   control's 1.0e-8 at M = 12.

## Output

`swarm/X1/NOTES.md` (status line at the top), scripts and run logs in `swarm/X1/`, and at the end
`swarm/X1/result.md`: the statement (exact hypotheses: which definition of quasisymmetry, which branch, generic
point or curvature zero), the evidence level of each part (proved / exact mod p / 60-digit numerics / float64), and
what remains open. Import M7's and L2's code by path; do not edit their directories.
