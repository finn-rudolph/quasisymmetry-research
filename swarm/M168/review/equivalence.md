# M168 against X92: two independent formalizations of (N), compared in Lean

Wed 9 Dec 2026, 10:24-10:29 EST (`date`). Done after `back_translation.md` (10:23) was written; nothing of X92 was
read before. X92's referee's `swarm/X92/review/equivalence.md` was read only after the Lean below was built.

## Setup

- M168: commit 4d57b30. The scratch worktree `~/Code/mhd_wt/M168eq` is detached at 4d57b30.
- X92: the files merged on branch `swarm` of `~/Code/mhd` (HEAD b1beb6c; last change to them e39d6e8), read only:
  `lean/QS/Defs/{Space,Curves,Pairs}.lean`, `lean/QS/Statements/N{,_witness_pair,_witness_elliptic,_witness_elliptic_vacuum}.lean`.
  Copied into `M168eq/lean/QS/X92/` (modules `QS.X92.Space`, …, `QS.X92.N_witness_elliptic_vacuum`) with only two
  changes: `public import QS.Defs.X` → `public import QS.X92.X`, `namespace QS`/`end QS` → `namespace QS.X92`/`end
  QS.X92`. Checked: each copy, mapped back, is byte-identical to its original (`cmp`). The copies are in
  `review/X92/`. sha256 of the originals:

  | X92 file | sha256 |
  |---|---|
  | `Defs/Space.lean` | `de884037a61aca1cad108acbc03ebe938b3eff1f0e879cf3ecbf6067419b78e7` |
  | `Defs/Curves.lean` | `fb10dd4fa58fe2341b7e46a3ce2fa95d7126de8930cfcf586cc7f4932f00c28f` |
  | `Defs/Pairs.lean` | `d3da3c87869dca339c2461b66384d5dd20005701830a87f9be538520087402e5` |
  | `Statements/N.lean` | `65e0b5d210e749b619eae33a49725c267a5635fbcd8a61b59fe4b51e4fca9e5c` |
  | `Statements/N_witness_pair.lean` | `86a32f6e157885ff70b5313111696a796f0b9287732262c1fdaed26ddd6d555d` |
  | `Statements/N_witness_elliptic.lean` | `795c445cf78a1625ddf83a9a14bcfd43d3d2b9be1807c9089ec9d197295ad905` |
  | `Statements/N_witness_elliptic_vacuum.lean` | `80545c5211261c87a5e8f64ab36f779766179ee048d31678bc6149f29f47a238` |

- The proofs: `M168eq/lean/QS/X92/Equiv.lean`, copied to `review/Equiv.lean` (sha256
  `215ee9ac3055dc927cbc3ee3a0557c74bc57b2e2b1ca885853f68e9df95688ef`). Built with
  `cd ~/Code/mhd_wt/M168eq && SW_CORES=0-3 SW_MEM_GB=5 swarm/sw lean M168 lake build QS.X92.Equiv`: success, first
  try. `#print axioms` of every theorem: `propext, Classical.choice, Quot.sound`; no `sorry`, no lemma left open.

## Result: `QS.N ↔ QS.X92.N`, proved

```lean
theorem QS.EquivX92.N_iff : QS.N ↔ QS.X92.N
```

No long argument was needed: the two are the same mathematics, in different packaging.

| Object | M168 | X92 | In Lean |
|---|---|---|---|
| ℝ³ | `QS.E3 := EuclideanSpace ℝ (Fin 3)` | the same | defeq |
| cross product | `cross` = `toLp (crossProduct (ofLp v) (ofLp w))` | `E3.cross`, the same | `cross_eq` (`rfl`) |
| div | `Σ i, partialDeriv F x i i` | `Σ i, partialCoord F p i i` (indices swapped in the name, same entry) | `divergence_eq` (`rfl`) |
| curl | `!₂[∂₁F₂ − ∂₂F₁, …]` | `toLp ![d 2 1 − d 1 2, …]`, `d c j = ∂ⱼF_c` | `curl_eq` (`rfl`) |
| closed curve | a pair `(γ, L)` with `IsClosedCurve γ L` (5 fields) | a bundled structure `ClosedCurve` (`point`, `period` and the same 5 facts) | `toX92`, `ofX92` |
| tangent line, normal plane | span of `deriv γ t`, its `ᗮ` | the same | `rfl` |
| pair | `IsPair k γ N B u`, 13 fields | `IsPair k Γ U B u` = `PairConditions` (11 fields) + `curlB` + `commute` | `isPair_iff`, every k |
| u ∥ B on Γ | `u(γ t) ∈ span{B(γ t)}` | `∃ c, u(γ t) = c • B(γ t)` | `Submodule.mem_span_singleton` |
| β | `beta` = `⟪D(B×u)(p) v, w⟫` | `axisBeta`, the same | `beta_eq` (`rfl`) |
| ellipticity | `IsEllipticAt`: β pos. or neg. definite on the normal plane at γ t | `EllipticAt`, the same | `Iff.rfl` |
| (N) | `∀ γ L, IsClosedCurve γ L → ∀ N B u, IsPair ∞ … → ∀ t, ¬ IsEllipticAt …` | `∀ Γ U B u, IsPair ∞ Γ U B u → ∀ t, ¬ EllipticAt …` | `N_iff` |

Both take `k : WithTop ℕ∞` with `1 ≤ k` a field, and `∞` = `((⊤ : ℕ∞) : WithTop ℕ∞)`, C^∞ (`#print QS.X92.N` shows
`IsPair (↑⊤)`). `isPair_iff` holds for every k, so a later Weyl step or a C^6 form transfers between the two as well.

## The witnesses

| Witness | M168 | X92 | In Lean |
|---|---|---|---|
| pair | `∃ γ L N B u, IsClosedCurve γ L ∧ IsPair ∞ γ N B u` | `∃ Γ U B u, IsPair ∞ Γ U B u` | `N_witness_pair_iff` (↔, direct) |
| elliptic vacuum | the pair conditions but `[u, B] = 0`, written out; `∃ x ∈ N, [u,B](x) ≠ 0`; `∃ t`, elliptic at t | `PairConditions ∞` ∧ curl B = 0 on U ∧ `∃ x ∈ U, [u,B](x) ≠ 0` ∧ `∃ t`, elliptic | `N_witness_elliptic_vacuum_iff` (↔, direct) |
| elliptic | the pair conditions but `curl B = 0`, written out; `∃ x ∈ N, curl B x ≠ 0`; elliptic at **every** t | `PairConditions ∞` ∧ `[u,B] = 0` on U ∧ `∃ x ∈ U, curl B x ≠ 0` ∧ elliptic at **some** t | `N_witness_elliptic_imp` (M168 → X92, direct); `N_witness_elliptic_iff` (↔, the converse through M168's proof) |

The one difference: M168's non-vacuum witness asks ellipticity at every point of the curve, X92's at one point.
M168's form is stronger and implies X92's (take t = 0). The converse is not a matter of logic: from an example
elliptic at one point one does not get one elliptic at every point without a new example; it holds here only because
M168's witness is proved (`QS.N_witness_elliptic.proof`, imported for `N_witness_elliptic_iff`). Both do the
witness's job (show that `curl B = 0` cannot be dropped from (N)); M168's says in addition that the counterexample
can be elliptic in the sense of [2f15dd88] (at every point). This is a difference of what the witness demonstrates,
not of the meaning of (N).

The examples differ too (in words, from the two `N.md`): both use the unit circle, N = U = {s > 0}, the vacuum
witness has the same example in both (B = K/s, u = K + (xz, yz, 1 − s − z²), β = −2a² − c² at (1, 0, 0)); the
non-vacuum witness has u = K in both, with B = K/s + (xz, yz, 1 − s − z²) in X92 and B = K/s + (−xz/s, −yz/s,
s − 1) in M168 (β = 2a² + c² resp. −2a² − c² at (1, 0, 0)). Irrelevant to the statements.

## Verdict

M168's `QS.N` and X92's `QS.N` are equivalent, proved in Lean without `sorry`; the definitions agree field by field
for every k; the pair and vacuum witnesses are equivalent as statements; M168's non-vacuum witness is the stronger
of the two (every point against one point). No difference of meaning between the two formalizations of (N).
Since X92's was proved equivalent to X90's by X92's referee, the three formalizations of (N) agree.
