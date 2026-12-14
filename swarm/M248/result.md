# M248 result: the planar meridian, statement 42 complete

GAP: none. No frozen statement or proved fact is affected. No mathematical issue found.

## Status

| Statement | Status |
|---|---|
| `QS.PreferredPlane_meridian` (`QS/Proofs/PreferredHelicity.lean`) | **proved**, by `QS.PlaneMeridian_plane` |
| `QS.PreferredHelicity.proof` (entry point for 42) | **proved**: no open dependencies |

`swarm/sw lean-pressure M248 check.sh` **PASS** on the files of commit `4b4f947`, with nothing uncommitted under
`lean-pressure/QS`. The status table reports `QS.PreferredHelicity.proof  frozen  proved`.
`#print axioms QS.PreferredHelicity.proof` gives `[propext, Classical.choice, Quot.sound]`. The package has no
`comparator.json`, so no comparator was run.

### Changes

- `QS/Proofs/PreferredHelicity.lean`: the `sorry` of `PreferredPlane_meridian` is replaced by
  `PlaneMeridian_plane hΩ h0 hσ hreg hconn hcpt hnhds`. The change also adds one import and updates two docstrings.
  The statement of the lemma is unchanged.
- New helper modules, 753 lines in total. The planar argument stays separate from the change of marking.
  - `QS/Proofs/PlaneMeridianLog.lean`: lemmas on continuous logarithms, `PlaneMeridian_two_loops` and
    `PlaneMeridian_no_log`.
  - `QS/Proofs/PlaneMeridianLocal.lean`: local path connectivity of the level curve via the implicit function
    theorem; path connectivity; frontier ⊆ level curve.
  - `QS/Proofs/PlaneMeridian.lean`: `PlaneMeridian_complex`, the lemma in `ℂ`, and `PlaneMeridian_plane`, its
    transport to `ℝ × ℝ` in exactly the form of the open lemma.
- No frozen module or other lane's work was touched. No new register rows are needed, since all files are in
  `QS/Proofs/`.

## The proof (departs from the referee's grid argument and from M238's Jordan-curve sketch)

Write L = {w ∈ Ω : σ w = t} and K = {0} ∪ {w ∈ Ω : σ w ≤ t}, transported to ℂ. Let L̃ = exp⁻¹(L) be the level
curve in the log plane. It is invariant under translation by 2πi. Fix z₀ ∈ L̃ and let

  S = {n ∈ ℤ : z₀ and z₀ + 2πi n are joined by a path in L̃}.

Translating paths by 2πi k shows that S is a subgroup of ℤ. **If 1 ∈ S**, a path Γ from z₀ to z₀ + 2πi in L̃
gives the loop h = exp ∘ Γ, reparametrised to [0, 2π], in L. It has argument a = Im Γ, so `HasWinding h 1`.
Suppose 1 ∉ S.

1. **S = 0.** The level curve is locally path connected, by the implicit function theorem
   (`PlaneMeridian_local`), and so it is path connected (`PlaneMeridian_joined`, from `hconn`). Lift a path from
   exp z₀ to ω ∈ L through exp. This gives a point g(ω) over ω joined to z₀ in L̃. The point is unique because
   S = 0. Near ω, g agrees with the branch g(ω) + log(ω'/ω): join ω' to ω inside L and the half-plane
   Re(ω'/ω) > 0, then map that path by the branch. So g is a continuous logarithm of the identity on L.
   **`PlaneMeridian_no_log`** shows this is impossible, because L ⊇ frontier K (`PlaneMeridian_frontier`), K is
   compact and 0 ∈ int K.
   - Extend g by Tietze to all of ℂ. Put u = e^g on K and u = z off K. This u is continuous and nonvanishing on
     ℂ, so it has a logarithm on ℂ (lifting on a simply connected space).
   - Then z has a logarithm on a large circle, which is absurd.
2. **n ∈ S with n ≥ 2** (take −n if needed; n = 1 is excluded). Let γ be a path in L̃ from z₀ to z₀ + 2πin and
   set A = exp(γ/n). This is a compact connected set, and the identity has no continuous logarithm on it: such a
   logarithm would lift exp(γ/n) to a path with the same endpoints, but γ/n gains 2πi. Let c = e^{2πi/n}.
   - If A ∩ cA ≠ ∅, then exp(γ(s)/n) = exp((γ(s') + 2πi)/n) for some s, s'. So γ(s) = γ(s') + 2πi(1 + nm) for
     some m, and therefore 1 + nm ∈ S. Hence 1 ∈ S, a contradiction.
   - Otherwise A and cA are disjoint, which **`PlaneMeridian_two_loops`** forbids.

**Two loops** (`PlaneMeridian_two_loops`): there are no compact connected A and |c| = 1 with A ∩ cA = ∅ such that
the identity has no continuous logarithm on A.

- For a closed set A, "z − p has a logarithm on A" is locally constant in p ∈ ℂ \ A (`PlaneMeridian_log_const`).
  This holds because a logarithm passes to any function within |f| of it (`PlaneMeridian_log_step`).
- Let U be the component of 0 in ℂ \ A and R = max_A |z|. Then U ⊆ {|z| < R}: from a point q of U with |q| ≥ R,
  the segment [q, 3q] avoids A, and z − 3q has a logarithm on A.
- cA is connected, disjoint from A and contains a point of modulus R, so it misses U. Symmetrically, A misses the
  component U' of 0 in ℂ \ cA.
- Hence U = U'. U is closed: a limit point lies outside A or outside cA, and in either case it lies in U = U'.
  So U is clopen, U = ℂ, which contradicts A ≠ ∅.

**Comparison with the sources.**
- M238 reduced to this lemma through Jordan-curve facts (a compact connected regular curve is a Jordan curve with
  winding ±1).
- The referee's direct argument uses a grid sum with vertex balance.
- Neither is formalized here. The route above needs only Tietze, covering-space lifting through exp, the implicit
  function theorem and connectedness arguments, all in Mathlib. The two cases (S = 0 and S = nℤ with n ≥ 2)
  replace the classification of compact curves.

## Hypotheses (checked against the exact open lemma, as the brief asks)

Each hypothesis is used as stated. No assumption about the interior of the planar level is used or needed.

| Hypothesis | Used for |
|---|---|
| `hΩ` (Ω open) | implicit function theorem; frontier K ⊆ L |
| `h0` (0 ∉ Ω) | points of L are nonzero, so they have logarithms |
| `hσ` (C¹ on Ω) | strict derivative for the implicit function theorem; continuity for frontier K ⊆ L |
| `hreg` | surjective derivative for the implicit function theorem |
| `hconn` | L nonempty; L path connected, used only in case S = 0 so that every frontier point lifts to z₀'s path component |
| `hcpt` | K closed (frontier K ⊆ K) and bounded (the large circle avoids K) |
| `hnhds` | 0 ∈ int K: 0 is not a frontier point, and u ≠ 0 |

## Proposed changes to frozen statements

None.

## Observations

- **Stronger conclusion.** The loop found always has winding **+1**, so the open lemma holds with `HasWinding h 1`
  in place of the disjunction. Reversing the loop gives −1.
- **Reusable lemmas** (all `public`, general data):
  - `PlaneMeridian_no_log`: no logarithm of z on a closed set containing the frontier of a compact neighbourhood
    of 0. This is the easy direction of Eilenberg's criterion.
  - `PlaneMeridian_two_loops`.
  - `PlaneMeridian_log_step`, `PlaneMeridian_log_const`, `PlaneMeridian_log_far`, `PlaneMeridian_exp_const`.
  - `PlaneMeridian_local`: local path connectivity of a regular C¹ level set, within any neighbourhood.
  - `PlaneMeridian_joined`: a connected regular level set is path connected.
  - `PlaneMeridian_frontier`.
  - `PlaneMeridian_complex`: the lemma stated in ℂ as a path from z₀ to z₀ + 2πi in exp⁻¹ L.
- **Lean pitfall** for `lean/README.md`: `open unitInterval` makes `σ` a notation (symmetry of `I`). A file that
  opens it cannot use `σ` as a variable name: "unexpected token 'σ'".
- Compile time is a few seconds per module, and memory stays well within the 4 GB share.
