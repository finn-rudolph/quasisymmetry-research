STATUS 18:00 | now: writing the Lean skeleton of 33 from named lemmas | since last: read brief, sources, X182/X183 | next: prove the elementary lemmas

# M249 notes

Target: `QS.NonzeroPairingJoin.proof` in `lean-pressure/QS/Proofs/NonzeroPairingJoin.lean`.
Helper modules `lean-pressure/QS/Proofs/NonzeroJoin*.lean`.

## Route (S6 553-620, Q5 §5c, X162 §5)

1. Strength variation on the leaf `t₀` gives a point `x₀` with tangential `dF ≠ 0`; it holds on the
   whole `K` orbit (Φ preserves `s`, `F`), and there `⟪B × ∇F, ∇s⟫ ≠ 0` since `A(t₀) ≠ 0`.
2. Local Cauchy (Carleman, S6 563-614): named open lemma, general solenoidal `v` with transported strain.
3. `v = K - R` satisfies its hypotheses (03 + `[K,B]=0` + `R` Killing).
4. Orbit patch: local proportionality near the compact orbit, `div` and least periods give `Φ_w = ρ_w`
   on an open Φ-saturated patch `P` meeting the leaf `t₀`.
5. Lines: for `a(t) ≠ 0` every magnetic line of `S_t` meets every `K` orbit of `S_t`;
   31 (analytic in magnetic time) along `Φ_w ∘ γ` and `ρ_w ∘ γ` propagates `Φ_w = ρ_w`.
6. Open zero-speed intervals: 32 and agreement of two affine rotation fields on an open set.
7. Assembly: `s` is open on `V`; the bad label set is open and inside `{a = 0}`, hence in an
   open zero interval, contradiction.
