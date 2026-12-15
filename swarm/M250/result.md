# M250 result · 34 `ZeroPairingJoin`

**No GAP.** No mathematical issue found in X155/continuation or its review. No change to a frozen statement
proposed.

## Status

| Statement | Status |
|---|---|
| `QS.ZeroPairingJoin.proof` | **proved except for two named `sorry` lemmas**: `QS.zeroJoin_fixed_mode` (X155 §3) and `QS.zeroJoin_high_modes` (X155 §4). The check's status row reads `sorry: QS.zeroJoin_fixed_mode, QS.zeroJoin_high_modes`. |
| `QS.ZeroPairingJoin_witness.proof` | proved (untouched, as before) |

Through 34, `QS.PropagateRotation.proof` (M235) now lists `QS.NonzeroPairingJoin, QS.zeroJoin_fixed_mode,
QS.zeroJoin_high_modes`. `swarm/sw lean-pressure M250 check.sh` gives PASS on the last commit.

Everything apart from those two lemmas is proved. That covers the global estimate and the conclusion, leaf
continuity, slab geometry and shrinking, and the zero mode (X155 §1). The proof does not use 35 or 40. From M235's
`QS/Proofs/PropagateFlow.lean` it uses only `hasDerivAt_rotatePoint` and `rotatePoint_zero` (derivative and
value at angle 0 of the rotation `rotatePoint o e`). It does not use 35's proof.

## The two open lemmas: what they need and how they are used

Both are in `lean-pressure/QS/Proofs/ZeroJoinEstimates.lean`. Each takes the setting `h : ZeroJoinSetting …` (the
hypotheses of 34 at one joining leaf) and the value `c` of `Ψ` on `S = leaf V s t₀`. Each returns, for every
small collar radius `r` and each side `τ = ±1`, a bound on the azimuthal modes of `v = K − R` on X155's slabs
`D_ε = joinSlab S o e Ψ c r τ ε = {x ∈ cthickening r S : 0 ≤ τ(ψ(x) − c) ≤ ε}`, `ψ = orbitMean o e Ψ` (rotation
average). The bound is uniform over `x ∈ D_ε`, in terms of any componentwise bound `M` of `v` on `D_ε` (so
`F_ε ≤ √3 M`). The mode `azimuthalMode o e v x i n` is the `i`-th Cartesian component of the `n`-th Fourier
coefficient of `φ ↦ Q_{−φ} v(T_φ x)`. In X155's frame `(T, N, R)` it is `a_n T + d_n N + u_n R`, a bounded
combination of the modes of `y, d, u`.

* **`zeroJoin_fixed_mode`**: for each fixed `n ≠ 0` and `η > 0`, `‖mode_n‖ ≤ η M` on `D_ε` for small `ε`.
  This is X155 §3 (REVIEW §2). It needs:
  - the reference `B_*` built from `ψ, A(ψ)`;
  - the strain/transport identities (3), with errors `O(F^{2−τ})`, from 03's `𝓛_K B♭ = −h dΨ`, `Bh = 0`,
    `div K = 0` and `[K, B] = 0`;
  - the interpolation estimate (1) at every fixed order;
  - the meridional frame of the joining torus of revolution and the closed `P`-system (5)–(8);
  - the normalized limit on a maximizing meridian, the period conditions (9) and `hU = 0`, and a point with
    `k ≠ 0`.

  Proved inputs (none imported by the proof of 34):
  - **Exact (3) with `B` in place of `B_*`** (`ZeroJoinStrain`). This comes from 03's `AngularDefect.proof`,
    which is proved:
    - `div v = 0`, `(𝓛_v g)(B, ·) = −h dΨ` and `Bh = 0`;
    - `|h| |∇Ψ| ≤ 2|B| |Dv|`, so `h = 0` on `S`;
    - for any reference `(B_*, ψ)`, the identity holds up to `(2|Dv||B − B_*| + |h||∇Ψ − ∇ψ|)|w|`. This is
      the "quadratic errors" step, `strain_reference_error`.
    - the reconstruction `|K|² B = K × ∇Ψ + A K`.
  - **The reference scalar** (`ZeroJoinReference`, `ZeroJoinAverage`):
    - `ψ` is smooth on every collar;
    - `|Ψ − ψ| ≤ 2π sup|∇Ψ| sup|v|`;
    - `‖dΨ − dψ‖ ≤ 2π L` where `⟨∇Ψ, v⟩` is `L`-Lipschitz on a rotation-invariant open set;
    - `dψ = dΨ` on `S`, so `dψ ≠ 0` on a neighbourhood of `S` (X155's "shrink so `dψ ≠ 0`").
  - `abs_iteratedDeriv_le_rpow`: (1) in one variable.
  - `norm_exp_mul_I_sub_one_mul_le`: the return lemma for `Th + inωh = ℰ_n` over a closed meridian. It gives
    the phase-shift bound `|A| sup|h| ≤ C_n F^{2−τ}`.
  - `exists_curvature_ne_zero`: a closed regular plane curve has a point with `k ≠ 0`.

  - **The frame bridge** (`ZeroJoinFrame`): `mode_n = Σ W_k(x)·(f_k)_n` for equivariant `W_k`. `R`, `∇ψ`
    and their cross products are equivariant.

  It is open because the following are not formalized:
  - the bound on `|B − B_*|`, which needs `A` as a function of `Ψ` (a local inverse of `Ψ̂`) and (1);
  - the frame calculus (4) and the system (5)–(8);
  - the normalized limit.

  This is a multi-day formalization.
* **`zeroJoin_high_modes`**: there is one `n₀` such that for every `η > 0`, `‖mode_n‖ ≤ η M / n²` for all
  `|n| ≥ n₀` on `D_ε` for small `ε`. This is X155 §4 (11), with determinant.md, geometry.md and REVIEW §§3–5. It
  needs:
  - (1) and (3);
  - the angular polynomial identity (10), `𝒟(D)(y, d, u) = ℰ` of degree 21;
  - finite order of `a_21` at every point of the joining meridian. This is geometry.md §§2–4, from the two
    `4 × 4` factors of `a_21` (determinant.md §§2–4) and magnetic-time analyticity 31 along the join.
  - the displacement `d_* = F^δ` and the node lemma;
  - Fourier decay from two angular derivatives, proved as `norm_fourierCoeffOn_le_div_pow`.

  The node argument is proved here. `exists_node_le_abs` finds the node. `norm_le_of_node` gives
  `|m(0)| ≤ 2^j E/(c d^j) + L j d`, which is (11) with `d = F^δ`, `E ≍ |n|^{−2}F^{2−τ}` and
  `L ≍ |n|^{−2}F^{1−τ}`. The one-variable interpolation estimate is also proved (`abs_iteratedDeriv_le_rpow`).
  The open parts are (10), the finite order of `a_21` on the join, and the passage between meridional coordinates
  and the modes.
* **How they are used**: `ZeroJoinLocal.eq_zero_on_slab_of_modes` sums the zero, fixed and high modes through
  Fourier inversion, `norm_le_of_modeWeight_bound` with weight `1/(1+n²)`. With `η` small this gives
  `sup_{D_ε} |v_i| ≤ M/2` for every componentwise bound `M`, hence `v = 0` on `D_ε` (`eq_zero_of_mode_bounds`).
  This is X155's final contradiction `sup|v| = o(F)`, run without assuming `F > 0`. Both sides `τ = ±1` give an
  open `W ⊇ S` with `K = R` on `W` (`exists_open_of_slabs`, `zeroJoin_local`). Leaf continuity then gives the
  band interval `E`.

**M191 / M197.** Neither enters the Lean proof as it stands. Both are algebraic inputs to the open
`zeroJoin_high_modes`, through the finite flux order of `a_21`:
- M191 proves the closed form of the first factor, `−256 B₀⁶ Δ⁵ (β B₀ f² Ŝ² − J m²)²`. This covers its
  vanishing exactly at `Ŝ = m = 0`, the order `ξ^{4n}` in `ℝ⟦ξ⟧`, the second-factor cancellation (19) and the
  leading determinant `3Ġ² − 2GG̈` of (21).
- M197 checks X155's actual eight-row determinant (16) at one nontrivial jet: degree 21 and top coefficient
  `a^43 · fast · slow`. This tests the reduction to the two factors.

They do not give the analytic estimate. That also needs:
- (1) and (3);
- the polynomial identity (10) as an identity of operators on the collar;
- the passage from (10) to modes. The node argument is proved here as `norm_le_of_node`; the transfer to
  meridional coordinates is open.

## Files (all in `lean-pressure/QS/Proofs/`)

| File | Content | Status |
|---|---|---|
| `ZeroPairingJoin.lean` | `QS.ZeroPairingJoin.proof`: an open `W ⊇ S_{t₀}` with `K = R` on it gives the interval `E` (`collar_of_open`) | proved |
| `ZeroJoinLocal.lean` | global estimate on one slab from the three mode bounds; `zeroJoin_local` (`K = R` on an open `W ⊇ S`) | proved |
| `ZeroJoinEstimates.lean` | `ZeroJoinSetting`; the two open mode lemmas | 2 `sorry` lemmas |
| `ZeroJoinMean.lean` | exact zero-mean identity `∫₀^{2π} Q_{−u} v(Φ_u x) du = 0`; zero mode `zeroJoin_mean_mode` | proved |
| `ZeroJoinCompare.lean` | orbit comparison: Grönwall on a compact collar plus the mean value inequality | proved |
| `ZeroJoinShrink.lean` | `Ψ = Ψ̂(s)` with `Ψ̂` injective near `t₀`; `ψ = c` near `S` only on `S`; `D_ε ⊆ U` for small `ε` | proved |
| `ZeroJoinFacts.lean` | `a(t₀) ≠ 0`, `R ≠ 0` on `S`, `v` smooth, `Dv = 0` on `S`, `v, Dv` small near `S` | proved |
| `ZeroJoinSlab.lean` | `rotatingPullback`, `azimuthalMode`, `orbitMean`, `joinSlab`; invariance, continuity of `ψ`; both slabs give an open set; halving estimate | proved |
| `ZeroJoinFourier.lean` | pointwise Fourier inversion with summable coefficients; weight `1/(1+n²)` | proved |
| `ZeroJoinTorus.lean` | `K = R` on `S` (order 0); `Φ` is the rotation on `S`; `S` rotation invariant; group law and isometry of `rotatePoint`; thickenings invariant | proved |
| `ZeroJoinLeaves.lean` | leaf continuity: an open `W ⊇ S_{t₀}` contains `S_t` for `t` near `t₀` | proved |
| `ZeroJoinDifference.lean` | node lemma of X155 §4 (`j`-th forward difference, one of `j+1` nodes); node transfer `norm_le_of_node` = (11) from its inputs | proved, general |
| `ZeroJoinInterpolate.lean` | one-variable interpolation estimate (1): `|g^{(j)}| ≤ K (1+C) F^{1−j/m}` on a grid of mesh `F^{1/m}`, both ends | proved, general |
| `ZeroJoinReturn.lean` | return lemma: `y' = qy + E` periodic over `[0, P]` gives `|e^{∫q} − 1| |y(0)| ≤ ϱ ε P`; pure-phase form | proved, general |
| `ZeroJoinCurve.lean` | a closed regular `C²` plane curve has a point with `x'y'' − y'x'' ≠ 0` | proved, general |
| `ZeroJoinDecay.lean` | Fourier decay: `|ĝ(n)| |n|^k = |(g^{(k)})^(n)|`, so `|ĝ(n)| ≤ C/|n|^k` | proved, general |
| `ZeroJoinAverage.lean` | `d/du Ψ(T_u x) = −∇Ψ·v`; `|Ψ − ψ| ≤ 2π sup|∇Ψ| sup|v|` on the orbit; variation of `Ψ − ψ` bounded by that of `⟨∇Ψ, v⟩` ("angular integration bounds `Ψ − ψ`") | proved |
| `ZeroJoinReference.lean` | `(x, u) ↦ Rot_u x` jointly smooth; `ψ` smooth wherever orbits stay in `V`, in particular on every collar; `‖dΨ − dψ‖ ≤ 2πL`; `dψ = dΨ` on `S`, `dψ ≠ 0` near `S` | proved |
| `ZeroJoinFrame.lean` | modes in an equivariant frame: `azimuthalMode (Σ f_k W_k) = Σ W_k(x)·(f_k)_n`; `R`, `∇ψ` (on every collar), invariant multiples and cross products are equivariant (`Q_φ(a×b) = Q_φa × Q_φb`) | proved |
| `ZeroJoinStrain.lean` | exact (3) with `B`: `div v = 0`, `(𝓛_v g)(B,·) = −h dΨ`, `Bh = 0`, `|h||∇Ψ| ≤ 2|B||Dv|`, `h = 0` on `S` (uses 03); error bound for any reference; `|K|²B = K×∇Ψ + AK` | proved |

The last nine are not imported by the proof of 34. They are inputs ready for the two open lemmas, and `check.sh`
builds them. `#print axioms` on their main lemmas gives only `propext`, `Classical.choice` and `Quot.sound`.

## Route and departures from the source

- **Full tori and flat agreement.** Only `MatchesRotationToAllOrders (leaf V s t₀) K o e` is used, at orders 0
  and 1. Order 0 gives `K = R` on `S`, so the action on `S` is the rotation (ODE uniqueness). `S` is then
  rotation invariant, and so are the slabs. Order 1 gives `Dv = 0` on `S`. The regular-band hypotheses give a
  compact leaf, an open band and leaf continuity (`leaves_subset_of_open`, via the open mapping theorem for the
  submersion `s` and connectedness of leaves). Hence no one-sided shell needs to be assumed.
- **Conclusion from an open neighbourhood.** X155 proves `K = R` on `{0 ≤ x_1 ≤ ε}` on each side. We take the
  union of the two slab interiors with `S` as an open `W` (`exists_open_of_slabs`), then the interval `E` from
  leaf continuity. 34's `E` is a band interval inside `D` containing `t₀`. The subinterval `D` is used only
  there.
- **Modes in Cartesian components of the rotating frame**, not in the frame `(T, N, R)`. Only Fourier inversion
  and the rotation's isometry are needed for the sum. The frame matters only inside the open lemmas.
- **Error size as a componentwise bound `M`**, stated for every `ε` below a threshold. This avoids X155's
  `F_ε > 0` case distinction: the halving estimate `|v_i| ≤ M/2` with `M = sup|v_i|` forces `v = 0`.
- **Zero mode.** X155 compares the two orbits up to `O(F^{2−τ})`, using (1) and the second derivative. We
  need only `o(F)`, which follows from `Dv → 0` uniformly near `S` (flatness at order 1) and `D_ε → S`
  (`joinSlab_subset`). The comparison uses Grönwall (`dist_le_of_approx_trajectories_ODE_of_mem`) on the
  compact collar `cthickening r₀ S`, where `K` is Lipschitz, then the mean value inequality on a ball around
  `T_u x`. The `K`-orbit stays in the collar because it lies on the leaf through `x` (leaf continuity). So
  `D_ε` need not be `K`-invariant, as in X155. The exact identity is the fundamental theorem of calculus for
  `u ↦ Q_{−u}(Φ_u x − o)` plus `Φ_{2π} = id`.
- **High-mode form.** X155's (11) gives `C|n|^{−2}(F^{2−τ−δJ₀} + F^{1−τ+δ})`, which we state as
  `η M / n²` for every `η` (`F_ε → 0`). `n₀` is chosen before `η`, as in the source.
- **Slab shrinking.** `D_ε → S` is proved directly, in place of X155's "`ψ − Ψ` flat, shrink so `dψ ≠ 0`". Near
  `S` the level `{ψ = c}` is exactly `S`. A rotation orbit through a point off `S` never meets the invariant
  `S`, so `s − t₀` has one sign along it. `Ψ = Ψ̂(s)` with `Ψ̂` strictly monotone near `t₀` (`a(t₀) ≠ 0`), so
  `Ψ − c` has one strict sign along the orbit, and its average `ψ − c` is nonzero. Compactness then gives
  `D_ε ⊆ U` for small `ε`.

## Observations

- `HasAngularLeaves` is not used by the proved part. It gives nonconstant strength on every leaf
  (`HasPrimitivePhase`: `∃ u v, b u ≠ b v`), so the joining torus is not isodynamic. The open
  `zeroJoin_high_modes` needs exactly this at `t₀`: geometry.md §3 gets `C₀ ≠ 0` "contrary to varying strength".
  `A t₀ = 0` is used once, for `a(t₀) ≠ 0` via `no_common_zero`, which gives slab shrinking and `Dv = 0` on `S`.
  The open lemmas also use it through the join's geometry.
- Reusable, general lemmas:
  - `leaves_subset_of_open` (leaf continuity for a regular band);
  - `norm_le_of_modeWeight_bound` (Fourier inversion with `1/(1+n²)` weights);
  - `exists_node_le_abs`, `abs_fwdDiff_iterate_le` and `norm_le_of_node` (forward-difference nodes and transfer);
  - `abs_iteratedDeriv_le_interp` and `abs_iteratedDeriv_le_rpow` (interpolation estimate (1) in one variable);
  - `norm_exp_sub_one_mul_le` and `norm_exp_mul_I_sub_one_mul_le` (return multiplier of a periodic linear
    equation, as in X155 §3 and X186 `rotation.md` §4);
  - `exists_curvature_ne_zero` (closed regular plane curves are somewhere curved);
  - `norm_fourierCoeffOn_le_div_pow` (Fourier decay from `k` derivatives over one period);
  - `ZeroJoinSetting.strain_eq`, `divergence_departure` and `abs_defect_mul_le` (the exact strain equations
    for the departure from any Euclidean rotation, from 03);
  - `azimuthalMode_frame`, `gradient_equivariant` and `rotateVector_cross` (modes in equivariant frames);
  - `contDiffOn_orbitMean` (rotation averages of smooth functions are smooth);
  - `integral_rotateBack_flow_eq_zero` (exact zero mean of any free `2π` action against a rotation);
  - `zeroJoin_orbit_comparison`, a template for comparing a flow with the rotation over one turn.
- **Isodynamic levels (report only, no change proposed).** 34 excludes isodynamic joins through
  `HasAngularLeaves`. As far as I can see, only §4's finite order of `a_21` uses nonconstant strength on `S`. The
  assembly, the zero mode (proved here) and §3 do not. An extension of 34 to an isodynamic joining level would
  replace §4. X186's `rotation.md` is a candidate: its high-mode estimate needs no polynomial, holds "including
  when `H ≡ 0`" (`H = ρ T|B_*|²/(2b²)`) and puts no condition on the isodynamic levels. It needs small scalar
  sources on the whole slab, which (3) supplies here. Either route needs the meridional frame of X155 §2, which
  is the natural next formalization step.

## Suggested next steps (for a successor lane)

1. **Meridional frame** on a collar of `S`: `ρ = |R|` (positive near `S`, by `rotationField_ne_zero`),
   `E = R/ρ`, `N = ∇ψ/|∇ψ|` and `T = N × E` (or X155's `T = R × ∇ψ/(bρ²)`), with `X = ℓN`, `Xψ = 1`.
   Equivariance of these fields and `mode_n = a_n T + d_n N + u_n R` are already proved (`ZeroJoinFrame`):
   `gradient_orbitMean_equivariant`, `rotationField_equivariant`, `IsEquivariantAlong.cross/smul` and
   `azimuthalMode_frame`, and `∇ψ ≠ 0` near `S` (`exists_fderiv_orbitMean_ne_zero`). What remains is to
   define the frame, check that it is orthonormal (`⟨∇ψ, R⟩ = 0` since `ψ` is invariant), and derive the
   frame calculus (4).
2. **(3) with `B_*`**: `A` as a function of `Ψ` near `c` (local inverse of the radial primitive), then
   `|B − B_*| ≲ |v| + |∇Ψ − ∇ψ| + |Ψ − ψ|` from `field_reconstruction`. Combine with
   `strain_reference_error`, `abs_sub_orbitMean_le` and `norm_fderiv_sub_orbitMean_le`.
3. **(1) on `D_ε`** in product charts `(x₁, angles)`, from `abs_iteratedDeriv_le_rpow` (and its reflected
   form at the far boundary) applied direction by direction.
4. **Fixed modes**: the system (5)–(8) along meridians, then the normalized limit. The period conditions use
   `norm_exp_mul_I_sub_one_mul_le` and the last step uses `exists_curvature_ne_zero`.
5. **High modes**: (10) as an operator identity with coefficients on the collar. Then the finite order of
   `a_21` on the join (M191/M197 for the algebra, 31 for analyticity), then `norm_le_of_node` along segments
   and `norm_fourierCoeffOn_le_div_pow`. Alternatively use X186's route.
