# M137 result: X75's (R5) inputs (A), (B) and the optional (C) recomputed

**(A), (B) and (C) are complete: exact over Q, internally checked, with this lane's own engine (no X73/X75 code).
No disagreement with X73 or X75 was found; the faces only sharpen their tables.** Shared with X73/X75: the rows
(X64's C3, X73's `res_L45.json` levels 4-5, already confirmed by two referees) and the X75 referee's symmetric
Frenet section. Not refereed; "independent" is for a referee to say.

## Results

| item | statement | evidence | files |
|---|---|---|---|
| (A) pole part of X73's table [58f63063] | alternatives 1-3 at every place over k = ∞, with the listed (T, S, ω_F) rows, 2ℓ_FG + ω_Fω_G = 0, m_FGG = −ℓ_GGω_F; sharper: alt 3 has 0 < q < 1/2 excluded (S = 0 only for q ≤ 0 or z ≡ 0) | exact, internally checked | [`a_proof.md`](a_proof.md), `a_fam.py`, `a_<family>.txt` (13 families) |
| (B) X75's h_F = 0 classification | h_FF = h_FFF = h_FFFF = 0; r ∈ {1/4 (q = 1/2 only), 1/2, 1}; r = 1/2: X = L/2, ω_F = 4, iτ → 0; r = 1: q = −1, Z = V; ℓ_FF, m_FFF, m_FFG as stated; parametric in (r, q) with strata X = 0, L = 0, V = 0 and z ≡ 0. Sharper: r = 1 with V = 0 or z ≡ 0 excluded, r = 1/2 with V ≠ 0 excluded | exact, internally checked | [`b_proof.md`](b_proof.md), `b_cert.py` → `b_cert.txt`, `b_zero.py` → `b_zero.txt` |
| (C) X73's zeros of k | A = lim kx, B = lim kℓ finite, (A² − 1)((B − A)² − 1) = 0; faces / H have X73's lex basis exactly | exact, internally checked | [`c_proof.md`](c_proof.md), `c_fam.py`, `c_<family>.txt` (20 families + 4 stage-2 runs) |

The optional parts of (A) are done too: X73's h_FF formula, the h_FFF count (at most six values) and the real
elliptic corollary coefficients −8h_Fℓ_FG and −8[81h_Fℓ_FG + 23(h_Fω_F + h_FF)ω_G]/81 agree exactly
(`a_coroll.py` → `a_coroll.txt`).
The (B) corner r = 1/4, q = 1/2 is not decided here (excluded elsewhere, ACCEPTED, as the brief says); its faces
are printed in `b_cert.txt` and give h_FF = h_FFF = h_FFFF = 0 there as well.

## Method in one paragraph

On the normalization every function is a Puiseux series; exponents are ring symbols, Euler derivatives of the
normalized leading functions ("corrections") are symbols tending to 0, and functions whose derivative an equation
fixes (x through the slope equation, β through the Riccati equation) get no correction symbols. A row is a sum of
groups whose order is affine in the exponents; at an exact place the sum of the top groups at the limits (the face)
must vanish, read at corrections 0, which is valid whatever the corrections do. `cells.py` computes the exact
common refinement of the top-group subdivisions (unbounded cells through homogeneous coordinates) and every open
cell, open edge and vertex is decided by lex Gröbner bases over Q with nonzero guards, rational roots of the
eliminant in the exponents and membership tests (exponents are rational, so every Puiseux denominator is covered).
Constants fixed by a face (h's, ℓ_FF, m_FFF in (B); ω_G = 0 in (C)) are substituted exactly in the ring before the
next stage.

## Structure (swarm/M137/)

- `engine.py`: flint ring, Frenet jets, rows C3, W11, W12, W21, H03, H04 (P = W12 + W21, N = W12 − W21), groups.
- `cells.py`: exact tropical refinement and strata. `b_cert.py`: `decide`, `presolve`, (B) stage 1 and 2.
  `bspec.py`: (B) family. `b_zero.py`: z ≡ 0 for (B).
- `slice2d.py`: generic two-exponent family runner (used for (A) and (C)). `a_fam.py`, `c_fam.py`: the families.
- `run_all.sh`: regenerates every transcript (a few minutes, four cores, well under 3 GB).
- Exploration only: `strata.py`, `b_cells.py`, `b_strata.py` (+ `b_strata_stage*.txt`), `t_eval.py`.

## Failures, unfinished runs, cluster

None open. No run was stopped by a limit. No cluster request.

## Ideas

- A referee could check the three proofs by rerunning `run_all.sh` (minutes) and reading the face tables; an
  independent check would need a different engine or a different section (e.g. Bishop rows directly).
- The family runner is parametric in two exponents and any number of constant stages; it could carry X75's next
  step (e.g. families with logarithmic terms, if needed) at little cost: about 1-2 h of lane time per new family set.
