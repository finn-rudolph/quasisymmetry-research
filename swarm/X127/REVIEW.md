# Proof review of X127: the surfaces' last three lemmas (R20, K4a continued)

Proof referee, 10 Dec 2026, 20:30 to 20:50. Worktree `~/Code/mhd_wt/X127`, branch X127, commit `ab192fe`, clean
before the review (only this file and `swarm/X127/review/` added). Cores 16-19, 3 GB.

## 1. The check

`SW_CORES=16-19 swarm/sw lean X127 lean/check.sh`: **PASS**, exit 0, about 3 min on the built tree. Log:
[review/check_full.txt](review/check_full.txt).

- Register and hashes: 243 rows, 200 frozen, all match. The lane changed no file in `QS/Defs/`, `QS/Statements/` or
  `QS/Data/` and no row of `STATEMENTS.md`. It added 3 files under `QS/Lib/` and 7 under `QS/Proofs/`, and changed 5
  proof files (`git diff --name-status a1f9b72 ab192fe`).
- Forbidden constructs: 0 hits.
- Build: exit 0. There are 35 declarations with `sorry`. In the files this lane touched there is one:
  `QS/Proofs/NoLogPoleTX.lean:15`, the new `logPole_normalized_rows`. `NoSurfaceAlgCentre.lean:18` is inherited. The
  others belong to other lanes.
- Axioms: 14,394 declarations, only `propext`, `Quot.sound`, `Classical.choice`, plus `sorryAx` where the table says
  so.

## 2. Status table

| Statement | Before (brief, `a1f9b72`) | At `ab192fe` |
|---|---|---|
| `GermTypeIIFirst` | `typeII_canonical_chart` | **proved** |
| `NoTransversalTX` | the same, through `GermTypeIIFirst` (`GermCellII` was proved by X122) | **proved** (not mentioned in result.md) |
| `NoLogPoleTX` | `scaledLogPole_rows` | `logPole_normalized_rows` (new) |
| `NoSurfaceAlgCentre` | `algebraicCentre_positionPole` | the same, unchanged |
| `NoSurface` | many | twelve `RegularChartPoint` lemmas (other lanes), `ConstCurvAlgebraic`, `ConstCurvNoPole`, `TConstCurvOfLeaves`, and the two above |

`typeII_canonical_chart` keeps the statement X111's referee accepted; only its `sorry` was replaced by a proof.
`EightRowsAreFour` shows as proved, so it is available to X130.

## 3. The `sorry` lemmas

### 3.1 `logPole_normalized_rows` (`QS/Proofs/NoLogPoleTX.lean`): **exact, true, smaller; hypotheses supplied; passes**

**What it says.** Take a ℂ-algebra map φ from the chart ring to a field F of characteristic 0 and a derivation δ with
δ∘φ = φ∘D. Assume rows 0-3 vanish, ν is a place, and q = (t, w, x, a, b, h, z) satisfies `LogPole.Chart` for E = wδ.
Add the conditions w ≠ 0, ν(w) > 0, ν(t) > 0, all of x, a, b, h, z integral, ν(L) = 0 and ν f ≤ ν(E f). Then these
hypotheses are contradictory.

**Relation to its target.** `scaledLogPole_rows` is now `chart_of_pole`, proved in `LogPoleCoordinates.lean`, plus
this lemma.
- **No hypothesis is added beyond the old lemma's.** The old lemma had a prime I ⊇ J. The new one takes any φ with
  four rows zero. This is equivalent: J is the span of the D-iterates of the rows, and ker φ is D-stable.
- **Every hypothesis is supplied** by `chart_of_pole` at the single call site, and the kernel checks that call.
- **It is not a restatement.** The chart construction is proved: the c/d/u/v/η formulas, the two logarithmic rates
  and the integrality of all seven coordinates. What remains is the row calculation.

**The written derivation** ([log_pole.md](log_pole.md)). I read it step by step, and it is correct.
1. **Ordinary residues.** All coordinates and constants are integral, and t, w lie in the maximal ideal. So F_j ≡ Q_j
   modulo the maximal ideal.
   - Q₁ + 2Q = 104b², so b̄ = 0.
   - Then Q = 0 gives h̄ = −4ā², and Q₃ = 2ā²/3 gives ā = 0.
   - Finally ν(z) = ν(Eh) ≥ ν(h) > 0.
   - The constants 104, 2/3 and 5/2 are nonzero in the residue field because ν is trivial on ℂ
     (`IsPlace.trivial_on_const`).
2. **ν(w/t²) > 0.** This comes from (w/t²)U = L²Ez − V, with U ≡ 5dℓ/2 (a unit, by `hdl`), V ≡ 0 and ν(Ez) ≥ ν(z) > 0.
3. **The weighted minimum.** Give a, b, h, z, B = w/t² the weights 1, 1, 2, 3, 4, and let μ be the least ratio
   value/weight over the nonzero coordinates.
   - μ > 0, and it is attained because B ≠ 0. This is where `hn` is needed. t ≠ 0 holds because t is a unit of the
     chart ring.
   - Terms of weight > m, or of weight m with a t factor, have value > mμ. This uses ν(t) > 0, x and the constants
     integral, and L⁻¹ a unit with 1 − L = t²a².
   - The chain then runs:
     - ν(b) > μ;
     - ν(a) > μ and ν(h) > 2μ;
     - ν(Ea), ν(Eb) > 2μ;
     - from EQ: ν(z) > 3μ;
     - from E²Q, using E²a ≡ z − 4aEa and E²b ≡ …: ν(Ez) > 4μ;
     - from the Ez congruence: ν(B) > 4μ.
   - That contradicts attainment. Every inequality uses only ν f ≤ ν(Ef) and the stated congruences.

This argument differs from the source. X84's `slope_projection.md` (the Dx-carried case of [0e11e0c0](i)) uses
trace-difference layers, a weighted rescaling on a tame extension and the raw-row dictionary. The lane replaces all
three with one root-free weighted minimum, directly over the value group ℤ and in the frozen chart's rows R0, R1, R3.
I accept it as a replacement.

**The arithmetic.**
- **The lane's script.** [log_pole.py](log_pole.py) is symbolic over ℚ, with x and all fourteen constants free. I
  reran it with `SW_CORES=16-19 swarm/sw run X127 swarm/X127/log_pole.py` (13 s). Its output is identical to
  `log_pole.txt` (sha256 `2be5717e…cdfdcb8`, as result.md says): [review/lane_log_pole_rerun.txt](review/lane_log_pole_rerun.txt).
- **My own check.** [review/log_pole_check.py](review/log_pole_check.py), output
  [review/log_pole_check.txt](review/log_pole_check.txt), 2 s per point. It differs from the lane's in four ways:
  - its own line-by-line decoder of the frozen `TStar4.lean`, with letters and tables read from `TStarTerms.symbols`,
    `factors` and `TStarSystem.rowTable/fieldTable`;
  - x, a₀, b₀, h₀, z₀, B₀ and the fourteen constants are random rationals, with only t, w and a weight parameter e
    symbolic (a = ea₀, b = eb₀, h = e²h₀, z = e³z₀, and w = e⁴t²B₀ for the weighted claims);
  - Ez comes from E(tw²η) = E(N_η) by dual-number evaluation, not from formal partial derivatives;
  - sanity checks of the decoder against kernel-checked identities: wD_t = tG, wD_a = Ex − (dℓ/2)Et, wD_c = c(b + th),
    wD_d = d(b − th), and D_u − D_v = 2η − u² + v² (`velocity_difference`).

  At six random points every claim of log_pole.md holds:
  - the clearing exponents (−2,−6,−1), (−4,−7,−2), (−3,−8,−3);
  - the three faces Q, Q₁, Q₃ at t = w = 0, with no x, z or constants;
  - the weighted bounds 4, 2, 2;
  - N = t²L²Ez ∈ (w, t²), with residues U = 5dℓ/2 and V = 0;
  - the congruences for Ea, Eb, Ez modulo weight > 4.

  Four planted errors were each caught: a face coefficient, the Ez constant, u and v swapped, and a too-strong bound.
- **Scope.** The faces have rational coefficients, and U's residue is 5dℓ/2 identically. So the only exceptional
  parameter value is dℓ = 0, which the hypothesis excludes. The lane's computation is exact for all parameters. Mine is
  a second method at sample points.

**Grade of the mathematics: ACCEPTED.** The written proof was read, and the exact computation was re-derived by a
second method. In Lean it remains a named `sorry`.

**Work for X129.** This is formalization only. The statement needs no change.
- **Row identities.** φ(row j)·t^{−i}w^{−k}L^{−l} = F_j(q) for j = 0, 1, 3. Row 2 is not needed.
  - Fully symbolic, F_j has 793, 6,919 and 27,526 terms. Kernel-checking R3 whole may be heavy.
  - Only R0 is needed to weight 4. R1 and R3 are needed only to weight 2, and there their part of weight ≤ 2 is
    exactly Q_j, with no t corrections (my check, `[e²]` empty).
  - So a sound truncated evaluation (the lane's "successive quotients" idea) or a cofactor certificate for F_j − Q_j
    can replace the full identity for R1 and R3.
- **The field formulas.** Eb = bH + w²(D_u + D_v)/2, and t²Ez from η, using the small tables `D_u`, `D_v`, `D_e`.
- **The valuation argument.** To avoid rationals, use μ′ = min(12ν a, 12ν b, 6ν h, 4ν z, 3ν B) in `WithTop ℤ`; then
  "value > mμ" means 12·value > m·μ′.
- **Data rules.** Any data comes from a generator in `lean/gen/`, with register rows and the lint for the hash
  pitfall.
- **Visibility.** The lemma is not `public`. If it moves to another file, make it public.

### 3.2 `algebraicCentre_positionPole` (`QS/Proofs/NoSurfaceAlgCentre.lean`): **unchanged; X111's verdict stands**

The statement is identical to the one X111's referee accepted at `77bd809` (`swarm/X111/REVIEW.md` §3.2: exact,
plausibly true, smaller, large).
- **The file.** `git diff 77bd809 ab192fe` of the file is empty. Its last change is `98ec8c9`, an ancestor of
  `77bd809`.
- **Its definitions.** Every definition in the statement lives in a frozen `QS/Defs/` file: `TStarChart`,
  `TStarSystem`, `TStarPrimes`, `Places`, `TStarTerms`. The check verified their hashes, and none changed in the
  range. The rest is Mathlib (`IntermediateField.adjoin`, `IsAlgebraic`, `AddValuation`).

One point for X130 (no change needed). `hp : 0 < ν (toFF I (c + d))⁻¹` would be vacuous if c + d = 0 in the function
field, because 0⁻¹ = 0. The lemma's own hypotheses exclude that case: `hD`, `hx` and `hdim` with the public
`trdeg_le_one_of_algebraic_centre_sum` (`AlgebraicCentreReduction.lean`) give s transcendental over ℂ(t), as the
caller does. X111's recommendation stands: split the lemma first (speed bound, constant ratio, varying ratio via
`EightRowsAreFour`, now proved, and the first transverse layer).

### 3.3 The change to `scaledLogPole_rows` (the lane's GAP): **real, closed**

- **The old form at w = 0.** With w = 0 the hypotheses `hp` (0 < ν 0 = ⊤) and `hreg` (ν f ≤ ν 0) were vacuous. The
  old lemma then claimed that no prime I ⊇ J containing c − d (t is a unit) has a place with ν t > 0 and ν x ≥ 0.
  The source argument divides by w and says nothing about this case.
- **The lane did not show the old form false.** result.md and NOTES.md both say "I found no counterexample to the old
  lemma". The LANES.md row ("the unfrozen lemma was false at w = 0") overstates this. It should read "unsupported at
  w = 0". Whether the old form is true there is open and no longer matters.
- **The new form** adds `hwn : w ≠ 0`, so it is a strictly weaker local lemma. Its sole caller, `NoLogPoleTX.proof`,
  supplies the hypothesis from `ν w = ↑(−s)`, a finite value from the proved `regular_scaled_log_pole`, and the kernel
  checks this. The lemma is now proved modulo §3.1. No frozen file was touched.

## 4. GAPs and proposed changes to frozen statements

One GAP (§3.3): real and closed. The lane proposes no change to a frozen statement, and I found none needed.

## 5. For X129 and X130

- **X129** (`logPole_normalized_rows`): nothing must change. The statement is exact and true, and its hypotheses are
  supplied. Formalization advice is in §3.1. Do not touch `chart_of_pole` or the `w ≠ 0` hypothesis: both are needed.
  `hn` is used for B ≠ 0.
- **X130** (`algebraicCentre_positionPole`): nothing must change. The statement is the one X111's referee accepted.
  Get s ≠ 0 from `trdeg_le_one_of_algebraic_centre_sum` (§3.2). `EightRowsAreFour` is proved.
- **Both:** the base `ab192fe` passes the check, and `GermTypeIIFirst` and `NoTransversalTX` are proved there.

## 6. Relation to the graph

New evidence for [0e11e0c0](i), the Dx-carried logarithmic pole. Proposed text: "X127's weighted exclusion
(`swarm/X127/log_pole.md`) re-proves the logarithmically regular, Dx-carried case in the frozen chart. It uses rows R0,
R1, R3 and two E-derivatives of R0, with a root-free weighted minimum over the value group, and needs no tame extension
or raw-row dictionary. The chart and its integrality are kernel-checked (`LogPole.chart_of_pole`). The row arithmetic
is exact (log_pole.py, symbolic in all fourteen constants) and was re-derived by the referee by a second method.
ACCEPTED (X127 REVIEW §3.1); in Lean it is still the named `sorry` `QS.logPole_normalized_rows`."

## Evidence line

Lean: QS.GermTypeIIFirst, QS.NoTransversalTX, commit ab192fe, check passed
