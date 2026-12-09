# X92 against X90: an independent formalization of (N), compared in Lean

Wed 9 Dec 2026, 09:43-09:46 EST (`date`). Done after `back_translation.md` (09:40) was written; nothing of X90 was read
before.

## Setup

- X92: commit 486b4a2 (`~/Code/mhd_wt/X92`). The scratch worktree `~/Code/mhd_wt/X92eq` is detached at 486b4a2; its
  `QS/Defs/{Space,Curves,Pairs}.lean` and `QS/Statements/N*.lean` are byte-identical to X92's (`cmp`).
- X90: the uncommitted working-tree files of `~/Code/mhd_wt/X90/lean/QS/` (read only), copied into
  `X92eq/lean/QS/X90/` with `namespace QS` → `namespace QS.X90`, `QS.CircleWitness` → `QS.X90.CircleWitness`,
  `public import QS.Defs.` → `public import QS.X90.Defs.`, nothing else (checked: each copy, with `QS.X90` mapped
  back to `QS`, equals its original). sha256 of the originals:

  | X90 file | sha256 |
  |---|---|
  | `Defs/Space.lean` | `1756181970ea28d90d5368247dd6a12bc9ffe577db7ac1bbeae686047fcb67bc` |
  | `Defs/Curves.lean` | `580310554277b8f46fd5fe25db79ea46f8354ae50aff5e2cdb3c98267416c089` |
  | `Defs/Pairs.lean` | `19bc5e11007f569f772874397130a105f99a0fa137472ee152f57d6f871bd852` |
  | `Defs/CircularFields.lean` | `b32835669c1a3b8e5d28413fd7aed478231a6981b353af521958cdbf6d98f409` |
  | `Statements/N.lean` | `6959fc39bd1d27ac838f96e6f4932a857d8ff4b7fab9bcce150cfb5ca75134f7` |
  | `Statements/N_witness_pair.lean` | `9b04a52ad8f722fd9271d9128f85da7c09c15c0da3fe7a1f17e572befd5c5051` |
  | `Statements/N_witness_elliptic.lean` | `6d2b130c092c743cd25bf1667bd5576f9f51d9dfab6241df908101c2d98570df` |
  | `Statements/N_witness_elliptic_vacuum.lean` | `e297891962ebca542a61c485aa54cb0f5d304f7fc445907d51343f6aba49256b` |

- The proofs: `X92eq/lean/QS/X90/Equiv.lean`, copied to `review/Equiv.lean` (sha256
  `ab0c2d1b3dd29e3901f6e46e24741303c15eebd33cfc7f96d1ccef78a72e98b5`). Built with
  `cd ~/Code/mhd_wt/X92eq && swarm/sw lean X92 lake build QS.X90.Equiv`: success. `#print axioms` of every theorem in
  it: `propext, Classical.choice, Quot.sound`; no `sorry`.
- One helper lemma was added to `X92eq/lean/QS/Proofs/NCircle.lean` (scratch only, not proposed for X92), used only by
  the last theorem below:

  ```lean
  public theorem curl_nonzero_at_axis : E3.curl (magnetic 1) (circle.point 0) ≠ 0 := by
    have hp : circle.point 0 ∈ domain := by
      change 0 < radiusSq (point 0)
      simp [radiusSq_point]
    rw [curl_magnetic 1 hp]
    intro heq
    have h := congrArg (fun v : E3 ↦ v 1) heq
    simp [circle, point, vec] at h
  ```

## Result: `QS.N ↔ QS.X90.N`, proved

```lean
theorem QS.Equiv.N_iff : QS.N ↔ QS.X90.N
```

No `sorry`, no long argument: the two formalizations are the same mathematics, differing only in names and in how the
pair structure is split.

| Object | X92 | X90 | In Lean |
|---|---|---|---|
| ℝ³ | `QS.E3 := EuclideanSpace ℝ (Fin 3)` | the same | `rfl` |
| cross product | `E3.cross` = `toLp (crossProduct (ofLp v) (ofLp w))` | `cross`, the same | `rfl` |
| div | `Σ i, (fderiv F p e_i) i` (through `partialCoord`) | the same, written directly | `rfl` |
| curl | `toLp ![d 2 1 - d 1 2, …]`, `d c j = (fderiv F p e_j) c` | `!₂[d 1 2 - d 2 1, …]`, `d j = fderiv V p e_j` | `rfl` |
| closed curve | `ClosedCurve` (`point`, `embedded`, …) | `ClosedCurve` (`γ`, `injOn`, …), same 7 fields | `toX90`/`ofX90`, inverse by `rfl` |
| tangent line, normal plane | span of `deriv γ t`, its orthogonal | the same | `rfl` |
| pair | `PairConditions` (11 fields) + `curlB` + `commute` = `IsPair` | `SolenoidalAxisPair` (the same 11 fields) + `commute` = `PairAlongExceptCurl`, + `curlB` = `PairAlongExceptBracket`, both = `PairAlong` | `pairConditions_iff`, `isPair_iff` (field by field) |
| β | `axisBeta` = `⟪D(B×u)(p) v, w⟫` | `beta`, the same | `rfl` |
| ellipticity | `EllipticAt`: pos. or neg. definite on the normal plane | the same | `Iff.rfl` |
| (N) | `∀ Γ U B u, IsPair ∞ … → ∀ t, ¬ EllipticAt …` | `∀ Γ U B u, PairAlong ∞ … → ∀ t, ¬ EllipticAt …` | `N_iff` |

Both use `k : WithTop ℕ∞` with `1 ≤ k` a field, and `∞` = C^∞ (`open scoped ContDiff`).

## The witnesses

| Witness | X92 | X90 | In Lean |
|---|---|---|---|
| pair | `∃ Γ U B u, IsPair ∞ Γ U B u` | `∃ Γ U B u, PairAlong ∞ Γ U B u` | `N_witness_pair_iff` (↔) |
| elliptic vacuum | `PairConditions ∞` ∧ curl B = 0 on U ∧ ∃ x ∈ U, [u,B](x) ≠ 0 ∧ ∃ t, elliptic | `PairAlongExceptBracket ∞` ∧ ∃ p ∈ U, [u,B](p) ≠ 0 ∧ elliptic at t (t quantified first) | `N_witness_elliptic_vacuum_iff` (↔) |
| elliptic | `PairConditions ∞` ∧ [u,B] = 0 on U ∧ **∃ x ∈ U**, curl B(x) ≠ 0 ∧ ∃ t, elliptic at t | `PairAlongExceptCurl ∞` ∧ **curl B(γ(t)) ≠ 0** ∧ elliptic at t | `N_witness_elliptic_of_X90` (X90 → X92); `N_witness_elliptic_X90_iff` (X90 ↔ X92 with the curl clause moved to γ(t)) |

The one difference: X90's elliptic witness asks for nonzero curl **at the elliptic point of the curve**, X92's only
**somewhere in the neighbourhood**. X90's form is stronger and implies X92's. Both do their job (show that
curl B = 0 cannot be dropped from (N)); X90's says in addition that ellipticity is compatible with current on the
axis itself. X92's own example meets X90's stronger form: its curl is (0, 3, 0) at the elliptic point (1, 0, 0)
(`X90_N_witness_elliptic_of_X92_example : QS.X90.N_witness_elliptic`, from X92's `CircleExample` and the helper lemma
above). Both witness propositions are true (each lane proved its own), so as propositions they are equivalent; the
difference is one of how much each witness says, not an error in either.

## Verdict

**No difference of meaning between X92's `QS.N` and X90's `QS.N`: equivalent, proved in Lean without `sorry`.** The
pair and elliptic-vacuum witnesses are equivalent; X90's elliptic witness is a slightly stronger statement than X92's,
which X92's example also satisfies.
