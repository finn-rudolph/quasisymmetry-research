STATUS 11:51 | now: rank-one geometry (06 conj 7-8, 07 conj 4) | since last: Axi/Grad-Shafranov framework, hasRankOneFilling_of, star reduction, star/boundary inequalities for both controls proved | next: open only solid_{vertical,radial} (IsOpenSolidTorus) and chart_{vertical,radial} (Boozer charts); try a generic reduction of the charts, then result.md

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
