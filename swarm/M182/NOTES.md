STATUS 13:31 | now: T2/T3 runs (QHb5, HSX, LS54) + resolution rechecks queued | since last: survey done — score's domain excludes all 3 fresh QA (non-simple wells from percent-level ripple at small |w|; NCSX also fails the calculator's dominance check); on QH (HSX, QHb5, LS54) Dlin/Db 0.98–1.003; base direct grid under-resolves high-ν ripple (recorded before T2/T3 outputs) | next: analyze T2/T3, write result.md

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
