# X183 statement referee report · 14 December 2026

**Both statements, the new definition file and both witnesses are FAITHFUL at `f4a6a59`. No edit is needed before
freezing.** The package check passes. Nothing here changes the graph.

Careful review under `rules/lean/STATEMENT_REFEREE_CAREFUL.md`, finished Mon Dec 14 12:37 EST 2026. The blind
phase is [back_translation.md](review/back_translation.md), written from the comment-free packet before I read any
source; it is unchanged since (sha256 `99e271bb…9a98`). I made no commit and edited no Lean file.

## Verdicts

| File | Declarations | Verdict |
|---|---|---|
| `QS/Statements/ZeroPairingJoin.lean` | `QS.ZeroPairingJoin` | **FAITHFUL** |
| `QS/Statements/PropagateRotation.lean` | `QS.PropagateRotation` | **FAITHFUL** |
| `QS/Defs/RotationJets.lean` | `QS.MatchesRotationToAllOrders` | **FAITHFUL** |
| `QS/Statements/ZeroPairingJoin_witness.lean` | `QS.ZeroPairingJoin_witness` | **FAITHFUL**, proved, tests the hypotheses |
| `QS/Statements/PropagateRotation_witness.lean` | `QS.PropagateRotation_witness` | **FAITHFUL**, proved, tests the hypotheses |

In each case the Lean, the English in `lean-pressure/statements/` and the cited sources say the same thing. The
blind reconstruction matched the English clause by clause. Every junk value is excluded by a hypothesis; the table
is section 6 of the back-translation. The other ten imported definition files are frozen (reviewed in X171, X172
and X182); I unfolded them in the blind phase and found nothing to add.

I did not re-referee the two proofs. They are ACCEPTED in the X155 review (§§1–6), with X164 for constant
pressure. I did check that the Lean hypotheses supply every input those proofs use, and that 35 follows from 33
and 34 exactly as the three are stated (below).

One optional cosmetic change, not needed for faithfulness: the docstring of `ZeroPairingJoin` cites [776ed0e6] and
X155 but not X164/audit §4, which its register row, the English and the docstring of `PropagateRotation` all cite
for constant pressure. Adding `, X164/audit §4` after `REVIEW §§1–5` would align them.

## Differences between Lean, English and source

No difference is an error. "Flagged" means the lane's `result.md` says it.

### 34 · `ZeroPairingJoin`

Sources: companion 34, graph 776ed0e6, X155/continuation §§1–5 with determinant and geometry, X155/REVIEW §§1–5,
X164/audit §4.

| Difference | Kind | Flagged |
|---|---|---|
| X155/continuation opens with a known side (a shell abutting the torus). Lean, English, the graph and companion 34 assume only flat agreement on the torus. | none against the graph; the source says "we prove the result in this form" | yes |
| Flatness is the vanishing of every ambient Fréchet derivative of K − R, order zero included, at every point of the leaf. Sources say "vanishes to all orders there", "all jets of K − R zero". | ambiguity (1 below); equivalent to all normal derivatives vanishing along the torus, and it gives the source's sup‖K − R‖ = O(ε^j) on slabs | yes |
| The rotation is `rotationField o e` with ‖e‖ = 1, the sign in e. Sources say "a rotation generator of least period 2π", "orient a unit angular speed rotation R as needed". | ambiguity (2 below); order-zero agreement and the least period 2π of K force a unit e | yes |
| The statement takes a nonempty open D ⊆ I with t₀ ∈ D and returns E ⊆ D. Sources say "a two-sided collar". | harmless; D is redundant (D = I gives the collar, E ∩ D the stated form) | yes |
| E is open and contains t₀. | none, agrees with "two-sided"; X155/REVIEW §5: "each side is independent" | yes |
| X155's round and S6 assume globally nonconstant pressure. Lean allows any leafwise constant pressure. | harmless; X155/REVIEW: "no local test needs P′ ≠ 0", the graph allows "pressure plateaus", X164/audit §4 covers constant pressure | yes |
| Sources place the tori in a solid filled around one magnetic axis. Lean takes any regular band, with no axis. | harmless; the proof is local to a collar, and the companion dependency audit asks for it ("usable without an axis proof") | yes |
| Sources fix one primitive helicity in one marking and take K to be its generator. Lean has a chart and pair (M, N) per leaf and any data (Φ, K, Ψ, A, a) with 02's conditions. | ambiguity (3 below); by `orbit`, K is ± the primitive generator on every leaf, and 01 (proved) fixes the line in transported markings | yes |
| Only A(t₀) = 0 is assumed. Nothing on A elsewhere, on a, on the defect h, on a current profile. | none, agrees with "flat and accumulating zeros, intervals of zeros ... transported defects"; a(t₀) ≠ 0 follows from `no_common_zero` | yes |
| Angular leaves and the action are required on all of I, the conclusion is near t₀. | harmless; restrict the band | yes (common prefix with 33) |
| No smooth chart family is assumed. Smooth, not analytic. | none; the proof uses the action, not a family | yes |

Inputs of the source proof, and where the Lean hypotheses give them:
- Free 2π action, KΨ = 0, [K, B] = 0, div K = 0: `action`, `tangent` with `radial`, `commute`, `solenoidal`.
- (𝓛_K g)(B, ·) = −h dΨ and Bh = 0: statement 03, same hypothesis prefix, proved in Lean (`lie_eq`,
  `defect_transport`), with `commute`.
- a(t₀) ≠ 0, Ψ a regular local label, p and A smooth functions of Ψ near the join: `no_common_zero`, `radial`,
  leafwise constant smooth p, `pairing_smooth`.
- B = (K × ∇Ψ + A K)/|K|²: `primitive`, `pairing`, `action.nonzero`.
- The joining torus is a torus of revolution off the line, swept by a simple closed meridian: order zero of the
  flatness, `label_invariant`, `action.nonzero`, compact connected leaves.
- Strength nonconstant on the join (X155/geometry §§1, 3): `HasAngularLeaves`.
- Zero mode: `action.free`, `add`, `velocity`.
- Magnetic-time analyticity: statement 31 (proved) needs only the equilibrium.

### 35 · `PropagateRotation`

Sources: companion 35, graph 22ddbfcd, X155/continuation §5, X155/REVIEW §6, X162/geometry §5 and REVIEW item 13,
X164/audit §4.

| Difference | Kind | Flagged |
|---|---|---|
| "Any open shell" is the union of full leaves over a nonempty open D ⊆ I, quantified ∀ D. English says "for some D". | ambiguity (4 below); ∀ D and ∃ D are the same statement here | yes |
| The conclusion is `MatchesRotationOn V s I` and `IsRotationSymmetry V ∅ B s I o e`: T_v(V) = V, B(T_v x) = Q_v B(x), T_v(S_t) = S_t for every real v. The graph says "B and each given leaf are preserved". | ambiguity (5 below); V is the union of the leaves, and Γ = ∅ only reuses the public predicate | yes |
| The symmetry conjunct follows from K = R under the hypotheses (flow uniqueness, then `field_invariant` and `label_invariant`). | harmless redundancy; it is the graph's second sentence | yes |
| X155 §5 and REVIEW §6 continue to the axis. Lean stops at the band. | none; companion 35 and the graph note: "this stops at the end of the angular hypotheses" | yes |
| "A resonant open band itself supplies a shell" is not in the Lean statement. | harmless; it is the frozen statement 32, and an interface test composes 32 with 35 | yes |
| The conclusion keeps the hypothesis' own (o, e). | none, agrees with "that rotation" | yes |
| No hypothesis on the zeros of A or of a. | none, agrees with "arbitrary zeros of A and of the phase speed" | yes |
| Pressure, axis, helicity and action data as for 34. | as for 34 | yes |

35 follows from 33 and 34 as stated. Take the largest open interval of equality containing D. At an endpoint t₀
inside I, every point of the leaf is a limit of points with nearby smaller (or larger) label, because ∇s ≠ 0, so
all derivatives of K − R vanish on the whole leaf by continuity. If A(t₀) = 0, 34 gives a collar. If A(t₀) ≠ 0, 33
gives one from the known half of a small D. Either contradicts maximality. The lane's interface test type-checks
this case split.

### `QS/Defs/RotationJets.lean`

- `MatchesRotationToAllOrders S K o e`: for every x ∈ S and m ∈ ℕ, `iteratedFDeriv ℝ m (K − rotationField o e) x = 0`.
- The iterated derivative is genuine only where K is smooth near S. In 34 and in the witness, S is a leaf inside
  the open V on which K is C^∞, and the rotation field is affine. The docstring says so.
- Order zero is the value: the first interface test proves `Set.EqOn K (rotationField o e) S` from it.
- It does not ask ‖e‖ = 1; 34 assumes it separately. The docstring says so.

### Witnesses

- **34.** Poloidal band of 02 on U ∖ Γ, p = p₀ − 10s, K = e_z × x, Ψ = −s, A ≡ 0, a ≡ −1, D = I, every t₀ ∈ I,
  (o, e) = (0, e_z). Every hypothesis of 34 is a conjunct, except `A t₀ = 0`, which is `rfl`. The extra conjunct
  ∇p ≠ 0 on V is a property of the example, stated as such in the English; it is not a hypothesis of 34.
- **35.** Two instances on the same V, s, I with D = (1/16, 3/16), for every p₀: the poloidal band with
  (o, e) = (0, e_z), and the reversed resonant band of 32 with A ≡ −1, a ≡ 0, (o, e) = (0, −e_z). Every hypothesis
  of 35 is a conjunct.
- The interface tests apply `ZeroPairingJoin` and `PropagateRotation` to their witnesses and compile, so the
  witnesses supply every hypothesis exactly.
- In all instances K is the rotation on the whole band. A flat join or shell with a departure nearby cannot be
  exhibited: by 34 and 35 none exists.
- Lean matches the English witness sections exactly. My hand check of the identities is in the back-translation
  §5.3.
- Coverage: the two files exercise A ≡ 0 and a ≡ 0. The case A·a ≠ 0 on the same band is in 33's frozen witness
  (A ≡ 1, a ≡ −1). Adding it to 35's witness is possible and not needed.

## Ambiguities for the user

1. **34, flatness.** All ambient derivatives of K − R at every point of the torus; or only tangential jets; or a
   known side as in 33. Keep the lane's: it is the graph's wording and what 35's endpoint argument supplies.
2. **34 and 35, the rotation.** Unit e with the sign in e; or K = ±R; or any rotation field. Keep unit e: nothing
   is lost.
3. **34 and 35, the action.** Every action satisfying 02's conditions; or the one constructed in 02. Keep "every":
   same reading as 03, 32 and 33, and 41 applies 35 to the extended action of 05.
4. **35, the shell.** Full leaves over a nonempty open subinterval; or a patch, one leaf, or jets at a core. Keep
   the lane's: it is "any open shell", and the other readings are different theorems.
5. **35, preservation.** Finite rotations of V, B and each leaf for every angle; or the infinitesimal statement.
   Keep finite: it is contract item 7 and what 41 consumes.
6. **34, the interval D.** Keep the redundant D for uniformity with 33; or drop it. Keep.

All six were flagged by the lane with the same reading.

## Mechanical

- **Check.** `SW_CORES=8-11 SW_MEM_GB=4 SW_TIMEOUT=2400 PYTHONUNBUFFERED=1 swarm/sw lean-pressure X183 check.sh` at
  `f4a6a59`:
  **PASS**, exit 0. 154 register rows, 119 frozen hashes intact, 486 project files, 0 forbidden constructs, build
  exit 0, 7570 declarations with only the allowed axioms, 55 `sorry` declarations. The counts equal the lane's (its
  run was at `caeaa5d`; `f4a6a59` changes only `NOTES.md` and `result.md`).
  [Output](review/mechanical/check.txt).
- **Status table.** `ZeroPairingJoin_witness.proof` and `PropagateRotation_witness.proof`: proved.
  `ZeroPairingJoin.proof` and `PropagateRotation.proof`: whole-proof `sorry` stubs, as assigned. The inputs 01, 02,
  03 and 31 are proved; 32 and 33 are frozen stubs.
- **Interface tests.** `QS/Tests/PropagationInterfaces.lean` builds: the order-zero value, the 33/34 case split at
  an endpoint, 32 into 35, the tube application for 41, the core combination for 41–42, and both theorems applied
  to their witnesses. These are type checks with the paper results as arguments.
- **Imports.** `python3 lean-pressure/interfaces.py --files`: 39 statements, 0 import problems. 34 reaches ten
  definition files, 35 nine, and nothing else. [Output](review/mechanical/interfaces.txt).
- **Blind packet.** Regenerated from the files on disk into a second folder: identical to the packet I reviewed
  (15 files). The second folder is removed.
- **Register.** Five rows `draft X183` with complete declaration lists. Statements are closed `def X : Prop` with a
  source docstring; imports are specific. `lean/` is untouched since the lane's launch.
- **Data.** None; no generator to rerun.

sha256 of the five draft files at `f4a6a59`, for the freeze:

| File | sha256 |
|---|---|
| `QS/Defs/RotationJets.lean` | `26353b7b0524a52315c724822846045db47640b7603bed7573dbe183ca33f031` |
| `QS/Statements/ZeroPairingJoin.lean` | `8f12cce464a2259c26c338a4d0c84149a7419e2e71f5c6ba97ab616dc2ba2f6c` |
| `QS/Statements/ZeroPairingJoin_witness.lean` | `02c898baaf49e3ae7986d71de37092fea370fbc1b991f561da40bf4c4488f2f8` |
| `QS/Statements/PropagateRotation.lean` | `7d8378d41e8947906fd00ebd6020124e5be774b79af213cde6c57aab50b1d4ea` |
| `QS/Statements/PropagateRotation_witness.lean` | `cace8e9ac7a61a5ab211b3cd82ea5f174a1d88dac785e2d558a86d8939960a1d` |

If the optional docstring citation is added, the hash of `ZeroPairingJoin.lean` changes; the comment-free packet
does not.

## For the graph and other lanes

Nothing changes the graph. Three points for downstream authors, none a mismatch:

- **Proof of 35.** 33 and 34 suffice exactly as stated, by the endpoint argument above; the symmetry conjunct then
  needs only flow uniqueness on V and the action's `field_invariant` and `label_invariant`. No further input.
- **Proof of 34.** The hypotheses contain no smooth chart family and no pressure profile. Both are available: the
  family from the proved 01, the profiles in Ψ from a(t₀) ≠ 0 and transverse restriction. The defect identities
  come from the proved 03.
- **41.** 35 is stated with Γ = ∅ on V = U ∖ Γ. The core clauses of `IsRotationSymmetry U Γ …` are separate
  obligations, as the lane's last two interface tests make explicit.

## Evidence

- [review/back_translation.md](review/back_translation.md): blind phase.
- [review/blind/](review/blind/): the packet, 15 files.
- [review/mechanical/](review/mechanical/): check and import-audit outputs.

Process notes. The time at the top of the back-translation was the one supplied with the task, because the first
turn had no shell. In the first turn I did not read `rules/COMMON.md` or `lean/README.md`, as instructed; I read
both before this phase and nothing in them changes the blind text. `swarm/.state/X183.cores` is not readable from
this sandbox, so I passed `SW_CORES=8-11` as specified; the sandbox scope capped memory at 4096 MB.
