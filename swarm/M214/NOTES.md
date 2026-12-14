STATUS 11:17 | now: rank-one fillings (06 conj 7-8, 07 conj 4) | since last: 05 proved; 06, 07 assembled, open only hasRankOneFilling_{vertical,radial} | next: reduce the two sorries to a geometric core, prove Hessians/algebra/equilibrium

# M214 notes

Plan:
1. 05 `CoreActionExtension_witness`: generic lemmas (reverse action, shift primitive, relabel label by a
   smooth monotone bijection f with inverse g) in `QS/Proofs/CoreExampleRelabel.lean`; assemble from M206/M192.
2. 06/07 rank 0 and rank 2 conjuncts: Hessians of `0` and `-s` on Γ.
3. Rank-one fillings `HasRankOneFilling radialPrimitive id`, `verticalPrimitive (fun _ => north)`:
   big geometric construction (solid torus = sublevel set of Ψ, charts on non-explicit level curves).
   Split into named sorry lemmas + proved algebra of `rankOneField`.
