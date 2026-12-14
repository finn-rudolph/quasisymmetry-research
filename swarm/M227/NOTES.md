STATUS 12:45 | now: designing the coefficient interface for X156 §3 | since last: read brief, X156 §3, review §4, M212/M218/M219/M221 | next: skeleton of false_of_place_mw with named lemmas, build

# M227 notes

## Plan

X156 §3 needs leading-coefficient calculus at the place over `m = ∞` (coefficients in the algebraic
closure of ℂ(r), `d/dr` acting termwise). Isolate this as ONE general open library lemma
(`exists_puiseux_coef`, file `QS/Lib/MomentFieldDependenceSeries.lean`): coefficient maps
`coef : ℚ → K → κ` into a differential field `(κ, ∂)`, additive, leading-term multiplicative,
nonzero at the order, zero below, `∂_r` termwise, `∂_ζ` raising orders, chain rule, coefficients
algebraic over ℝ(ι, ρ). Then prove X156 (7)–(15) from it and M219's lemmas.
