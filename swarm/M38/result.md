# M38 result: a real search for stage-10 jets with strain at generic points of U

Status (17 Nov 2026): **no real stage-10 jet of the vacuum system E with S(0) != 0 at a point with G(0) != 0, W(0) != 0
was found**, in 902 multistart runs that do find every known family of stage-10 jets with strain on the excluded loci
and all stage-9 jets. **This is numerical evidence, not a proof, and its strength is limited:** an isolated zero would
have been missed (calibration, item 9). Nothing here is a field: jets are not fields. Statements and proofs:
`theorem.md`. Log: `NOTES.md`.

## 1. Results, with evidence levels

| # | Statement | Level | Where |
|---|---|---|---|
| 1 | Engine at generic points in kernel coordinates (normal form B0 = e_z, u0 = (a,0,1), \|S(0)\| = 1; second jet = 7 numbers): stage 10 is 84 conditions (the coefficients of [Laplace(u.grad F)]_(n-4), n = 4..10) in 84 parameters (5 of them level-9 junk); a zero is a stage-10 jet and conversely | proved (theorem.md Lemmas 1, 2, Prop. 3; uses X12's symbol lemma, M18 Lemma 1) | `gen.py` |
| 2 | The conditions are affine in the kernel coordinates of levels 6..9: stage 10 = a separable least-squares problem, 34 nonlinear parameters (the 5-jet) and 50 linear ones | proved (Lemma 4 = M36 Lemma 1) | `vp.py` |
| 3 | Cross-checks: derivatives (1e-9); M36's independent `JetSys` vanishes on the engine's stage-9 jets (1e-10) and stage-10 control zeros (1e-11; 2e-33 at 40 digits); dim Z_9 - 5 = 28; X12's certified stage-9 centre reproduced (3e-15) with max \|coeff [Laplace(u.grad F)]_6\| = 3.35573259e-6 (X13: 3.3557324e-6); exactly 5 junk directions at stage 10 | numerical | `v1_engine_check.py`, `t1_staged.py`, `v2_known_jets.py`, `refine10.py` |
| 4 | Why earlier descents drifted: with \|S(0)\| = 1 the conditions decay trivially in five limits (T1 uniform field, T2 symmetric, T3 W0 -> 0, T4 G0 -> 0, T5 a -> oo = class (a) with shear witnesses g(psi) e_x); the scale-invariant residual q_n / (\|S\| N^(n-2)), N of degree one in Hess chi, removes T1/T2, walls remove the others | Lemma 5 proved; the rest bookkeeping + numerical | theorem.md Sec. 3, `solve.py` |
| 5 | CONTROL, stage 9 in U, same objective and walls: 14 of 16 generic starts converge to stage-9 zeros in 25..50 iterations | numerical | `runs/ctl9.npz` |
| 6 | CONTROL, no walls: 2 of 40 starts converge to stage-10 zeros with W0 = -5e-6, -2e-5 (G0 = 4.05, 3.71, \|S\| = 1): the rank-one family with strain | numerical | `runs/ctl00_a.txt` |
| 7 | CONTROL, G0 open (walls on W0, a, relative strain): 6 of 60 starts converge to stage-10 zeros with G0 = 0 (1e-10), a = 0.31..1.53, W0 = -93..120, \|S\| = 1; second jets H11 = H13 = 0, s = 0; the jets are EXACTLY invariant under the half-turn about e_y through level 8 (1e-9..1e-13): M18's stellarator-symmetric stage-10 jets, found with no symmetry imposed. Zero set of dimension 1 modulo junk (codimension 33). None extends to stage 11 (rho_11 = 4e-7..4e-4) | numerical; zeros confirmed at 30-40 digits | `runs/C3_w0_00*.npz`, `ana_zero.py`, `runs/refine_C3_7.txt`, `runs/mpref_C3_16.txt` |
| 8 | MAIN SEARCH in U (walls: W0, G0, a <= ~4, relative strain >= ~0.1): 449 direct starts (A3) + 191 two-phase starts (stage 9 first; A6) + 123 starts with weaker walls and a larger region (A7: beta .4, gamma .15, relative strain >= .05, a <= ~10) + 139 starts without the last two walls (A): **0 zeros**. Converged local minima of A3: 336, pairwise distinct except one pair (estimated number of local minima 10^4..10^5); normalised defect f^ = 2.4e-7 .. 5e-4 (median 8e-6). Basin hopping from the six lowest minima (20 perturbed restarts each) lowers them by at most 30 % | numerical | `runs/A3*.npz`, `runs/A6*.npz`, `runs/A7*.npz`, `runs/A.txt`, `runs/hopA3.txt`, `ana2.py` |
| 9 | CALIBRATION by planted zeros (same landscape): an ISOLATED planted zero (the constant F^(p*) subtracted, p* an interior local minimum): 0 hits in 86 starts. A planted 3-dimensional zero set (random affine 3-plane in the 5-jet parameters through p*): 1 hit in 155 starts (0.6 %; a synthetic landscape F - F o projection) | numerical | `runs/P3.txt`, `runs/P4.txt` |
| 10 | Restriction to UMBILIC second jets (Q = 0: the only real degeneracy locus of the transfer inside U, M21): 257 starts, 0 zeros; minima >= 1.3e-5 | numerical | `runs/U3*.npz` |
| 11 | COMPLEX jets (no walls): 19 starts, no zero (lowest 1.5e-8, unconverged). A reported complex 'zero' of an earlier variant was a zero of a holomorphic wall factor (caught by M36's `JetSys`); every zero is now cross-checked without normalisation | numerical; no conclusion over C | `runs/Z4.txt`, `runs/Z3_flawed.txt` |
| 12 | NEAR MISSES: the lowest runs sit next to W0 = 0 (W0/\|H\|^3 ~ 5e-3) with relative extension defect rho_10 = 4e-12..9e-10 (X12's optimised point: 1.6e-9; random stage-9 jets: 5e-4..3e-3). In MIXED PRECISION (conditions in mpmath, 30 digits, Jacobian to 15 digits) the best one (a = 1.80417, G0 = 0.87159, W0 = -0.03021) is NOT a zero: the scaled residual goes 2.4e-11 -> 3.8e-13 and then creeps (0.2 % per iteration); with W0 pinned closer to 0 the exact-arithmetic residual is LARGER (1.3e-11 at W0 = -8e-4, 3.8e-11 at W0 = -2e-5): the valley does not reach zero at W0 = 0. A second candidate (a = 4.96, G0 = -6.41, W0 = 4.04): 2.1e-11 -> 1.27e-12, stationary (relative gradient 4e-3). A control zero converges 7e-13 -> 3e-24 in 3 iterations | numerical (mixed precision) | `mpref.py`, `runs/mpref_*.txt`, `rho.py` |
| 13 | Near-miss map from an interior minimum, one invariant pinned (`scan.py`): defect decays towards W0 -> 0 (~ w^1.3, down to 3e-9, then round-off), towards a -> oo (~ a^-2, class (a) corner) and slowly towards \|H\|/\|S\| -> oo (symmetric limit); it does NOT decay towards the uniform field, towards a -> 0 (axis type: 3e-7..8e-7) or towards G0 -> 0 on a generic branch (plateau 2e-7) | numerical | `runs/scans.txt` |

## 2. What this says, and what it does not

- The first decisive instance of guide Question 5 stays OPEN.
- What the search is sensitive to: zero sets that are *robust*, i.e. generic inside some attracting stratum or
  invariant subspace. The three controls are of this kind: stage-9 jets (an underdetermined system), the rank-one
  family on W0 = 0, and M18's jets on G = 0, which are the generic solutions of the half-turn-invariant subsystem
  (itself not overdetermined at stage 10); the search drops onto that invariant subspace by itself. A hidden component
  of the stage-10 set on U of the kind M36 found at stage 9 on the axis (a structurally generic family over special
  second jets) would be of this kind. None is seen, also not on the umbilic stratum (item 10).
- What it is NOT sensitive to: an accidental zero. By the counts (84 conditions on 79 effective parameters) a zero on U
  without hidden structure is a 5-fold coincidence, isolated modulo junk at best; the walled objective has an estimated
  10^4..10^5 local minima (one repeat among 336), and an isolated planted zero is not found (item 9). So "no zero in
  902 starts" does not exclude isolated real stage-10 jets with strain on U. (Jets of an actual solution germ
  would form a family of dimension >= 3, the base point moving; the planted 3-plane of item 9, found once in 155
  starts, is a synthetic version of that.)
- The sampled region (converged minima of A3): a = 0.16..8, relative strain |S|/|grad u(0)| >= ~0.1, |H|/|S| =
  0.65..22, |W0|/|H|^3 = 0.03..2, |G0|/|H| = 0.2..1.5 (soft walls).
- All near misses found are of the kind X12 saw: next to the rank-one locus W0 = 0, where M21's ridge pivot (~ W0)
  makes about ten more singular values of the Jacobian tiny. In exact arithmetic the two examined are positive
  (item 12): no zero hides behind round-off there, and the valley does not end in a zero at W0 = 0.
- The reduced Jacobian is sloppy everywhere (singular values 10 .. 1e-5 without a gap at ordinary minima): absolute
  values of the defect mean little; the meaningful statements are "zero or not" and the controls.

## 3. Not done / open

1. More starts: `cluster/README.md` (jobs MS10a/b/u/w: 10^5..10^6 starts, numpy only). That is what would make
   item 8 meaningful for isolated zeros.
2. A certified statement (interval arithmetic) on any region: not attempted; the sloppy Jacobian makes boxes tiny.
3. The complex question (is the complex stage-10 set on U, strain != 0, empty off M18's quadric?): 19 runs only.
4. Axis-type points (a = 0) are outside this chart (M36's engine covers them). Stage 11 with pressure: not started.
5. The valley floors near W0 = 0 in exact arithmetic (order of vanishing, or positive limit) on more than one branch.

## 4. Files (swarm/M38/)

`theorem.md`, `result.md`, `NOTES.md`, `cluster/README.md`;
engine: `gen.py` (kernel coordinates, charts, exact Jacobian), `solve.py` (normalised residual, walls, pins, plain LM),
`vp.py` (variable projection, geodesic acceleration, planted zeros), `search.py` (multistart driver), `hop.py`;
checks: `v1_engine_check.py`, `v2_known_jets.py`, `t1_staged.py`, `t10_fd.py`, `t11_umb.py`, `t13_plant.py`;
analysis: `ana.py`, `ana2.py` (clusters), `ana_zero.py` (zeros: JetSys, parity, dimension, rho_11), `ana_zc.py`,
`rho.py` (M36's rho_L), `scan.py` + `scans.sh`, `t14_spec.py`, `t12_dbg.py`;
high precision: `refine10.py` (M36's refine adapted), `mpref.py` (mixed-precision LM);
data: `runs/` (chunks `*_w*_*.npz`: status, f, invariants, parameters P, 5-jets X5; logs `*.txt`).

Reproduce (repository root; each line a few minutes on two cores):

    swarm/sw run M38 swarm/M38/v1_engine_check.py 10
    swarm/sw run M38 swarm/M38/v2_known_jets.py
    swarm/sw run M38 swarm/M38/search.py --n 16 --seed 5 --proc 1 --Lq 9 --beta .75 --gamma .25 --sig .1 --amax 4 --hs 0 --amp 0 --out swarm/M38/runs/ctl9.npz
    swarm/sw run M38 swarm/M38/search.py --n 25 --seed 23 --proc 1 --beta 1 --gamma 0 --sig .1 --amax 4 --hs 0 --amp 0 --maxit 2000 --out swarm/M38/runs/c.npz   # G0 open: zeros on G0 = 0
    swarm/sw run M38 swarm/M38/ana_zero.py swarm/M38/runs/C3_w0_000.npz
    swarm/sw run M38 swarm/M38/search.py --n 40 --seed 13 --proc 2 --beta .75 --gamma .25 --sig .1 --amax 4 --hs 0 --amp 0 --maxit 2000 --out swarm/M38/runs/a.npz   # main search
    swarm/sw run M38 swarm/M38/ana2.py swarm/M38/runs/A3_w*.npz
    swarm/sw run M38 swarm/M38/mpref.py swarm/M38/runs/C3_w0_000.npz 16 --dps 30 --maxit 12           # control zero: 3 iterations
    swarm/sw run M38 swarm/M38/mpref.py swarm/M38/runs/A3_w1_001.npz 15 --dps 30 --maxit 12 --mpjac  # best near miss: positive
