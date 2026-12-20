STATUS 11:00 | now: final sync, then return | since last: appendix proof.md §5 (the four tests at zero pairing, B4.4b; Lemma 3 by a monotone function), lemma1_check.py (frame formulas of Lemma 1 at general A, exact), A3 paper proof; INBOX 10:54 read (M298 runs beside; its NOTES.md does not exist yet) | next: nothing running; a Lean lane should build scratch/M287.lean and start with Layer₀ and O0-O3

# M287 · Proposition A at nonzero pairing as the four tests of 34

Files: [proof.md](proof.md) (the step list, parts 1–4 of the brief), [result.md](result.md),
[inbox_test.md](inbox_test.md) (the referee's two ideas), [obs_identify.py](obs_identify.py) /
[.txt](obs_identify.txt), [obs_order_j.py](obs_order_j.py) / [.txt](obs_order_j.txt) (exact checks),
[audit.py](audit.py) / [audit.txt](audit.txt) (mechanical audit of the 63 high-mode files),
[lemma1_check.py](lemma1_check.py) / [.txt](lemma1_check.txt) (frame formulas, exact).

## Done (all internally checked; nothing independent, nothing built in Lean)

1. **34's `obs` is the right coefficient at nonzero pairing** (exact: obs_identify.py C1, C2, C5;
   obs_order_j.py). `obs = -J^2 I Δ det[q0..q3]` as a ring identity for every A; at a join of order
   j, `X^i obs = 0` on the join for i < 2j and
   `X^{2j} obs = C(2j,j) I^7 J^6 Δ^7 (3 G'^2 - 2 G G'' - (2 π' + π^2) G^2)`, prime = T/I, G = F',
   F = (X^j H)/J, π = pu/I. This is M181 (A1) with its π_0 term. `Rows.vanish` needs no change.
2. **Order j in the jet domain** (proof.md §2.2): ideals Z_n = {a : p(X^i a) = 0, i < n},
   coefficient Y_n = p∘X^n, lemmas O0–O3 by induction with `Point.comm`. Exact check on series in
   two variables with [X,T] ≠ 0 (obs_order_j.py, with a negative control).
3. **The slow factor reuses 34's `Row.advance`/`Row.wronskian` verbatim** (C9): multiply the entries
   s, w of the layer rows by W = b², use the derivation E = W·D and i/W. The bracket is the
   Schwarzian of F in the clock τ = ∫ b^-2 dI (C4, C8). New analytic input: `Ratio.no_pos`
   (a ratio of traces cannot have a positive tracked derivative).
4. **First factor**: `Cyclic.formula`/`degenerate` are ring-level for every A; on an isodynamic join
   the shear is 2ℓ(1+η)²t and `turns` finishes. Frame formulas of Lemma 1 at general A (G1–G3) and
   the shear: exact check [lemma1_check.py](lemma1_check.py) / [.txt](lemma1_check.txt).
5. **Setting** (proof.md §1): structure `IsoJoin`; keep/drop/replace table against `Join` and
   `ZeroJoinSetting`. Two inputs that B4.4c lacks: the orbit of the action in the chart of the join
   (`IsFamilyTranslation.orbit t₀`), and a(t₀) ≠ 0 (regular join, M181 §1).
6. **Audit** (proof.md §3, audit.txt): 33 of 63 files (4,148 lines) do not import `ZeroJoinHighJoin`
   and never mention the setting; readers of zero pairing and of strength variation are listed.
   Reading and search, not a build.
7. **Cost** (proof.md §4): about 800–1,300 new Lean lines for order one, 250–400 more for all finite
   orders, 250–400 for the assembly. Estimates.
8. **Inbox test** (inbox_test.md, heuristic): neither idea is cheaper. The two-point elimination
   treats r_h = A·Xh as small; corrected, it has three unknown constants and is nondegenerate iff
   the same Schwarzian bracket is nonzero. The bad-arc idea has a gap Λ^-2/3 ≪ d ≪ Λ^-1/2 between
   free propagation and the six-row inverse.
9. **Appendix, zero pairing (B4.4b)** (proof.md §5; by hand, F6 exact): `J`, `Δ`, `quad` of 34 hold
   verbatim on an isodynamic join; `obs` needs `constants` (verbatim), c = 0, Lemma 2 at order one
   and Lemma 3, for which there is a monotone-function proof (no area integral). 200–300 lines.

## Points found while writing that a successor should know

- `Analytic x` in 34 says only that some trace represents x at the base point. Lemma 2 needs a
  statement on all of S, so the tower (G5) must be stated for explicit functions, and the real
  pressure is not rotation invariant on U (T4′ in proof.md handles it through `prT`).
- A2 (a(t₀) ≠ 0) must not use `turns`: its proof uses paths, which use A2. Lagrange multipliers.
- A3 (order transfer from `HasFluxStrengthJet` to X-derivatives of |B|² along the reference
  normal) has a paper proof in proof.md §1.3 (triangular induction); no Lean design.

## Dead ends and limits

- **No Lean.** `swarm/sw lean-pressure M287 lake lean scratch/M287.lean` exits 127 (`lake` not
  found; the toolchain is outside what this sandbox shows). Not worked around. The scratch file
  with `#check`s of the reused statements and drafts of ring lemmas in M181's form is
  `lean-pressure/scratch/M287.lean` (untracked; copy: [scratch_M287.lean.txt](scratch_M287.lean.txt),
  failed output: [scratch_M287.out.txt](scratch_M287.out.txt)). The drafts with the π terms are
  superseded by proof.md §2.6 Step 1.
- **Denied calls.** (i) My `rm` of that scratch file was denied; not retried, the file stays.
  (ii) Later one compound shell command (time, inbox, a search) and the first write of proof.md
  were denied while my shell's working directory had drifted to `lean-pressure/QS/Proofs`. I read
  the inbox and searched with the dedicated tools instead, returned to the repository root, and
  wrote proof.md there (same file, in this lane's directory). I changed no file outside
  `swarm/M287/` except the scratch file above, which I created.
- Line numbers in proof.md were checked against the source by search for the declarations I cite;
  those of the non-High files in §1.3/§3.3 come from one search and were not rechecked.
- `_timing_probe.py` is a throwaway timer for obs_order_j.py.

## Next steps (for a Lean lane)

1. Build `scratch/M287.lean`; fix names.
2. `Layer₀`, `Good.advance`, `obstruction₀` (ring-level, needs nothing else): proof.md §2.6 Step 1.
3. O0–O3 (ring-level): §2.2.
4. Split `Join` into `Join₀` + extensions; P1–P10.
5. G1–G4, then tests J, Δ, quad; then G5 (order one first), G6, test obs.
