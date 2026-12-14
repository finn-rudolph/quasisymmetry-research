# M247 result: the two variations for rotation near the axis

**GAP: none.** Every identity of X154/continuation §1 (2)–(7) is proved in Lean as stated in the
source. There are no `sorry` lemmas. `#print axioms` gives only `propext`, `Classical.choice` and
`Quot.sound`. All modules are new: `lean-pressure/QS/Proofs/CoreVariation*.lean`. No frozen
module, consumer (37, 38, 39) or other lane's file was changed. `check.sh` passes on commit
36235b3.

## Per statement

The brief names no frozen statement to close. It asks for the shared identities. The consumers
`BinormalTraceRotation` (37), `BinormalKernelRotation` (38) and `ZeroHessianRotation` (39) are
untouched. Their `.proof` is still `sorry` and outside this brief.

Notation:
- `R = rotationField o e = e × (x − o)`, for any fixed `o e : E3`.
- `H = totalPressure B p = p + |B|²/2`, `c = ∇H`, `D = dirB B = B·∇`, `M = DB`, `A = angularPairing B K`.
- `U = varU`, `V = varV = [R, B]`, `u = varu = U H`, `d = vard = D u`.

Every result takes `hS : Setting W B K p` and `o e`, and holds at every point of `W`.

| X154 | Lean (namespace `QS.CoreVariation.Setting`) | module | status |
|---|---|---|---|
| (2) `B·U = 0` | `inner_field_varU` | CoreVariation | proved |
| (2) `DU = MU + V − (u/A)K` | `fderiv_varU_field`; coordinate rows `dirB_compU` | CoreVariation, Sixth | proved |
| (2) `B·V = −UF/2` | `inner_field_varV` | CoreVariation | proved |
| (2) `A div U = K·V + UA − (L_K B♭)(U)` | `pairing_mul_divergence_varU` | CoreVariation | proved |
| (2) `DV = −MV − ∇u` | `fderiv_varV_field`; coordinate rows `dirB_compV` | Second, Rows | proved |
| (2) `div V = 0` | `divergence_varV` | Second | proved |
| `Da = −u/A`, `u = −RH` | `fderiv_coeff_field`, `varu_eq` | CoreVariation | proved |
| (3) `d = U(DH) + VH` | `vard_eq` (+ `vard_order`: `d ∈ O_0`) | Second, Sixth | proved |
| (3) `Dd = G·U + P·V − c·∇u` | `fderiv_vard_field`; coordinates `dirB_vard` | Second, Sixth | proved |
| (4) `Δu + 2T_V = 0` | `laplacian_varu` (`div ∇u + 2 tr(DB ∘ DV) = 0`); `row4` | Laplace, Rows | proved |
| (5) `Δd − 4Su = O_1` | `row5`; explicit remainder `row5_eq` | Rows | proved |
| (6) `G·ΔU + P·ΔV + 2c·∇T_V − 6Sd + Q:∇²u = O_1` | `row6` (`IsOrderMod … (lhs6 …)`) | Sixth | proved |
| (7) `4c·∇(Su) = O_2` | `row7` | Seventh | proved |
| bridge from the frozen data | `QS.CoreVariation.setting_of_coreData`, `exists_setting_near_core` | Core | proved |
| `O_j` bounded by the `j`-jet on compacts | `QS.CoreVariation.IsLinOrder.bound` | Bound | proved |

The exact Lean forms of (6) and (7):

```lean
theorem row6 (o e : E3) : IsOrderMod W (varU B K o e) (varV B o e) (varu B K p o e)
    (lhs6 B p (varU B K o e) (varV B o e) (vard B K p o e))
-- lhs6 B p X Y f y = Σₘ rowG B p m y * lap (comp X m) y + Σₘ rowP B p m y * lap (comp Y m) y
--                    + 2 * Σₘ pd m H y * pd m (strainTrace B Y) y − 6 * strainHess B f y,
-- rowG m = ∂ₘ(D²H), rowP m = 2 D(∂ₘH)
theorem row7 (o e : E3) : IsLinOrder W 2 (varU B K o e) (varV B o e)
    (fun y => 4 * Σₘ pd m (totalPressure B p) y * pd m (strainHess B (varu B K p o e)) y)
```

## Interface for 37, 38 and 39

1. **Local hypotheses.** `structure Setting W B K p : Prop` contains exactly the hypotheses X154
   lists:
   - `W` is open;
   - `B`, `p` and `K` are `C^∞` on `W`;
   - `div B = 0` and `curl B × B = ∇p`;
   - `[K, B] = 0` and `div K = 0`;
   - `K F = K p = K A = 0` and `D A = 0`;
   - `A ≠ 0`.

   `exists_setting_near_core hF hC` takes the premises shared by 37, 38 and 39,
   `IsAngularFilling U Γ B p s I` and `HasCoreData …`. It gives an open
   `W = U ∩ {B·K > 0}` with `Γ ⊆ W ⊆ U` and `Setting W B K p`.

   The interface does not use:
   - the binormal trace test of 37;
   - the rank or kernel conditions of 38 and 39;
   - `IsAxisCircle` or `MatchesRotationToAllOrders`;
   - `|e| = 1`;
   - the primitive `Ψ`.
2. **Fixed rotation.** The rotation enters only through the parameters `o e` and is never
   differentiated in them. The identities are statements about functions of `x` with
   `R = e × (x − o)` frozen. This matches "keep the comparison rotation fixed under spatial
   derivatives".
   - 37 and 38 use the `o e` of `IsAxisCircle Γ o e r`.
   - **39:** the frozen statement fixes `o e` through `IsAxisCircle Γ o e r` and
     `MatchesRotationToAllOrders Γ K o e`. X185 §2 step 3 instead fits the axis (two
     translations, two tilts) and holds the fit fixed. Apply the identities with the fitted
     `(o_*, e_*)` as constants. If the fit depends on a base point `x₀`, use `(o_{x₀}, e_{x₀})`
     and evaluate at `x₀`. A rotation about a tilted or translated line is again some
     `rotationField o_* e_*`, and `e_*` need not be a unit vector. So (2)–(7) apply to 39
     unchanged.
3. **Orders.** `O_j` is `IsLinOrder W j X Y f`:
   - there is a finite list of terms `c · ∂^l Z`;
   - each `c` is `C^∞` on `W`, `|l| ≤ j`, and `Z` is a Cartesian component of `X` or `Y`;
   - `f` equals the sum of the terms on `W`.

   `IsOrderMod W X Y g f` means `f + Σᵢⱼ Qᵢⱼ ∂ᵢ∂ⱼ g ∈ O_1` for some `Qᵢⱼ` smooth on `W`. This is
   the "with some smooth matrix Q" of (6). `IsOrderMod.order2` turns it into `O_2` when `g ∈ O_0`.

   Coordinates:
   - `pd i f = fderiv ℝ f · eᵢ`;
   - `dirB B g = Σ Bₖ ∂ₖ g`, equal to `fderiv g (B)` by `fderiv_eq_dirB`;
   - `lap`;
   - `strainHess B g = Σ ∂ⱼBᵢ ∂ᵢ∂ⱼ g = M:∇²g`;
   - `strainTrace B Y = Σ ∂ⱼBᵢ ∂ᵢYⱼ = tr(M∇Y)`.
4. **Bounds.** `CoreVariationBound` adds `IsLinOrder.bound`: for a compact `S ⊆ W`, an
   `IsLinOrder W j X Y f` satisfies `|f x| ≤ C · jetNorm j X Y x` on `S`. Here
   `jetNorm j X Y x = Σ_{|l| ≤ j} Σₖ |∂^l Zₖ(x)|`. This is how (5)–(7) enter X154 §3 as
   `|O_j| ≤ C|j^j(U,V)|`.
5. **What the consumers still need.** This only lists what remains beyond this brief.
   - X154 §3, the frozen-coefficient Taylor argument (8)–(11), with (9).
   - For 39 (X168/orbit), the transverse identities X154 (48)–(59), including (49).

   Neither is part of this brief, and neither is formalized here.

## Where the route departs from the source

- **Coordinates.** `O_j` is formalized by explicit Cartesian term lists (`CoreVariationKit`),
  not abstract differential operators. The coefficients are smooth on the open set `W`, where
  `A ≠ 0`, rather than on an unspecified tube.
- **(4)** is stated as `div ∇u + 2 tr(DB ∘ DV) = 0`. It comes from taking the divergence of
  `DV = −MV − ∇u` and using `div V = 0` and `div B = 0`, as in the source. `row4` is the
  coordinate form.
- **(5)** is proved with an explicit remainder `rem5`, and only then turned into `O_1`.
- **(6)** follows the source:
  - apply `D` to (5), using `[D, Δ] = −2S − (ΔB)·∇` (`dirB_lap`, `strainHess_eq`);
  - `D(Su) = Sd + (terms in ∇u, ∇²u)` (`dirB_strainHess`);
  - expand `Δ(Dd)` by (3) and the product rule, replacing `Δ∂ₘu = ∂ₘΔu` by `−2∂ₘT_V` via (4);
  - "D of O_1 is O_1 plus second derivatives of u" is `dirB_order_mod`, proved by induction
    on the term list.
- **(7)** is `D` of (6), as in the source. The pieces are:
  - `D(O_1) ⊆ O_2`, because `u = Σ ∂ₗH Uₗ` involves `U` only.
  - `D(Q:∇²u) ∈ O_2`, because `Du = d ∈ O_0` (`dirB_hess_varu_order`).
  - `D(G·ΔU) ∈ O_2`.
  - `D(P·ΔV) ∈ O_2` by (4).
  - `D(cₘ∂ₘT_V) = −cₘ∂ₘ(Su) + O_2`, because `D T_V = −Su + O_1` (`dirB_strainTrace_order`).
  - `D(Sd) = −c·∇(Su) + O_2`, from (3) and `S ∂ₘ = ∂ₘ S − (∂ₘM):∇²` (`strainHess_pd`).
  - Together: `−2 + 6 = 4`, as the source says.

## Proposed changes to frozen statements

None.

## Observations

- **Hypotheses needed.** (5)–(7) use only these (2) rows: `DU`, `DV` and `div V = 0`, together
  with (3) and (4). So they need `[K,B] = 0`, `KF = Kp = 0`, `DA = 0`, `A ≠ 0`, `div B = 0`,
  force balance and smoothness.
- **Where `KA = 0` and `div K = 0` enter.** Only the `div U` row of (2) uses them
  (`pairing_mul_divergence_varU`, through `pairing_mul_fderiv_coeff_generator`). (3)–(7) do not
  need them.
- **Unused data.** Nothing uses `|e| = 1`, the circle, the binormal test or the primitive.
- **Reusable lemmas.** The kit is generic in `B`, `X`, `Y` and should carry over to X154 (8)–(11)
  and flat_frame (48)–(59):
  - closure of `IsLinOrder` under `+`, smooth multiples, `∂ᵢ`, `Δ` (`laplace`) and `S`
    (`strainHessB`);
  - commutators `dirB_pd`, `dirB_lap`, `dirB_pd_pd`, `dirB_strainHess`, `strainHess_pd`;
  - product rules `lap_mul`, `strainHess_mul`, `pd_pd_mul`;
  - `IsOrderMod`.
- **Bridge.** `setting_of_coreData` / `exists_setting_near_core` turn the frozen
  `IsAngularFilling` + `HasCoreData` premises into the local hypotheses. The invariances of `p`,
  `F` and `A` under the orbit flow become `K`-derivatives that vanish
  (`fderiv_generator_eq_zero_of_invariant`). Other lanes can reuse this for any statement about
  angular QS near a core.
- **Explicit `Q`.** The proof of (6) builds `Q` explicitly, as a sum of products of derivatives
  of `B` and `H`. A consumer that needs more than smoothness of `Q` can read it off `row6`'s proof.
