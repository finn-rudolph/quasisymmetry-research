# M237 result · 41 `AngularRigidity` assembled

No GAP. No mathematical issue. No change to a frozen statement proposed.

## Status

| Statement | Status |
|---|---|
| `QS.angularRigidity_of_parts : RegularAngularAction → CoreActionExtension → PrimitiveRanks → ZeroHessianCircle → RankOneCircle → DefiniteCircle → CircleRotation → PropagateRotation → AngularRigidity` | **proved**, axioms `propext`, `Classical.choice`, `Quot.sound` only (`#print axioms`) |
| `QS.angularRigidity_of_parts_union` (same antecedents, second route) | **proved**, same three axioms |
| `QS.AngularRigidity.proof` | proved except for the open inputs below: it is `angularRigidity_of_parts` applied to the proofs of 02, 05, 06, 11, 16, 30, 40, 35. **No new `sorry` lemma.** |

`swarm/sw lean-pressure M237 check.sh` passes on the last commit: 173 rows, 136 frozen, 0 forbidden hits, full
build, axiom audit. No frozen file and no other lane's file was touched.

### Exactly which open statements remain

The check's status row for `QS.AngularRigidity.proof` lists 16 constants. By input:

| Input | Status in this tree | Open constants it brings into 41 |
|---|---|---|
| 02 `RegularAngularAction` | proved | none |
| 05 `CoreActionExtension` | proved | none |
| 06 `PrimitiveRanks` | proved | none |
| 11 `ZeroHessianCircle` (rank 0) | reduced to 08, 09, 10 | `QS.ZeroMoment.trace_core`, `first_moment`, `second_moment` (X156 (3) and both rows of (8), via 09 `ZeroHessianMoments`); `QS.MomentField.exists_puiseux_coef` (Puiseux coefficients, via 10 `PeriodicMomentRigidity`) |
| 16 `RankOneCircle` (rank 1) | reduced to 12–15 | `QS.RankDisk.exists_gauged_disk`, `row_one`, `reconstructed`, `rows` (12: construction of the gauged disk and the curl rows); `QS.RankTransverse.movingInvariants`, `constantInvariants` (13: the two local steps of X157); `QS.BinormalMixedRigidity` (14), `QS.BinormalSliceRigidity` (15) |
| 30 `DefiniteCircle` (rank 2) | whole `sorry` | `QS.DefiniteCircle` |
| 40 `CircleRotation` | whole `sorry` | `QS.CircleRotation` |
| 35 `PropagateRotation` | reduced to 33, 34 (M235) | `QS.NonzeroPairingJoin` (33), `QS.ZeroPairingJoin` (34) |

How each is used, and what it needs to deliver to 41:

- **11, 16, 30** are used once each, in `AngularAssembly.axisCircle`, as the three cases of the signature
  rank `d ∈ {0, 1, 2}` from 06. All three are needed, since the rank is not known in advance. 41 uses
  **only** `IsAxisCircle Γ o e κ⁻¹` from each. The curve `η`, the constant Frenet data and 11's current
  clause are discarded. Each is applied to the core data produced by 05, with the signature (`d`, `σ`) of 06.
- **40** is used once, in `AngularAssembly.localThenPropagate`, with the same core data and the circle from
  the branch. 41 uses `n = ±e`, `IsBandInterval I (I ∩ Iio t₀)`, `K = R` on `Γ` and the shell
  `MatchesRotationOn (U \ Γ) s (I ∩ Iio t₀) K o n`. It does **not** use `t₀ ∈ I` or the openness of the tube.
- **35** is used once, on `U \ Γ` with `core.extended.regular` and 40's shell and interval. Route 1 uses its
  first conjunct (agreement on every level of `I`), route 2 its second (the band symmetry).
- **33, 34** enter only through 35 (M235: `PropagateRotation.proof = propagateRotation_of_joins …`).

## Route

Files (all new, in `lean-pressure/`):

- `QS/Proofs/AngularAssembly.lean`: `coreData`, `axisCircle`, `localThenPropagate`, `eqOn_solid`,
  `rotation`, `rotationUnion`, `strong`, `angularRigidity_of_parts`, `angularRigidity_of_parts_union`.
- `QS/Proofs/AngularAssemblyAxis.lean`: the axis part and the union, independent of 02–40:
  `rotateVector_cross`, `rotateVector_smul`, `rotationField_rotatePoint`, `flow_eq_rotatePoint_on`,
  `image_axis`, `axis_symmetry`, `symmetry_union`.
- `QS/Proofs/AngularRigidity.lean`: `AngularRigidity.proof` applies the implication to the eight proof terms.

Steps, for a filling `fill`:

1. **02**: `fill.isRegularBand` (M235) and `fill.angular` are its hypotheses on `U \ Γ`. This gives
   `Φ, K, Ψ, A, a` with `IsRegularAngularAction (U \ Γ) …`.
2. **05** on that action gives `HasCoreData U Γ B p s I Φ' K' Ψ' (εA) (εa) F₀ A₀ Ψ₀`. From here on only
   these core data are used.
3. **06** on the core data gives `HasPrimitiveSignature Γ K' Ψ' d σ`. `sig.cases` splits `d = 0, 1, 2`.
   **11 / 16 / 30** with that signature give `IsAxisCircle Γ o e κ⁻¹`. (`0 < κ⁻¹` is part of
   `IsAxisCircle`, so the junk value `0⁻¹ = 0` cannot occur.)
4. **40** on the same core data and circle gives `n = ±e` and the rest. `IsAxisCircle.neg`
   (CoreRotationBasics) gives `IsAxisCircle Γ o n r` in the case `n = -e`. This is the symmetry of the
   presentation of the axis.
5. **35** with `D = I ∩ Iio t₀` taken from 40 (no new shell is needed) and the same `o, n`.
6. **The solid, two routes.**
   - *Route 1* (M235's, main): `K = R` on `Γ` (40) and on every level (35). Since `s '' (U \ Γ) = I`, this
     is `K = R` on all of `U`. `flow_eq_rotatePoint` on `IsFreeCircleAction U` gives `Φ_v = T_v` on `U`.
     `isRotationSymmetry_of_core` (PropagateCore) then gives `T_v U = U`, `B ∘ T_v = Q_v B` on `U`
     (`field_invariant` of the core data, `Γ` included) and `T_v` of every level. The axis symmetry
     `T_v Γ = Γ` follows from the core orbit (`image_axis`).
   - *Route 2* (X185, application step 6): the band symmetry `IsRotationSymmetry (U \ Γ) ∅` of 35, joined
     (`symmetry_union`) with the axis symmetry. `axis_symmetry` uses only `K = R` on `Γ`, the core orbit,
     the velocity and identity of the action, and `K = (A₀/F₀) B` on `Γ`. ODE uniqueness **along the
     orbit**, with no open set, gives `Φ_v = T_v` on `Γ`, hence `T_v Γ = Γ`. Further `A₀/F₀ ≠ 0`, since
     `K ≠ 0`, so `B = (A₀/F₀)⁻¹ R` on `Γ`. Finally `R(T_v x) = Q_v R(x)`, because `Q_v(e × y) = e × Q_v y`
     for every `e`.

   Route 1 gives the stronger internal form `AngularAssembly.strong`: core data whose `K` is the rotation
   field on all of `U` and whose action is the rotation on `U` (companion 41's "identifying K on the whole
   filling", which 43 needs).

## Where the route departs from the source

- **The tube.** X185 step 5 saturates 40's neighbourhood through `shrinking` and then uses 35. Statement 40
  already returns the band interval `I ∩ Iio t₀` and the shell on it, so 35 is applied directly. The openness
  of `Γ ∪ {s < t₀}` and `t₀ ∈ I` in 40 are not needed by 41. M235's `eqOn_and_symmetry_of_tube`, which uses
  them, is not on the path.
- **The axis.** X185 step 6 has the rotation "preserve the circle" by geometry. Route 2 obtains `T_v Γ = Γ`
  from the core orbit and ODE uniqueness on the orbit instead. That needs no norm or inner-product
  identities for `Q_v`. Route 1 does not need step 6 at all.

## Proposed changes to frozen statements

None.

## Noticed

- **Unused conclusions.** From the inputs, 41 does not use: 02's reversed orientation; 05's `ε`, its
  agreement clauses and `HasCoreProducts`; 06's Hamiltonian projection, core estimates and rank-branch data;
  11's current clause; the Frenet curve of 11, 16 and 30; 40's `t₀ ∈ I` and its open tube. Route 2 also needs
  neither 35's agreement conjunct nor `HasCoreData.field_invariant`. Route 1 needs neither 35's symmetry
  conjunct nor the generator clause.
- **Reusable lemmas.**
  - `AngularAssembly.strong` gives `K = R` and `Φ_v = T_v` on all of `U`, for 43 and 44.
  - `axis_symmetry`: from core data and `K = R` on `Γ` alone, `T_v Γ = Γ` and `B` on `Γ` is equivariant.
  - `flow_eq_rotatePoint_on`: flow equals rotation on any invariant set, open or not.
  - `rotateVector_cross` holds for every `e`, not only unit ones.
- **Where the remaining work is.** 41 is now a pure assembly: once 11, 16, 30, 40, 33 and 34 are closed, 41
  is closed with no further work here.

## Process

- The Write tool was refused in this session (as for M235), so new files were written with shell heredocs.
  The Edit tool worked.
- A status line in NOTES.md carried a wrong clock time ("16:10" at about 15:40). Later lines use `date`.
