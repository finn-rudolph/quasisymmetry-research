# X116: cell (ii) of the curve classification on formal germs, a proof of `QS.GermCellII`

Round 20's aim: prove `QS.N` in Lean (`rounds/R20/aim.md`). The frozen statement `QS.GermCellII` is on `QS.N`'s proof
tree: `NoTransversalTX.proof` applies it (`lean/QS/Proofs/NoTransversalTX.lean`, X111), and `NoSurface` uses
`NoTransversalTX` (`swarm/X111/REVIEW.md` §2). It is the one input there with no accepted proof in words: its
`.proof` is `sorry`. This is a research lane: no Lean files. Its result is the proof that a later Lean proof lane
formalizes against the frozen statement.

## The problem

**Target.** The frozen statement `QS.GermCellII`, `lean/QS/Statements/GermCellII.lean`, register row in
`lean/STATEMENTS.md` (frozen 9 Dec, sha256 df932668…). The target is fixed. If you find a mismatch, report it at once
in the status line (`STATUS HH:MM | MISMATCH: ...`) and in `result.md`, and do not repair it. A mismatch is a
hypothesis the proof needs and the statement lacks, a conclusion that fails, or a Lean definition that does not say
what the mathematics says.

**In words.** Objects: `lean/QS/Defs/IsGerm.lean`, `lean/QS/Defs/Places.lean`, `lean/QS/Defs/TStarSystem.lean`.
- Fix complex constants `k` with δ·h_F ≠ 0, and an algebraically closed field K ⊇ ℂ.
- A *germ* is a ℂ-algebra map ψ : ChartRing → K((τ)) together with V ∈ K((τ)) such that:
  - ψ kills the differential ideal `J k` of R₀..R₃;
  - ψ(D f) = V·dψ(f)/dτ for every f;
  - V ≠ 0 and ord ψ(t) > 0.
- Notation: ord = τ-order of ψ(·), x = a + δt/2 (`xMean`), ℓ = −Dt/t (`ell`), z = 2(c − d) + δt/2 (`spin`).

**Claim.** If ord x ≥ 0 and ord ℓ < 0, then:
- 2·ord ℓ + ord t = 0;
- ord(tℓ² + 1) > 0;
- ord z ≥ 0.

ψ(x) = 0 and ψ(z) = 0 are allowed. The chart, the field D and the rows: `statements/N_proof_nodes.md` §4. The field is
the file `swarm/M146/attach/rows/field.txt`; the Lean data come from it through `lean/gen/tstar4.py`.

## What is known

- **At curve places the classification is proved.** It is the pole part of [58f63063] at h_F ≠ 0:
  - M137 `swarm/M137/a_proof.md`, family B with d > 0, ACCEPTED;
  - M158's fan `swarm/M158/result.md` §§1-3, 6, ACCEPTED;
  - the independent fan of M158's referee: charts M4 (primaries x, ℓ, c, d) and A (primaries x, ℓ, z), with a
    cross-chart step (`swarm/M158/REVIEW.md`, section "My independent fan"; code `swarm/M158/review/`).

  At such a place, x bounded and ℓ polar give d = 1 (pole orders in units of ν(√t)), L² = −1 and z bounded.
- **The transfer to germs is accepted in outline only.** Graph [29da3975] (a), and [b400eeac] (Theorem B_N, the form
  (N) uses). M176 `b400eeac_place.md` §4 gives the transfer reading; the gap is in `swarm/M176/REVIEW.md` §1 item 5.
  The reading: the decisions are exact over ℚ with symbolic leading coefficients, so they hold over any K. What was
  not written for M137's route:
  - the uniformizer;
  - the Frenet section;
  - the dilation;
  - the dictionary from M137's six Frenet-section rows to the field and R₀..R₃.

  Lemma A (the canonical chart) and Lemma I (2x₀² = h_F) are ACCEPTED [29da3975]. They lie downstream, in
  `GermTypeIIFirst`.
- **The curve setting holds on a germ (elementary; brief writer, not refereed).** M158's fan uses one property of a
  curve place: D = −(ℓ/2)θ, where θ = T d/dT and T² = t (`swarm/M158/result.md` §1). On a germ, ψ(ℓ) is a nonzero
  Laurent series, so θ := −2D/ℓ is a derivation of K((τ)) with θt = 2t. If ψ(P) has τ-order e, then θ log P tends
  to 2e/ord t. Exponents in units of ord(t)/2 are rational.
- **First test (brief writer, internally checked; `swarm/X116/BRIEF_NOTES.md`, scripts and transcripts in
  `swarm/X116/brief/`, rerun by `brief/first_test.sh` in about 1.5 min, transcript `brief/first_test.txt`).** I ran the M158 referee's enumerator and
  decisions on the frozen data's own rows. For chart A, `brief/engA_frozen.py` supplies the frozen-form rows.
  - Rows: the field residuals S = D(a) − D_a, C3 = (r₂ + s₂)/2 − A and W11 = D(η) − D_e. They vanish on every germ,
    since `field.txt` has D_u = A + η − u² and D_v = A − η − v², checked.
  - Guards: δ, h_F and the leading coefficients. h_F stays symbolic, with no dilation.
  - Survivors that meet the region x bounded, ℓ polar:
    - in chart A and its subchart z ≡ 0, exactly cell (ii): λ = 1, profile-free ideal L² + 1, z of pole order
      w ∈ (−∞, −1) ∪ {0} or z ≡ 0;
    - at x → 0 (m = −1), also X = 2h_F·L;
    - in chart M4, the two cell-(ii) points (m, λ, γ, ε) = (0, 1, 1, 1) and (−1, 1, 1, 1), with C = D and
      16D² + 1 = 0, plus pieces on which the top set of ℓ − 2x + 2c + 2d is {c, d}. Those lie in chart A by the
      referee's cross-chart step;
    - the subchart x ≡ 0 of chart A has no survivor.
  - R₁ and R₂ cut nothing more in the region. So the hypothesis ψ(J) = 0 appears unnecessary: the field alone seems
    to force cell (ii).
  - Size: about 220 cell records in the region. Of the about 125 exclusions:
    - 40 have a nonzero constant face;
    - 15 have a face that is a product of guarded factors;
    - 50 have no rational exponent in the cell;
    - 20 are unit ideals, decided by Singular.

  This is evidence, not a proof:
  - the enumerator and the decisions are another lane's code;
  - no cofactors are stored;
  - the cover is certified only by the enumerator's own sample-point and tiling checks;
  - my region screen is a floating-point LP.
- **Shortcut at transcendental x₀** (M176 REVIEW, open question 1). It would prove only a weaker statement: the frozen
  statement has no transcendence hypothesis, and x₀ ∈ ℂ, including x₀ = 0, is allowed. It would serve Theorem B_N in
  the graph, but not the frozen target.
- **Certificate format for a fan.** X114's design note (`swarm/X114/result.md`, paragraph "Fan") says what a
  checkable fan needs. It warns that matching signatures at sample points does not certify a subdivision.

## What is wanted, and what each outcome teaches

**Wanted: `swarm/X116/result.md`,** a complete proof of `QS.GermCellII` as frozen. A referee must be able to check it
line by line, and every input is named with its grade. It contains:
- **The germ setting:** orders and leading coefficients in K((τ)), the derivation, and the face lemma, with proofs.
- **The hypotheses actually used:** which clauses of `IsGerm`, and which guards on the constants.
- **The cover of the region:** charts, cells and any cross-chart step, and why the cover is exhaustive.
- **Every decision as an exact stored certificate,** in plain text or JSON in your directory:
  - cofactors with guards for unit ideals;
  - the exponent polynomial and the cell for "no rational exponent";
  - the face itself for constant and guarded-product faces.
- **A checker** that recomputes the faces from `field.txt` (and `rows_jet.txt` if rows are used) in its own code. It
  verifies the certificates and the cover without the enumerator.
- **A section for the Lean proof lane:**
  - the lemmas, stated in the frozen objects (`IsGerm`, `LaurentSeries K`, `ChartRing`, `D k`);
  - which parts are data and which are proof;
  - what Mathlib must supply;
  - how the data fit X114's fan design.
- **Theorem B_N:** whether your write-up closes the gap of M176 REVIEW §1 item 5, for the referee to grade.

**If it works.** Two things follow:
- Theorem B_N [b400eeac] can become ACCEPTED.
- `NoTransversalTX` then rests only on X111's two type-(ii) lemmas, so entry II of the surface case is closed on the
  Lean route.

The truth of (N) does not change: it is proved analytically. So no place for a counterexample opens or closes. The
lane removes a hand step on the formal route. If the field alone suffices, we also learn a structural fact: "x
bounded, ℓ polar ⇒ type (ii)" is a property of the seven-dimensional field at δh_F ≠ 0.

**If it fails.** Report the exact cell or step where the transfer breaks:
- If a germ in the region violates the claim, the frozen statement is false. Report that at once.
- If a step needs a hypothesis the statement lacks, report it as a mismatch. Possible ways forward are M137's Frenet
  route or a statement change (for example, x₀ transcendental). The orchestrator and the user decide.

## The angle

The setup offers two routes:
- the germ setting of M137's family B: uniformizer, Frenet section, scaling, and the dictionary to R₀..R₃;
- a short face proof at transcendental x₀.

The first test suggests a third, which is closer to the frozen objects: a germ form of the referee's two-chart fan on
the frozen field. It needs no Frenet section, no dilation and no row dictionary. The second route does not reach the
frozen target (see above). The route is yours.

## Setup

- Model: Codex gpt-6.2-astra, xhigh.
- Cores: 4-7.
- Time limit: 3 h. The orchestrator adds the start time at launch.
- Rules: a repository lane (`rules/LANE.md`, `rules/COMMON.md`).
- The lane has the cluster (`rules/LANE.md`, Cluster).
- Memory: the default cap of `swarm/sw run` is ample. The first test ran in seconds.
- Write only in `swarm/X116/`.
- No Lean files.
- Import or copy other lanes' code; never edit it.

## Reading

Essential:
- the frozen objects named in "The problem";
- `statements/N_proof_nodes.md` §4;
- M176 `b400eeac_place.md` §4, and `swarm/M176/REVIEW.md` §1 item 5;
- M158 `result.md` §§1, 3, 6;
- `swarm/M158/REVIEW.md`, "My independent fan", and the code in `swarm/M158/review/`;
- `swarm/X116/BRIEF_NOTES.md` and `swarm/X116/brief/`;
- X114 `result.md`, paragraph "Fan".

Background, if useful: M137 `a_proof.md` and `b_proof.md`, Setting.
