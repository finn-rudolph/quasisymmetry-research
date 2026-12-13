STATUS 15:04 | DONE | since last: all rechecks confirm decisions; post hoc E2 (wide-band score removes pitch loss) and E1 (sign-flip pools: coherence transfers on LS54 +0.99, anti-correlated on QHb5 −0.41); result.md final | next: none (see result.md §6 for follow-ups)

# M182 · independent validation of X166's response score

Started 12:54 EST, finish by 16:54. Brief `BRIEF.md`, note `BRIEF_NOTES.md`, inbox read 12:57 (orchestrator staged
public inputs in `scratch/public/`, not in git; sha256 + pinned URLs in `scratch/public/inputs.txt`).

## Log

- 12:55 Network blocked in sandbox; orchestrator supplied 11 public files (INBOX 12:57).
- 13:12 Metadata only (no outcomes): li383 boozmn nfp3 ns49 sym; LSP §5.3 boozmn nfp3 asym; QA_asym boozmn nfp3 asym
  iota −0.13…−0.33; precise QA boozmn nfp2 (LP ancestry); wout: QH β5% nfp4 iota≈−1.1, HSX nfp4 iota≈1.03–1.10,
  NCSX nfp3, LS19 B2 A80 nfp4, three LP2021.
- 13:03 `PROTOCOL.md` committed (2888338, 13:03:59), frozen copy of metric.py at 71e6ad3 in `frozen/` (sha256
  70cd50b8…). Header times in PROTOCOL.md were wrong estimates; see `PROTOCOL_CHANGES.md`.
- 13:06 `data.py`: boozmn reader; own VMEC→Boozer transform. Roundtrip |B| ≤2e-6 rel RMS on all wout used. Boozer
  Jacobian identity √g_B=(G+ιI)/B²: 3e-5 (LP QA lowres), 2e-5 (LS54), 2e-4 (QHb5), 1e-3–7e-3 (NCSX wout), 2e-3–1e-2
  (HSX). Angles are straight-field-line by construction, so the residual is the input's own consistency (radial
  differences in VMEC's √g, low mpol for HSX); HSX drift values carry ~1% equilibrium-level uncertainty.
  NCSX wout and li383 boozmn are different runs (iota differs) → transform check (ii) not applicable.
- 13:08 `direct.py`/`direct.c` validated on X166's synthetic example: D_b/(εD_lin)=0.999616, 0.999951, 0.999994
  for ε=1, 1/8, 1/64 (O(ε) deviation, as expected for a first variation); P_b=0.140787 vs frozen 0.1407865;
  FFT action derivative agrees 1e-9 (refined). Exact QS gives 0. (`test_direct.py`)
- 13:10 Speed: power recurrences instead of sincos, same values to 1e-12, 2.6 s per NCSX surface (3478 waves).
- 13:12 LSP53 has only 3 surfaces → no distinct held-out radii (PROTOCOL_CHANGES 1). NCSX s=0.8 and s=0.18:
  non-simple wells in the design band → excluded there.
- 13:19 Survey (T0/T1 data) `survey.json`, log `scratch/survey.log`, table via `analyze.py`. All NCSX, LSP53, QAasym
  surfaces non-simple in the design band (e.g. QAasym s=.5: 121/1024 orbits; LSP53 s=.05: all). Cause (`test_eps.py`
  diagnostics): toroidal ripple b_{0,3k} ~ 1e-3–5e-3 against well depth ~5e-2, frequency k/w ≈ 10–190 per radian of
  t at |w| ≈ 0.2–0.5 → 40–120 extrema per 3π of line. NCSX s ≥ 0.39 also refused by the frozen calculator
  (first-harmonic dominance). HSX simple at s = .20, .36, .50, .64 (and .80 on base grid), non-simple at .10, .94.
  QHb5, LPQA (ancestry), LS54 simple everywhere, guards pass.
- 13:24 ε-test on QAasym s=.5 converged to D_b/(εD_lin)=1.217 → traced to MY base grid (16 q, 48 τ nodes) under-
  resolving |ν| up to ~90; with (64, 256) it matches frozen to 3e-4 (`res_QAasym.txt`). The frozen calculator is
  converged at its defaults. Convergence on actual fields `conv.txt`: QHb5 base error 2e-4; HSX 0.4–1%.
  Recorded in PROTOCOL_CHANGES (13:28) before reading T2/T3 output.
- 13:29 T3 QHb5, HSX (`t3_*.json`, `scratch/t3_*.log`). QHb5: score step best in-sample (ρ=.5: 0.440 vs Q1 0.513 of
  start) but not on held-out radii (0.569 vs Q1 0.552); per surface (`perseg.py`, post hoc) it wins at interior
  held-out s=.10,.35,.65 and loses at s=.95 (extrapolation beyond training .8: 0.754 vs 0.639) and on excluded
  pitches. HSX: primary undefined (held-out .10,.94 non-simple); secondary S on .36,.64: score step 0.46 vs Q1
  0.62 (ρ=.5).
- 13:32 Boozer transform truncation (40,24)→(56,32): ≤2e-5 relative on D_b, D_lin, Q1, E (`booz_res.txt`).
  Cost per surface: frozen build 0.3–0.4 s, frozen eval 0.2–0.4 ms, Q1+E 2–3 ms, direct ~1 s (base grid).
- 13:33 T2 QHb5 (4 pools): score regret median 0 in-sample, but primary held-out median 4.45% vs Q1 0.00%, E 0.95%
  (better 1, tie 1, worse 2 against better of Q1/E). Spearman (post hoc) on held-out: 0.93/0.92/0.90.
- 13:55 T2 HSX: every criterion undefined (random candidates at ρ=.5 non-simple on some surface); secondary S keeps
  one training-only pool. LS54 runs failed (missing seed index; fixed, PROTOCOL table order → index 5), relaunched.
- T0 final (18 applicable fresh items, HSX 4, QHb5 7, LS54 7): D_lin/D_b 0.983–1.0025 → pass. T1: score 153/153
  pairs vs Q1 148, E 149, Q1/|w| 146, E/|w| 149, S_half 150 → score better (narrow; mostly within-config radial pairs).
- 14:14 LS54 T3: score step wins held-out at both ρ (0.731 vs E 0.751; 0.477 vs 0.505), worse on excluded pitches.
  T3 tally (primary): 2/4 → fail. Secondary S adds HSX 2 wins (4/6). LS54 T2: all metrics pick the same candidate
  in all 4 pools. T2 overall (8 pools): fail.
- 14:16 Refined recheck QHb5: T3 and T2 pool-0 decisions unchanged (max rel change 1e-4).
- 14:17 Post hoc `domain.py`: χ=(E/|w|)/depth ≤ 0.183 on all simple, ≥ 0.187 on all non-simple surfaces (45);
  Q1/depth overlaps. Launched post hoc `explore.py`: E2 (wide-band score step, T3 subspace) and E1 (sign-flip pools,
  Q1 exactly constant → isolates the coherence claim).
- 13:57 INBOX: workstation slept 16 min; finish moved to 17:10.
- 14:20 E2: wide-band score step keeps in-sample gain, removes excluded-pitch loss (QHb5 ρ=.5 excl 0.554 vs 0.685);
  QHb5 held-out design = Q1 (0.552); LS54 still beats baselines.
- 14:57 E1 final: QHb5 held-out Spearman score −0.41 (regret 11.1% vs random 12.3%); LS54 +0.99 (0.00% vs 2.20%).
- 15:03 Rechecks done: refined (QHb5 1e-4, LS54 1e-6, HSX 0.55%) and HSX conv (0.44%): no decision changes.
  Evidence: `analysis.txt` (full tables), `perseg.txt`, `domain.txt`, `conv.txt`, `res_QAasym.txt`, `booz_res.txt`.
- Note: two background chains both ran `recheck.py LS54 refined` (resumable JSON); final file has all 9 T3 fields
  and the pool-0 picks; values agree with base to 1e-6, so a lost duplicate entry could not change anything.

## Derivation of the direct quantity (own, for independence)

Along a line labelled by $u$ (toroidal phase at $t=0$), $\phi=u+t/w$, $\theta=t+N\phi+\chi_0$, Jacobian of
$(t,u)\to(\theta,\phi)$ is 1 and $(t,u)\in[-\pi,\pi)\times[0,2\pi)$ covers the torus once. With
$J=\int z/B\,dt$, $T=\int dt/(Bz)$, $z=\sqrt{1-B/y}$: the line-length factor $(G+\iota I)/B\,d\phi$ cancels between
$J$ and $\tau_b$, so $\dot\psi\,e/(mv^2)=\partial_\alpha J/T$ with $\alpha=\chi_0-wu$. Volume weight $\propto B^{-2}$
in Boozer angles and isotropic pitch give the density $dt\,du\,dy/(8\pi^2\overline{v^2}Bzy^2)$. Hence
$P_b=(4\pi\overline{v^2})^{-1}\int\langle T\rangle_u dy/y^2$ and
$D_b^2=(4\pi w^2\overline{v^2})^{-1}\int\langle(\partial_uJ)^2/T\rangle_u dy/y^2$, matching response (5). The value is
invariant under scaling $B$ and independent of $G,I$, so it is the same with finite beta.
Two-term residual in Boozer coordinates (own check): $(\iota-N)(B\times\nabla\psi\cdot\nabla B)-(G+NI)B\cdot\nabla B
=-B^2(N\partial_\theta+\partial_\phi)B$, so the LP $f_C\propto B^{-1}(N\partial_\theta+\partial_\phi)B$.
