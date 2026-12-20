STATUS 11:55 | now: finished; result.md final (v5) | since last: V harmonics n=4,5,6 (first-order solutions exist, obstructed at order two); case (d) and scope remark; wording fixes; all cited files present | next: none (lane returns)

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

10. **Truncation check of the two-row family — numerical.** `HB_M=24 ... tworow_hb.py` (same arguments) →
    `tworow_hb_M24.txt`: period and P equal to the M=16 values to 12 digits at all nine amplitudes. `tworow_hb.py`
    now also prints the scalar test <4G/F^2>-1 (6.7e-5 to 0.163).
11. **R20 in the chart omega=(z+i)/F — exact.** `chart.py` → `chart.txt`. Constants enter through
    -2P, I(4-2|Om'|^2/m), -2 I^2 Im(conj(om) Om')/m, -2 j Re(conj(om) Om')/m, -e(2 Re(conj(om)^2 Om')+|om|^2)/m,
    m=K/F^2, Om=om+l. Constant-free part: 61 terms times |om|^6, no closed form found.
12. **Second definite sample — exact reduction + 40/80 digits.** `D_FIRST=swarm/M296/scratch/d_first_s2.pkl ...
    def_lin2.py 3/2 1 1/5 1/4 -1/3` → `def_lin2_s2.txt`; `D_FIRST=... second.py D` → `second_s2.txt`. Four roots
    N=1.3868, 1.6214, 2.7471, 10.918, all rank 3. `second.py` now prints a scale-invariant defect; step check
    `SECOND_HEXP=9` → `second_step.txt` (same defects to 8 digits). The largest root is weakly obstructed in both
    samples (defect 2e-3), unexplained. scratch/d_first_s1.pkl is the first sample's pickle (K0=4).

13. **Case (d) of the proposition — CLAIM, proof in result §1.2.** A linear equation sum a_k D^k Psi = rows + E
    (E vanishing to second order) forces dPsi(j delta)=0 unless its characteristic polynomial vanishes at i*omega.
    `gop.py` → `gop.txt` (exact): in the brief's form of R20 the operator on G at the even circle is
    4/3 (D^2 - 1/8); its sources have a nonzero first harmonic.

14. **V harmonics n=4,5,6 — exact reduction + 40/80 digits.** `SIX_NS=4,5,6 V_FIRST=swarm/M296/scratch/v_first_n456.pkl
    ... sixrow_lin.py` → `sixrow_lin_n456.txt`; `V_FIRST=... second.py V` → `second_n456.txt`. First-order solutions
    with H40>0 exist and are obstructed at order two (defects 0.22, 0.21, 0.21).

## Dead ends

- Shooting for the two-row orbit beyond K(0)=2.008: diverges (strong instability, fsolve ier=5). Harmonic balance
  with a hand-written Newton (central-difference Jacobian, step 1e-6) works; scipy `fsolve` stalls on it.
- Spectral derivative checks on shooting output are useless at 1e-9 closure (round-off amplified by k^3).
- The chart omega does not close R20 on |Om'|^2=4G/F^2 (61-term constant-free part).
- Looking for a slick identity by regrouping R20 in F,G or in the F-adapted frame: nothing closes; the
  proposition explains why (first-order solutions vary F and G).

## Next steps

- Fixed-constant zero-mode quadratic forms (result §1.4 scope, §8.1).
- Definite second-order continuation at elliptical circles (result §8.2).

## Commands

All runs: `swarm/sw run M296 swarm/M296/<script>.py [args]` from the repository root; each finishes in under 2 min.
Environment switches: `HB_M` (tworow_hb.py, harmonics), `SIX_NS` and `V_FIRST` (sixrow_lin.py, harmonics and pickle),
`D_FIRST` (def_lin2.py, pickle), `V_FIRST`, `D_FIRST`, `SECOND_HEXP` (second.py, input pickles and step exponent).
Pickles live in `swarm/M296/scratch/` and are regenerated by the scripts (`gen_rows.py` first for `chart.py`).
