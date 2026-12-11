# X128: the pole fan of the curve classification on formal germs, a proof of `QS.CurvePoleCells`

Round 20's aim: prove `QS.N` in Lean (`rounds/R20/aim.md`). `QS.CurvePoleCells` is on `QS.N`'s tree:
`TCurveOfLeaves : CurvePoleCells → CurveNoPoleI → CurveNoPoleII → CurveNoPoleIII → TCurve`, and `TCurve` feeds
`TStar4`. Its `.proof` is `sorry` (`lean/QS/Proofs/CurvePoleCells.lean`). It is the one input of `TCurve` that has
no certificate in a Lean format. M158's fan proves it at curve places, but the fan is "a checked program, not a
certificate" (`swarm/M158/result.md` §0 item 4, §8).

This is a research lane: no Lean files. Its result is a written proof with certificates and a checker. A later Lean
proof lane formalizes it against the frozen statement, as X122 did for X116's `GermCellII`.

## The problem

**Target.** The frozen `QS.CurvePoleCells`, `lean/QS/Statements/CurvePoleCells.lean` (register row in
`lean/STATEMENTS.md`, frozen 9 Dec, sha256 732df071…). The target is fixed. If you find a mismatch, report it at once
in the status line (`STATUS HH:MM | MISMATCH: ...`) and in `result.md`, and do not repair it. A mismatch is any of:
- a hypothesis the proof needs and the statement lacks;
- a conclusion that fails;
- a Lean definition that does not say what the mathematics says.

**What to prove: the germ form.** Objects: `lean/QS/Defs/IsGerm.lean`, `lean/QS/Defs/Places.lean`,
`lean/QS/Defs/TStarSystem.lean`.
- Fix complex constants k with δ·h_F ≠ 0, and an algebraically closed field K ⊇ ℂ.
- A germ is a ℂ-algebra map ψ : ChartRing → K((τ)) with V ∈ K((τ)) such that:
  - ψ kills `J k`, the differential ideal of the frozen rows R₀..R₃;
  - ψ(D f) = V·dψ(f)/dτ for all f;
  - V ≠ 0 and ord ψ(t) > 0.
- Write ord f for the τ-order of ψ(f), and n = ord t. Pole orders below are in units of n/2. X, L, Z are the leading
  coefficients of x = a + δt/2, ℓ = −Dt/t and z = 2(c − d) + δt/2.

**Claim.** One of the four cells of `CurvePoleCells` holds, with `val` replaced by ord:
- **(i) bounded spin:** x² − h_F → 0, ℓ − x → 0 or ℓ − 2x → 0, and z is bounded.
- **(i) the wall:** x and ℓ are units, z has a pole of order 1, and either L = 2X, or L = 4X/3 with Z² = 4
  (i.e. tz² → 4).
- **(ii):**
  - ℓ has a pole of order 1 with L² = −1;
  - z is a unit, vanishes to order above 1, or is ≡ 0;
  - x is a unit, or vanishes to order exactly 1 with X = 2h_F·L.
- **(iii):** x has a pole of order 1 with L = −2X, and either:
  - z is bounded and (9X² + 1)(583X² − 5) = 0; or
  - z has a pole of order 1, 57904X² + 3711 = 0 and 14476Z² + 119795 = 0.

The exact Lean form is the draft `QS.GermPoleCells` in `swarm/X128/brief/germ_bridge.lean`. Its hypotheses are those
of `GermCellII`, and its conclusion is `CurvePoleCells`' with `val := fun f => (ψ f).orderTop`.

**Why the germ form suffices (brief writer's first test, kernel-checked).** In the same file,
`curvePoleCells_of_germ : GermPoleCells.{0} → CurvePoleCells` compiles on the three standard axioms. The proof takes
the induced derivation δ of `PlaceInduced.proof` and the embedding φ of the function field into ℂ((X)) of
`PlaceCurve.proof`, and sets K = ℂ, ψ = φ ∘ toFF I, V = φ(δp). Both inputs are proved and have no `sorry`.
- So a proof of the germ form yields the frozen statement as stated, and no statement change is needed.
- `PlaceLeaf` is not needed for curves: `PlaceCurve` is its case κ = ℂ.
- The germ form is stronger than the frozen statement, since it covers every formal germ over every K. The fan
  arguments are formal, so the two should agree.
- If a cell survives every row you can bring and it holds a formal germ, the germ form is false. Report this: the
  frozen statement may still hold at places.

## What is known

- **At curve places the classification is ACCEPTED** ([58f63063], third evidence entry). It is M158's fan:
  - rows: slope, C₃, W₁₁, W₃₀, W₃₁;
  - 161 cells in chart (x, ℓ, z), plus quadrupole charts for 7 cancellation cells;
  - `swarm/M158/result.md` §§1-3; the table of survivors and their E₁ is in §2.

  M158's referee rebuilt the fan independently (`swarm/M158/REVIEW.md`, "My independent fan"; code in
  `swarm/M158/review/`):
  - chart A has primaries x, ℓ, z, with subcharts x ≡ 0 and z ≡ 0;
  - chart M4 has primaries x, ℓ, c, d, with the linear row Lin;
  - a cross-chart step connects them;
  - the rows are S, raw C₃, raw W₁₁ and P± = W₁₂ ± t·W₂₁.

  Its survivors are exactly the frozen cells.
- **The germ method is accepted for cell (ii):** X116 (`result.md`; `REVIEW.md`, ACCEPTED), formalized by X122
  (`lean/QS/Proofs/GermCell*.lean`, `lean/QS/Lib/LaurentBoundary.lean`). It consists of:
  - the Euler operator θ = −2D/ℓ;
  - faces at lower bounds, where a bounded primary gets bound 0 and a coefficient that may vanish;
  - residuals S, F, G in θ-jets;
  - the certificate format: trichotomy tree, Farkas comparisons, recomputed faces with zero groups, and guarded
    cofactor identities;
  - an independent checker, `swarm/X116/check.py`;
  - the cross-chart lemma between charts Z, C and D.

  `swarm/X116/REVIEW.md` §7 describes the technique, and §8 lists what a Lean lane needs from such a proof.
- **`QS.GermCellII` is proved in Lean.** For x bounded and ℓ polar it gives:
  - 2 ord ℓ + ord t = 0;
  - ord(tℓ² + 1) > 0;
  - ord z ≥ 0.

  You may use it as an input. Frozen cell (ii) asks for more, on z's and x's orders (see the claim).
- **First test: the frozen objects suffice, but only through the right combinations** (brief writer; CLAIM,
  internally checked; `swarm/X128/BRIEF_NOTES.md`, `swarm/X128/brief/`, rerun by `brief/first_test.sh` in about
  4 min). The test used M158's referee enumerator and its decisions by sample points.
  - **Exact identities.** X88's raw W₁₂ and W₂₁ equal the frozen jet rows R1_W12 and R2_W21 term by term
    (`brief/raw_vs_frozen.txt`). The raw W₁₁ equals 32cd·(Dη − D_e) + β·C₃ with
    β = −2(c − d − 64c²dt + 64cd²t + 20δcdt²)/t, where C₃ = (r₂ + s₂)/2 − A (`brief/w11_identity.txt`). So every row
    the referee used is an explicit element of the ideal of the frozen field residuals and J k. Two of them are
    combinations: the raw W₁₁ and R₁ ± tR₂.
  - **Frozen rows with polarization.** The rows were S, C₃, Dη − D_e and R₁ ± tR₂.
    - Chart A and its subcharts: every survivor lies in a frozen cell, and E₁ gives exactly the frozen residues
      (`runs/A_frozenpol_E1.txt`).
    - Chart M4: 42 of its 59 survivors pass to chart A by the cross-chart step. Of the other 17, all lie in frozen
      cells except two type-(iii) pieces, (m, λ, γ, ε) = (1, 1, γ < 1, 1) and its c ↔ d mirror. On these one
      quadrupole is of order below 1, and E₁ gives L = −2X and 77D² + 2 = 0, which is not a frozen residue.
    - These two pieces are excluded with the raw W₁₁ (the referee's run) but not by adding D(C₃).
  - **The frozen rows R₁, R₂ taken singly** (the X116 brief writer's runs, `swarm/X116/brief/runs/A_frozen.txt`) leave
    three more pieces in chart A:
    - ℓ → 0 at the wall;
    - 0 < w < 1 with x and ℓ units;
    - a two-dimensional piece with m = λ ∈ (0, 1).

  Lesson: a single row's face can say nothing where the face of a combination with a cancelling top does. Which
  elements of the ideal you use decides the cover.
- **Ties to the Lean tables.** The Lean `fieldTable` and `rowTable` are generated from `swarm/M146/attach/rows/`
  `field.txt` and `rows_chart.txt` (`lean/gen/tstar4.py`). `rows_jet.txt` holds the same rows before the jets
  r₂..r₆, s₂..s₆ are substituted (M146 `README.md`). R₁ uses r up to r₅, and R₂ uses s up to s₅. So in θ-jets of
  the primaries the R rows reach order about 5, against X116's 3.
- **The current plan's route has no data for this statement.** The plan's route is M158's fan with the stored
  certificates. D1 (X106, X118) stores the closings of `CurveNoPoleI`-`III`: M155's alt1/alt3 and M152's
  `curve_ii_full`. It does not store the fan (`swarm/X106/NOTES.md`, family table: "M158 fan … kind 12 … no
  corresponding frozen formats in D1"). Kind 12 exists only as a design (`swarm/X114/result.md`, "Fan"). M158's
  fan is a program:
  - its rows are raw rows in engine sections, with section-dependent gauge offsets;
  - 93 exclusions are Singular unit ideals and 47 are rational-root arguments, with no stored cofactors;
  - the quadrupole charts are closed by `cross_check.py`.

  A Lean proof of `CurvePoleCells` passes through ℂ((X)) (`PlaceCurve`) in any case. So the germ form is the natural
  statement on either route, and the routes differ only in the certificate.

## What is wanted, and what each outcome teaches

**Wanted: `swarm/X128/result.md`,** a complete proof of the germ form. A referee must be able to check it line by
line, with every input named and graded. It contains:
- **The germ setting.** Cite X116's accepted lemmas, and add what x polar and ℓ bounded need.
- **The rows used.** Each one is an explicit element of the differential ideal generated by the frozen field
  residuals and J k, with an exact identity certificate like the W₁₁ identity above. Each is tied to `field.txt` and
  `rows_chart.txt`, or to the Lean tables.
- **The cover of the whole exponent space** of x, ℓ, z, with the quadrupole charts the cancellation cells need. It
  must be exhaustive by an exact tree, not by sample points (X114 "Fan" warns that sample-point signatures do not
  certify a subdivision).
- **The refinements the frozen conclusion needs beyond lower bounds:**
  - at the wall, x and ℓ are exactly units;
  - in (ii), z is a unit, or of order above 1, or ≡ 0;
  - in (ii), x is a unit, or of order exactly 1 with X = 2h_F L;
  - in (i), x² → h_F.
- **Every decision as an exact stored certificate,** in a format a generic kind-12 checker could read (X116's
  format, or say why it must change).
- **A checker** in your own code. It recomputes the rows and faces from the source files, and verifies the
  certificates and the cover without the enumerator.
- **The hypotheses actually used:** which rows of J and which derivatives, and where δ ≠ 0 and h_F ≠ 0 enter.
- **A section for the Lean proof lane,** like X116 REVIEW §8:
  - the lemmas in the frozen objects;
  - which parts are data and which are proof;
  - what X122's Lean already gives;
  - the size of the row-vanishing data, which is the expected bulk;
  - the bridge `germ_bridge.lean` as the last step.

**If it works:**
- `CurvePoleCells` becomes formalizable with data in an existing format, and `TCurve` then rests on it and on D1's
  closings.
- The fan gets its second kind-12 instance, which tests whether a generic checker pays off.
- The third entry of [58f63063] gains exact germ-form certificates.

The truth of (N) does not change: it is proved analytically, and this fact is ACCEPTED at curve places. So no place
for a counterexample opens or closes. The lane removes the last hand-checked program on the `TCurve` branch.

**If it fails,** report the exact cell, the rows tried, and why lower bounds or combinations do not decide it. A
germ that violates a frozen cell would contradict M158's ACCEPTED fan at places, or show a germ-only phenomenon.
Report it at once, either way.

## The angle

The setup's angle is X116's lower-bound Euler-jet face method over the whole pole fan:
- exponents of x, ℓ and z;
- R₁ and R₂ where the field does not suffice;
- X116's certificate format;
- the frozen statement reached through the bridge above.

The first test bears on this route in three ways:
1. Combinations of rows, not single rows, close the cover. This was measured in M158's referee setting, with polar
   exponents and log-jets. In lower-bound form the needed combinations may differ.
2. Lower bounds merge x → 0, ℓ → 0, z → 0 and ≡ 0 into bound 0. The frozen conclusion still separates some of these
   cases (wall, (ii)), so some polar sub-fans come back.
3. The two type-(iii) pieces show that a quadrupole can cancel outside M158's seven cancellation cells. In the
   referee's chart M4, with the raw W₁₁, they are excluded.

The route is yours.

## Setup

- Model: Codex gpt-6.2-astra, xhigh.
- Rules: a repository research lane (`rules/LANE.md`, `rules/COMMON.md`).
- Worktree: `~/Code/mhd_wt/X128` (branch X128).
- Cores: 12-15, shared with X123, whose heavy checks run on the cluster.
- Memory: 3 GB.
- Time limit: 3 h. The orchestrator adds the start time at launch.
- The lane has the cluster (`rules/LANE.md`, Cluster). The first test needed seconds per run.
- Write only in `swarm/X128/`. Import or copy other lanes' code; never edit it.
- No Lean files. `brief/germ_bridge.lean` is the brief writer's test; it stays out of `lean/QS/`.

## Reading

- The frozen objects named in "The problem", and `statements/N_proof_nodes.md` §4 (chart, field, rows).
- `swarm/X116/result.md`; `swarm/X116/REVIEW.md` §§2, 4, 7, 8; `swarm/X116/check.py` and the certificates.
- `swarm/M158/result.md` §§1-3 (cells, E₁, quadrupole charts).
- `swarm/M158/REVIEW.md`, "My independent fan", and the code in `swarm/M158/review/`.
- `swarm/M146/attach/rows/README.md`.
- `swarm/X128/BRIEF_NOTES.md` and `swarm/X128/brief/`.
- `swarm/X114/result.md`, paragraph "Fan".
