# X92 careful statement review: (N) and its definitions

Referee: careful statement referee (Claude Opus 5.5), `rules/lean/STATEMENT_REFEREE_CAREFUL.md`. Wed 9 Dec 2026,
09:37-09:47 EST (`date`). Lane commit reviewed: 486b4a2 (branch `X92`). Files: `review/back_translation.md` (blind,
09:40), `review/equivalence.md` and `review/Equiv.lean` (the comparison with X90), `review/blind/` (the packet).

## Verdicts

| Statement / definition | Verdict |
|---|---|
| `QS.N` (`Statements/N.lean`) | **FAITHFUL** |
| `QS.N_witness_pair` | **FAITHFUL** |
| `QS.N_witness_elliptic` | **FAITHFUL** |
| `QS.N_witness_elliptic_vacuum` | **FAITHFUL** |
| `Defs/Space.lean` (`E3`, `cross`, `partialCoord`, `div`, `curl`) | **FAITHFUL** |
| `Defs/Curves.lean` (`ClosedCurve`, `tangentLine`, `normalPlane`) | **FAITHFUL** |
| `Defs/Pairs.lean` (`PairConditions`, `IsPair`, `axisBeta`, `EllipticAt`) | **FAITHFUL** |
| `lean/statements/N.md` | agrees with the Lean and with the source; no correction |

No edit is required. One optional edit, below.

**`QS.N` in plain words** (blind, `review/back_translation.md`): for every closed embedded regular C¹ curve Γ, open
U ⊇ Γ, B ∈ C^∞(U), u ∈ C¹(U) with curl B = 0, div B = 0, div u = 0, [u, B] = 0, u·B = 1 on U, and B ≠ 0, B tangent,
u ∥ B on Γ, the form v ↦ ⟨D(B × u)(p)v, v⟩ is definite on the normal plane at no point p of Γ. This is M156 §0,
Corollary 2 in its one-point form with B ∈ C^∞ for C^6 and without the premise (T) at h_F ≠ 0, as the user decided.

Points checked:
- No junk value enters: every `fderiv` (in div, curl, the bracket, β) is taken at a point of the open U where B and u
  are C¹ (k ≥ 1), so differentiable; `deriv γ` is that of a C¹ map; γ' ≠ 0 makes the tangent a line and the normal
  space a plane; `E3` has the Euclidean inner product; `∞` is C^∞, not ω (`#print` with `pp.notation false`).
- The hypotheses can be met (`N_witness_pair`, proved). Not trivially true: each of curl B = 0 and [u, B] = 0 is needed
  (the two elliptic witnesses, proved); there is no pointwise contradiction at the axis (on Γ the trace of β on the
  normal plane is div(B × u) = −B·curl u, not fixed by the local conditions). Closedness is what makes (N) true: for the
  straight axis, B = e_z, u = e_z + (−y, x, 0) meet every local condition and β = −Id on the normal plane. So `QS.N`
  is a global statement, as it should be.
- B ≠ 0 on Γ is implied by u·B = 1: a harmless redundancy, also in the source.
- The parameter k (C^k with `1 ≤ k` a field of the pair) makes the later Weyl step read
  `IsPair 1 Γ U B u → IsPair ∞ Γ U B u`, as the user wanted.

## Source, `N.md`, `result.md` and the Lean: the differences

| Difference | Kind | Flagged by the lane |
|---|---|---|
| Source pair has B ∈ C^k, k ≥ 2, Cor. 2 k = 6; Lean has a parameter k ≥ 1, all four statements at k = ∞, u C¹ | harmless (the user's decision); `QS.N` is formally weaker than Cor. 2, recovered through Weyl later | yes (result.md, "Regularity") |
| Cor. 2 assumes (T) at h_F ≠ 0; `QS.N` is unconditional | harmless (the user's decision) | yes ("Logical scope") |
| Graph / M126 ask definiteness along all of Γ; `QS.N` excludes even one point | harmless (the user's decision; stronger) | yes ("Location of definiteness") |
| Ellipticity through β_p, not the Hessian of a primitive ψ | harmless (the user's decision; equal where ψ exists) | yes ("Meaning of definiteness") |
| "Embedded closed C¹ curve" vs a regular C¹ periodic parametrization injective on [0, L) | harmless (representation; the source needs tangent lines and normal planes, so a regular curve) | yes ("Representations") |
| Elliptic witness: drops curl B = 0, asks nonzero curl somewhere in U | the lane's choice, allowed by the brief | yes (result.md table) |

No error. `N.md` describes the same objects as the Lean (curve, U, pair at k ≥ 1, β_p, one sign for the whole punctured
plane, (N) at k = ∞, the three examples).

## Optional edit (not required)

`QS.N_witness_elliptic` asks `∃ x ∈ U, E3.curl B x ≠ 0`. Its example has curl (0, 3, 0) at the elliptic point itself
(N.md says so), and X90's version of this witness asks exactly that. If the user wants the witness to say that
ellipticity is compatible with current on the axis (the tokamak situation), replace in
`lean/QS/Statements/N_witness_elliptic.lean`

```lean
    (∀ x ∈ U, VectorField.lieBracket ℝ u B x = 0) ∧
    (∃ x ∈ U, E3.curl B x ≠ 0) ∧ ∃ t : ℝ, EllipticAt Γ B u t
```
by
```lean
    (∀ x ∈ U, VectorField.lieBracket ℝ u B x = 0) ∧
    ∃ t : ℝ, E3.curl B (Γ.point t) ≠ 0 ∧ EllipticAt Γ B u t
```
and add to `QS/Proofs/NCircle.lean` the lemma `curl_nonzero_at_axis` of `review/equivalence.md` (checked in the
scratch worktree), with the proof term in `Proofs/N_witness_elliptic.lean` becoming
`⟨circle, domain, magnetic 1, generator 0, conditions 1 0 (by norm_num), commute 1, 0, curl_nonzero_at_axis,
elliptic 1 0 (by norm_num)⟩`. Edited statement, lemma and proof built in the scratch worktree `X92eq` (then reverted
there). Either form tests that curl B = 0 cannot be dropped; the present one is faithful.

## Ambiguities for the user

- Elliptic witness: nonzero curl somewhere in U (X92, present) or at the elliptic point of Γ (X90; the optional edit).
  Recommendation: keep X92's form unless the stronger message is wanted; nothing downstream depends on it.

No other ambiguity: the regularity, the unconditional form, the one-point form and β_p were decided by the user.

## The check

`swarm/sw lean X92 lean/check.sh` on 486b4a2 (09:42): **PASS**. 15 register rows, 0 forbidden constructs, build exit
0, 888 declarations audited with the allowed axioms. `QS.N_witness_pair.proof`, `QS.N_witness_elliptic.proof`,
`QS.N_witness_elliptic_vacuum.proof`: proved (all from `Proofs/NCircle.lean`: unit circle, U = {x² + y² > 0},
B = K/s + a w, u = K + b w, β at (1, 0, 0) equal to (a − b)(2v_x² + v_z²)); `QS.N.proof`: the assigned `sorry`.
The witnesses test what they should: the hypotheses can be met; each of the two field equations is needed. No data.

## Comparison with X90 (`review/equivalence.md`, `review/Equiv.lean`)

X90's definitions and statements, copied into the scratch worktree `~/Code/mhd_wt/X92eq` under `QS.X90`:
**`QS.N ↔ QS.X90.N` proved in Lean, no `sorry`, standard axioms only** (`QS.Equiv.N_iff`). The two formalizations
differ only in names and in how the pair structure is split; div, curl, cross product, normal plane, β and
`EllipticAt` agree by `rfl`, the pair conditions field by field. Witnesses: pair and elliptic-vacuum equivalent (↔ in
Lean); X90's elliptic witness (curl ≠ 0 at the elliptic point of Γ) implies X92's (curl ≠ 0 somewhere in U), and X92's
example satisfies X90's form too (proved). **No difference of meaning.**

## For the graph and other lanes

Nothing changes the graph. The independent redo agrees with X90 exactly, so the two FAITHFUL reviews of X90 and this one
support the same proposition; either version can be merged, and X90 can stay superseded.
