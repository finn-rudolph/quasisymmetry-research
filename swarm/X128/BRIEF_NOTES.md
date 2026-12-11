# X128 brief notes (brief writer, Claude Opus 5.5, 10 Dec 2026)

**Closest earlier work.**
- **X116** (`result.md`, `REVIEW.md`: ACCEPTED). It proved cell (ii) on germs by lower-bound Euler-jet faces: 16
  exclusions in three charts, a certificate format and a checker. **X122** formalized it (`GermCell*.lean`,
  `LaurentBoundary.lean`). X116 REVIEW §5 item 2 and §10 item 2 propose this lane.
- **M158** (`result.md`; ACCEPTED, the third entry of [58f63063]) has the whole fan at curve places. It uses raw rows,
  161 cells and quadrupole charts, and it is a program, not a certificate. **M158's referee** built an independent
  two-chart fan (`swarm/M158/review/`).
- **The X116 brief writer** ran that fan on frozen rows (`swarm/X116/brief/runs/`), with R₁ and R₂ unpolarized.
- **M176** (`result.md` §0 item 4) asked for germ forms of the curve leaves, and noted that `PlaceCurve` is the
  κ = ℂ case of the formal leaf.

**What is new.** The whole pole fan, with x polar and ℓ bounded or polar, proved on germs against the frozen
statement. It has exact certificates for every decision and for exhaustiveness. No Lean format holds M158's fan
today: D1 stores only the closings, and kind 12 is a design.

**First test** (cores 12-15, about 4 min of computation in all; `swarm/X128/brief/first_test.sh`):
1. **Statement, kernel-checked.** `brief/germ_bridge.lean` states a draft germ form `QS.GermPoleCells`: the hypotheses
   of `GermCellII` and the conclusion of `CurvePoleCells` with `val := ord ψ`. It proves
   `GermPoleCells.{0} → CurvePoleCells` from `PlaceInduced.proof` and `PlaceCurve.proof`, with K = ℂ,
   ψ = φ ∘ toFF I and V = φ(δp).
   - Compiled in 13 s on `propext`, `Classical.choice` and `Quot.sound` (`brief/germ_bridge.txt`).
   - **Answer to the user's question:** a germ-form proof yields the frozen `CurvePoleCells` as stated, by about 40
     lines of Lean. No statement change is needed. The bridge goes through `PlaceCurve`, not `PlaceLeaf`.
2. **Rows, exact.**
   - X88's raw W₁₂ and W₂₁ equal the frozen `rows_jet` R1_W12 and R2_W21 term by term.
   - raw W₁₁ = 32cd·(Dη − D_e) + β·C₃, with β = −2(c − d − 64c²dt + 64cd²t + 20δcdt²)/t. This is an identity in
     the jet alphabet, checked exactly.

   So M158's referee's rows (S, C₃, raw W₁₁, P± = W₁₂ ± tW₂₁) are explicit elements of the ideal of the frozen
   field residuals and J k. His published runs give exactly the frozen cells (chart A: 10 survivors).
3. **Fan with frozen rows** (S, C₃, Dη − D_e, R₁ ± tR₂), using the referee's enumerator and decisions; this is
   CLAIM evidence, certified only by sample points.
   - Chart A, z ≡ 0 and x ≡ 0: every survivor lies in a frozen cell, and E₁ gives exactly the frozen residues. These
     are X² = h_F with (L − X)(L − 2X)² = 0; the wall's (3L − 4X)(L − 2X) and (L² − 4h_F)(Z² − 4); L² + 1, and
     X = 2h_F L at m = −1; (9X² + 1)(583X² − 5); and 57904X² + 3711 with 14476Z² + 119795.
   - Chart M4: of 59 survivors, 42 have Lin top {c, d} (γ = ε > 0 at the sample point) and go to chart A. 15 others
     are leaves.
   - **Two type-(iii) pieces survive** with one quadrupole of order below 1: E₁ gives L = −2X and 77D² + 2 = 0, not a
     frozen residue. Raw W₁₁ excludes them (the referee's run); D(C₃) does not.
   - With R₁ and R₂ unpolarized, three more pieces survive in chart A: ℓ → 0 at the wall, 0 < w < 1, and
     m = λ ∈ (0, 1).
   - So the cover depends on using the right combinations of rows.

**Likely failure point.**
1. **Exhaustiveness and size.** This is three exponents and quadrupole charts, against X116's two exponents. Chart
   A alone had 49 + 52 + 38 + 27 + 24 cell decisions per stage, and M4 about 105 + 84 + 69 + 63 + 67. Lower bounds
   should shrink this, but the frozen conclusion needs exact sub-orders at the wall and in (ii), and there polar
   sub-fans come back.
2. **Row combinations in lower-bound form.** The lane must find which combinations decide each cell; the first test
   names candidates, measured in log-jet form.
3. **For the later Lean lane: the row-vanishing data.** R₁ ± tR₂ has about 1700-2300 groups in chart A, with
   jets r₅, s₅, so θ-jets up to about order 5. X116 REVIEW §8 item 6 already called G the risk at order 3.

The mathematics carries little risk: four engines agree at curve places, and the germ setting is X116's.

**Recommendation: launch.**
- It is the only route in sight to data for `CurvePoleCells`, the last `TCurve` input with no Lean-format
  certificate. The plan's "M158 fan with stored certificates" has no stored fan.
- It also gives the second kind-12 instance, which tests whether a generic fan checker pays off.

What the brief changed against the problem as given:
- The answer on the statement is settled by a kernel-checked bridge, so the lane spends no time on it.
- The bridge goes through `PlaceCurve` (proved, K = ℂ), not `PlaceLeaf`.
- The brief requires every row to be an explicit element of the frozen ideal, with its identity certified. The
  first test shows that the frozen rows taken singly do not suffice in M158's referee setting.

**For the orchestrator.**
- `lean/scratch/X128.lean` holds the bridge. It is untracked and can be deleted; the copy is in `brief/`.
- If the lane succeeds, the Lean lane can put `GermPoleCells` as a public lemma in `QS/Proofs/CurvePoleCells.lean`,
  with the bridge as its last step. No new frozen statement is needed.
- X126 (running) proves `TCurveOfLeaves`, which consumes `CurvePoleCells.proof`; nothing there conflicts.
