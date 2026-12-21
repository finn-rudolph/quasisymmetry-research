# X325 batch 1 · careful statement review of D1, D2 and 26C

Mon 21 Dec 06:29 EST 2026. Fresh careful referee (Claude Fable 5.2), in the review copy `~/Code/mhd_wt/X325-rev1`
at 29e70de. The [blind back-translation](back_translation.md) was written before any source was read
(sha256 `2fd0c33e…7ddc4573`, unchanged). My scripts and transcripts are in [referee/](referee/).

## Verdicts

| | Lean | Verdict |
|---|---|---|
| D1 | `QS.PressureData.HasConicTypeOn`, `QS/Defs/PressureConic.lean` | **FAITHFUL** |
| D2 | `QS.PressureData.HasLowerWaveOn`, same file | **FAITHFUL** |
| 26C | `QS.ThirdSpeedExclusion`, `QS/Statements/ThirdSpeedExclusion.lean` | **FAITHFUL** |

No Lean edit is needed.

- **Link lemma.** `hasConicOn_iff` (`QS/Lib/ConicType.lean`) is proved, with the three standard axioms. It says
  `d.HasConicOn J a A ω l₀ ↔ (a = 1 ∨ a = 2) ∧ d.HasConicTypeOn J a A ω l₀`, which is the page's "for a = 1, 2
  this is precisely 22's conic".
- **Witness.** The English P4 witness is correct. The lane's generator reproduces its output, and I confirmed it
  exactly with a second engine built from the Lean definitions (below).

Hashes of the reviewed files:

| file | sha256 |
|---|---|
| `lean-pressure/QS/Defs/PressureConic.lean` | `5fe1fd680ab537dcce0f2b77aed1be8033629b5ab624e4076116746e74db5c44` |
| `lean-pressure/QS/Statements/ThirdSpeedExclusion.lean` | `b373230db6302085bc75284ce5e28cf242783f327c30f8a575943473683307b2` |
| `lean-pressure/QS/Lib/ConicType.lean` | `e3bce1d047fde29864804ec58947f9b30ee30aa66e99c349d5deab011eb512ef` |
| `lean-pressure/statements/ThirdSpeedExclusion.md` | `332ced2629d2b30951685c496a1f950000b046783c29126f44b6982375967fa1` |

## Important

1. **The proof of 26C must carry B₀₃.** The Lean statement leaves B₀₃ free, as X158 C does. X313's integer
   certificate for this case "takes B₀₃ = 0" ([certificates.md](../../X313/certificates.md), line 36). In my
   runs B₀₃ touches only pivots: the P4 rows force B₂₁ = B₀₃, the P5 rows force B₂₁ = 2B₃₁ and B₁₃ = B₃₁, and
   the nine relations left after the pivots do not contain it (exact at (A, ω) = (17/8, 1),
   [conic_p5_relations.txt](referee/conic_p5_relations.txt); the other eight samples have the same rank and
   monomial count). So the final elimination should be reusable and only the lower pivots change, as X325's notes
   say. This is a CLAIM from sample points; the proof writer should confirm it before reusing the certificate.
2. **`0 < U² + V²` is not needed for truth.** The P5 rows force `U = 0`, `V = 4ω³/243` (X158 C, pivots; X313
   REVIEW line 109; my runs at nine pairs (A, ω), three of them in [conic_p5.txt](referee/conic_p5.txt)). So P5
   fails for the zero wave as well. The hypothesis is the source's "index three active" and is harmless. The
   proof will derive this value anyway.
3. **D2 stops at degree three.** This matches X313. What 19π needs for the quartic pairs is in "Other lanes".

## Comparison

Read for this phase: `rules/COMMON.md`, `lean/README.md`, `lean-pressure/README.md`, `rules/lean/STATEMENT_LANE.md`,
X325's brief and notes (there is no `result.md` yet), the page `lean-pressure/statements/ThirdSpeedExclusion.md`,
the two register rows, X313's three statement drafts, its route (the 26C lines), REVIEW and the 26C lines of
its certificates, the plan §3, X158 `conics.md` lines 1–127 with its REVIEW lines 226–244, graph entry ad58b373,
and the sections of the pages of 20, 26 and 29 that the page cites.

The sources, in short:

- **Conic of type a** (X313 ProjectedPressureRows, "A conic of type a"; X313 REVIEW lines 15–22): for
  `a ∈ {1, 2, 4/3}`, `ω = n/a`, constants `A > 1`, `l₀`, and on a nonempty open subinterval
  `K = A + √(A²−1) cos(2ω(l−l₀))`, `σ = D log k/ω`, `τ = I + (1−a)Aω − ω/K`.
- **Allowed wave** (same place): `Z = K − A − i·kDk/ω`; `(U₀+iV₀)Z` at (2,2) for a = 1, at (3,1) for a = 2,
  `(U₀+iV₀)Z²` at (3,3) for a = 4/3; all other lower pairs vanish; both constants may be zero; quartics keep the
  common interval rule.
- **26C** (X313 ClockAndCubicP5): "There is no type 4/3 solution of P5 on a nonempty open interval with both
  earlier degrees particular, index three active, index one absent in degree three and j₂ = 0. This is X158 C,
  only its first case."
- **Plan §3**: the rows D1, D2 and 26C, with the same content.

Every difference between source (S), page (E) and Lean (L):

| # | Item | Difference | Class | Flagged by the lane |
|---|---|---|---|---|
| 1 | D1 | S defines `ω = n/a`. E and L take `ω ≠ 0` as a constant with `n = aω`. | harmless (equivalent; the frozen `HasConicOn` does the same) | page states it |
| 2 | D1 | S: on a nonempty open subinterval. L: on any set `J`; openness and nonemptiness come from the statement that uses it. | harmless (as `HasConicOn`) | no |
| 3 | D1 | S: `σ = D log k/ω`. L: `(deriv k / k)/ω`. | none for `k > 0` smooth | – |
| 4 | D1, D2 | L alone has no `k > 0`, no smoothness, and D2 alone no `ω ≠ 0` and no conic. Junk is possible in the bare definitions. | harmless: 26C supplies `RegularOn` and D1 with the same `A, ω`; later users must do the same | no |
| 5 | D2 | S: `Z = K − A − ib`, `b = kDk/ω`. L: `ξ = K − A`, `η = −k k′/ω`, pair `= (U+iV)(ξ+iη)^p` in real and imaginary parts. | none | – |
| 6 | D2 | S gives the form of the quartic pairs for a = 1, 2. E and L leave quartics outside D2. | harmless for 26C; see "Other lanes" for 19π | yes (page, docstring) |
| 7 | 26C | S (X313 page) stands under the common data: B₀₃ = 0, g > 0, selection rule. S (X158 C, the proof) keeps B₀₃ free and uses j₂ = j₄ = 0 only. E and L: regular data and j₂ = 0. | ambiguity 1 | yes (page, notes) |
| 8 | 26C | X158's computation sets j₄ = 0. L leaves j₄ free. | harmless: P5 does not read j₄ (exact on random regular data, [dep.txt](referee/dep.txt)); X313 REVIEW line 39: "needs only j₂ = 0" | yes (page) |
| 9 | 26C | S does not say that the (3,3) pair has the form `(U+iV)Z²`. L assumes it through D2. | harmless: on an interval transport gives exactly this form, with `(U,V) ↦` amplitude a bijection (page; back-translation §4) | yes (page) |
| 10 | 26C | "index three active" is `0 < U² + V²` in E and L. Not needed for truth. | ambiguity 2 | no |
| 11 | 26C | S: nonempty open interval. L: `J.Nonempty`, `IsPreconnected J`, and `IsOpen J` inside `RegularOn`. | none (`IsPreconnected` is redundant but harmless; the frozen 26 has the same shape) | – |
| 12 | witness | S has no witness for 26C. E adds a P4 witness. | addition, verified | – |

Points that agree after checking, because an error here would be silent:

- **Orientation of the wave.** `RegularOn` forces `(a₃₃ + i b₃₃)′ = 3n i (a₃₃ + i b₃₃)`, and `(ξ + iη)²` rotates
  at `4ω = 3n` with the sign of `η` used in D2. With the other sign the hypotheses would force `U = V = 0`.
  The same holds for a = 1 at (2,2) and a = 2 at (3,1).
- **Normalisation of the wave.** My engine, built from the Lean definitions, gets `U = 0`, `V = 4ω³/243` from the
  P5 rows. X158 C gets `a_C = 0`, `b_C = 4W³/243` from its own reconstruction. So D2's `(U, V)` is X158's
  `(a_C, b_C)`, with the same `Z`.
- **Indices of the strength coefficients.** The witness values vanish exactly only with `b i j` on `u^i v^j`,
  the reading I used.
- **`4 / 3`** is real division in all three places, and only the third branch of D2 is live at 4/3
  ([readings.lean](referee/readings.lean), checked by Lean).

## Ambiguities for the user

1. **The data of 26C.** Reading (a): regular data and j₂ = 0, with B₀₃, g, j₄ and the selection rule free (Lean;
   X158 C; the plan's row). Reading (b): X313's common data with `CompatibleOn`. The lane chose (a) and flagged it.
   **Recommendation: keep (a).** It is what the accepted proof shows (X158 REVIEW 226–244, "after restoring the
   free c₀₃"; X313 REVIEW line 39, "needs only j₂ = 0"), and 26′ can supply either.
2. **Activity in 26C.** Reading (a): keep `0 < U² + V²` (X313's wording). Reading (b): drop it, since P5 forces
   a nonzero wave. **Recommendation: keep (a).** It is faithful and is all 26′ uses; the zero-wave case is also
   covered by the frozen 22.
3. **Quartics and D2.** Reading (a): D2 as written, through degree three (X313's table). Reading (b): D2 extended
   by the quartic amplitudes for types 1 and 2. **Recommendation: freeze (a)**, and give 19π the quartic form by
   a lemma or a companion definition in a new file.

## The check

A full `check.sh` was not run (the local cache lacks 25's clock modules). Instead:

- **Build.** `SW_MEM_GB=3 swarm/sw lean-pressure ORCH lake build QS.Defs.PressureConic
  QS.Statements.ThirdSpeedExclusion QS.Lib.ConicType QS.Proofs.ThirdSpeedExclusion`: completed, 4595 jobs. The
  only warning is the requested placeholder `ThirdSpeedExclusion.proof := sorry`. [lean.txt](referee/lean.txt)
- **Axioms.** `hasConicOn_iff`, `HasConicTypeOn`, `HasLowerWaveOn`, `ThirdSpeedExclusion`: `propext`,
  `Classical.choice`, `Quot.sound`. `ThirdSpeedExclusion.proof`: these and `sorryAx`. There is no Lean witness in
  this batch (the brief asks for English witnesses for now), so there was none to print.
- **Register and forbidden constructs** (steps 1 and 2 of `check.py`, on the files on disk): 409 rows, 193 frozen,
  all frozen hashes match, 4776 project files, 0 failures, 0 forbidden hits. Both new files have a `draft X325`
  row. The statement imports seven frozen definition files, all with matching hashes.
  [check_steps.txt](referee/check_steps.txt)
- **Blind packet.** It equals the two Lean files with comments removed.
- **Witness, generator.** `third_witness.py` rerun: the 19 lines are identical to the committed
  `third_witness.txt`, sha256 `4fb0d208…27ddeb3d0`. The review copy has no `.venv`, so I ran it with the main
  checkout's `swarm/sw`; the imported trees `swarm/X158`, `X151`, `X87` and `qslib` are identical there.
  [third_witness_rerun.txt](referee/third_witness_rerun.txt)
- **Witness, second engine (exact).** [qs.py](referee/qs.py) re-implements the packet's definitions literally;
  [dring.py](referee/dring.py) models the conic as `F[k, 1/k, w]/(w² = ω²(2A − k² − k⁻²))` over `F = ℚ(ω)`,
  `ω⁴ = 729·89/(16·101)`. At the page's values (`A = √(101/89)`, `ω = √(27/(4A))`, `U = V = 1`, the six
  profile numbers): the mode equation for (3,3) and Riccati hold, `Q₂ = C₃₂ = Q₃ = 0` exactly, and
  `C₄₂, C₄₃, Q₄` are nonzero. [witness.txt](referee/witness.txt)
- **Does the witness test the hypotheses?** It satisfies every hypothesis of 26C on `J = ℝ` and also P4. So the
  hypotheses are consistent, and `¬P5` cannot be improved to `¬P4`. It also satisfies X313's stricter common
  data (`g = 1/n` gives `gn = 1`, `B₀₃ = 0`, `j₂ = j₄ = 0`). The page's pointers for the other types exist (26,
  witness 2; 29, witness 2). No witness tests whether `j₂ = 0` is needed; the source does not claim it is.
- **The engine itself** reproduces every field of the frozen `Pressure.HasIncrementsOn` on random regular data,
  exactly. [generic.txt](referee/generic.txt)

Evidence levels: the witness is **exact**, by two engines that share no code. The forced wave and the role of
B₀₃ are **CLAIM** on my side (exact arithmetic, but at sample points); the forced wave is ACCEPTED in X158.

Optional edit to the page, not a condition: in "Witnesses", name the generator beside its output, for example
"([generator](../../swarm/X325/third_witness.py), `swarm/sw run X325 swarm/X325/third_witness.py`, sha256
`4fb0d208…`)".

## Other lanes and the graph

Nothing changes in the graph. ad58b373 already holds X158 C.

**X324 (NL1, 19π).** D1 and D2 fit.
- 19π lives on conics of type 1 or 2. Use D1 with `a = 1 ∨ a = 2`, or the frozen `HasConicOn` through
  `hasConicOn_iff`.
- D2 gives the lower wave with `(U, V)` possibly zero, and "all other pairs through degree three vanish", as
  X313's table does.
- **D2 does not describe the quartic pairs.** 19π needs them: a slot representation of `Q d 5`, `C d 5 2`,
  `C d 5 3` in `K, b` exists only once (4,2) and (4,4) are written as `(a*_m + i b*_m) Z^{am/2}`, m = 2, 4
  (`Z, Z²` for a = 1; `Z², Z⁴` for a = 2). This follows from `RegularOn`, D1 and `J` an interval: each pair
  solves `z′ = i m n z`, and `Z^{am/2}` solves the same equation and never vanishes.
- So D2 can be frozen now. X324 either proves that form as a lemma (enough if 19π's numbers H, L, B do not name
  the quartic amplitudes, as X313 says: "unchanged by erasing … both quartic oscillators"), or adds a companion
  definition in a new file if the statement must name them. For a = 4/3 there is no such form (`am/2` is not an
  integer), in line with X313.
- D2 does not contain D1. Every statement must pass the same `a, A, ω` to both, as 26C does.

**M329 (NL2, 25 at P5).** D1 and D2 fit the interval forms.
- 25E returns type 1 with an active (2,2) pair: D1 and D2 at `a = 1` with `0 < U² + V²`. On a conic,
  `p_d = (1−a) Dk/k` and `Y = (1−a) ω (A − 1/K)`, so `p_d = Y = 0` is exactly `a = 1`.
- 25C returns `(a, m) = (4/3, 3)` or `(2, 1)`: D1 and D2 at `a = 4/3` or `a = 2` with `0 < U² + V²`. This is the
  input of 26C.
- 26′ returns a type 2 subarc with an active (3,1) wave, and (3,3) absent on the whole interval: D1 and D2 at
  `a = 2` on the subarc, plus `AbsentOn J 3 3`.
- D1 and D2 are predicates on a set of real points. A Taylor statement at one center (X313's stronger form of
  25E and 25C) cannot use them directly; it needs series identities, or a conic on a neighbourhood.
- 25C's identities `(DK)² = 4ω²(2AK − K² − 1)`, `D²K = 4ω²(A − K)` are not D1 itself. A lemma must turn them
  into the cosine form with `A > 1`, `l₀`.

**The proof of 26C.** See Important 1. Also useful there:
- P5 does not read the quartic pairs, j₄, I₆, pp4, the degree-five strength or g; the P4 rows do not read the
  cubic pairs ([dep.txt](referee/dep.txt)).
- In my runs `Q₂ ≡ 0` forces B₁₁ = 0 and B₀₂ = B₂₀ − 1/4, and the P4 rows force B₂₁ = B₀₃ and
  B₁₂ = B₃₀ − 1/16. The witness has these values.
- P4 alone is solvable only on a curve in the (A, ω) plane (no solution at 31 sampled pairs,
  [conic_p4.txt](referee/conic_p4.txt) has three). X158's `Hω² = 27/4` holds, to the accuracy I have, at the
  point I located numerically (A ≈ 4.92 for ω = 1), and exactly at the witness.

**The orchestrator.**
- `swarm/sw run` fails in the review copy (no `.venv`, exit 127). `swarm/sw lean-pressure` works there.
- In the blind phase I ran my Python directly, not through `swarm/sw run`: I had been told not to read
  `rules/COMMON.md` yet. The runs were small (pure Python, up to twelve at once for about two minutes). Everything
  in this phase went through `swarm/sw`.
- When X325 writes `result.md`, it should carry the junk-value account (STATEMENT_LANE). Back-translation §8
  has one.

## Not checked

- The full `check.sh`, and the comparator.
- The truth of 26C. I did not redo X158 C's elimination. I reproduced its pivots and its P4 algebra as described
  and found no parameter values at which P5 holds.
- Whether the exclusion survives `j₂ ≠ 0`.
