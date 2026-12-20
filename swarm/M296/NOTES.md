STATUS 11:40 | now: result.md v2 synced; checking the scalar test <4G/F^2> >= 1 against the two-row family and looking at what else the chart (xi,eta) gives | since last: maximum-principle case (c) proved; scalar identity 4G/F^2=(1+D xi)^2+(D eta)^2; second-harmonic obstruction confirmed in V (n=2,3) and found in the definite case (4 roots); generic linear rigidity without periodicity (gcd of minors = 1, exact at two samples) | next: rows in the chart (xi,eta); final wrap-up by 14:30

(Clock note: my first status line said 12:46 by a wrong estimate; the true time then was about 11:05. Use `date`.)

# M296 notes

Start 10:52 EST, deadline 14:51 EST (2026-12-20). Results and evidence: [result.md](result.md).

## Done (each: result, evidence level, file)

1. **Rows.** `gen_rows.py` (six V rows from X312 `metric.rankone("V")`, 2 s), `red_rows.py` (X157 reduced Q,C,M,N),
   `def_rows.py` (six definite rows from X312 `metricd`; only Q2 equals X151's raw row, so the definite work uses
   X151 `speed.raw(4)` rows directly).
2. **Constant-state submersion, V — exact.** `zeromode.py` → `zeromode.txt`. Jacobian in
   (P,A1,H40,H23,H32,H50), rows 20,32,30,43,42,40, lower triangular, diagonal (-2,1/2,12K0,2K0,6K0,20K0).
   `zeromode.py` also pickles the period mean of the second variation of every row (scratch/zeromode.pkl, key
   `mean2`), not yet used.
3. **Proposition (result §1.2) — CLAIM, proof written.** No sign/monotone identity positive at second order, no
   transport identity for DF, DG, D^2(KX), wherever six-row first-order periodic solutions exist.
4. **Six-row first-order V harmonics re-derived — exact reduction + 40 digits.** `sixrow_lin.py` →
   `sixrow_lin.txt`. Matches X312 vcircle §2 (kernel, Z). n=2: e=-0.676405, n=3: e=-7.885292.
5. **Two-row periodic family — numerical 1e-9, two methods.** `tworow_hb.py` → `tworow_hb.txt` (harmonic balance,
   usage `tworow_hb.py e N H04 P1 a1...`, here `-3 4 0 0 0.004 ... 0.2`), `tworow.py` → `tworow.txt` (shooting,
   `-3 4 0.002`). R30 fails on it for every H40.
6. **Definite case — exact reduction + 40 digits.** `def_lin.py` → `def_lin.txt` (constant states, generic rank 6),
   `def_lin2.py` → `def_lin2.txt` (first-order six-row solutions at K0=4, n=1; four frequencies), `def_rank.py` →
   `def_rank.txt` (rank 6 at that base, c03 excluded).
7. **Structure — exact.** `frames.py` → `frames.txt`; `rawcols.py` → `rawcols.txt` (R20 = c0 + Df - (2p+X) f).
   Scalar test: xi=z/F, eta=1/F, 4G/F^2=(1+D xi)^2+(D eta)^2, so <4G/F^2> >= 1 on a period, equality iff rigid.
8. **Second harmonic — 80 digits.** `second.py [V|D]` → `second.txt`; needs scratch/v_first.pkl and d_first.pkl,
   written by `sixrow_lin.py` and `def_lin2.py`. Rank 3 everywhere: obstructed at order two (V n=2,3; definite 4 roots).
9. **Generic linear rigidity — exact at two samples.** `symbol_rank.py` → `symbol_rank.txt`: gcd of the 2x2 minors
   of the linearised six rows is 1.

## Dead ends

- Shooting for the two-row orbit beyond K(0)=2.008: diverges (strong instability, fsolve ier=5). Harmonic balance
  with a hand-written Newton (central-difference Jacobian, step 1e-6) works; scipy `fsolve` stalls on it.
- Spectral derivative checks on shooting output are useless at 1e-9 closure (round-off amplified by k^3).
- Looking for a slick identity by regrouping R20 in F,G or in the F-adapted frame: nothing closes; the
  proposition explains why (first-order solutions vary F and G).

## Next steps

- Fixed-constant zero-mode quadratic forms (result §1.4 scope, §8.1).
- Definite second-order continuation at elliptical circles (result §8.2).

## Commands

All runs: `swarm/sw run M296 swarm/M296/<script>.py [args]` from the repository root; each finishes in under 2 min.
