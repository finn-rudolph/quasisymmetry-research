STATUS 12:04 | now: done, result.md written | since last: Boozer reduction (toroidal row, phase, varying |B| proved), solid tori of revolution from 2D meridian charts; check.sh PASS at 273096f | next: none; open only meridian_{vertical,radial}, rotChart_{vertical,radial}

# M214 notes

Plan:
1. 05 `CoreActionExtension_witness`: generic lemmas (reverse action, shift primitive, relabel label by a
   smooth monotone bijection f with inverse g) in `QS/Proofs/CoreExampleRelabel.lean`; assemble from M206/M192.
2. 06/07 rank 0 and rank 2 conjuncts: Hessians of `0` and `-s` on Γ.
3. Rank-one fillings `HasRankOneFilling radialPrimitive id`, `verticalPrimitive (fun _ => north)`:
   big geometric construction (solid torus = sublevel set of Ψ, charts on non-explicit level curves).
   Split into named sorry lemmas + proved algebra of `rankOneField`.

Progress 11:51:
- `CoreExampleControlsGeo`: `vert_star`, `vert_boundary`, `rad_star`, `rad_boundary` proved.
- Open (named sorry lemmas, CoreExampleControlsGeo): `solid_vertical`, `solid_radial`
  (`IsOpenSolidTorus` of the star-shaped sublevel solid), `chart_vertical`, `chart_radial`
  (Boozer chart on each leaf, equivariant under rotation). Checked by hand: the Boozer rows of
  `rankOneField` force poloidal speed `(bθ - cθ)√q/(|∇Ψ|²+1)` plus a toroidal drift, so the
  chart is not the geometric meridian/φ chart, but it exists (two constants, two closing conditions).

Progress 12:04 (final):
- `CoreExampleBoozer`: in any rotation-equivariant chart the toroidal Boozer row of `rankOneField` is
  `(1, 1)` and `‖B‖` depends on θ only; two midplane leaf points have different `‖B‖` (`varying_star`,
  with `vert_d0`, `rad_d0`). `chart_*` now follow from `rotChart_*` (only the poloidal row and the chart
  topology are open).
- `CoreExampleMeridian`: `isOpenSolidTorus_revolve` (solid of revolution from a 2D disk chart of its
  meridian section, generalizing M192's `solidChart`). `solid_*` now follow from `meridian_*`.
- Not attempted: IFT radius function + cutoff diffeomorphism (meridian_*), Boozer reparametrization
  ODE (rotChart_*); estimated far beyond the remaining lane time.
- check.sh PASS at 273096f; result.md written.
