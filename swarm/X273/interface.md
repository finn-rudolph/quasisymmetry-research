# The mixed profile inputs for X274

Use the generic interface described in [NOTES](NOTES.md). In namespace
`QS.ClockProfile`, `s : Kind` is fast or linear. Use `s.O` with
`s.reduce : s.O →+* ZMod s.prime`. I supply `hz.emb`, `hz.injective`
and `hz.domain` in the presence of the given root, both embeddings.
Use `s.minor .f`, `s.minor .h`, `s.minor .k` in
`Polynomial (Polynomial s.O)`. The common monic quadratic is
`s.factor`, of degree two. The last-column quotients can be
`(f.coeff 25) /ₘ s.factor` and so forth, or chosen from the divisibility
proof if needed. See `Kind.Checked.bounds`, `Kind.Checked.zero` in
[Check](../../lean-pressure/QS/Lib/ClockProfileCheck.lean). The only change
in evaluation is that the first coordinate is now `(s.d : ℂ)*x.D`.
No change is needed in a generic theorem for arbitrary complex inputs.

## First modular test

```sh
SW_MEM_GB=2 swarm/sw run X273 swarm/X273/modular.py
```

The function `minors(case)` returns `p,b,f,h,k`, where case 3 means fast,
1 means linear. Each minor is a list of flint nmod_poly, so f[j][i] is
the integer residue of the coefficient of D'ⁱ Wʲ. The variable D' = dD
clears both exceptional values. In each row, after clearing denominators
in the basis (1,G), multiply by d⁶ and substitute D=D'/d. Divide column
three (zero-based F³) by D' − dβ before taking any determinants.
An individual minor therefore evaluates as d¹¹⁹ times the original
integral normalized minor at D'/d. The residue checks give

| profile | p | d mod p | dα, dβ | f,h,k at (1,1) |
|---|---:|---:|---|---|
| fast | 65519 | 18891 | 25245, 62767 | 7466, 65105, 27696 |
| linear | 65449 | 19748 | 45583, 47393 | 25221, 41427, 44843 |

This reproduces 1248 and 1184 and gcd 1 for both profiles. Python is
evidence for the intended checks only. The degree 1184 is only observed
after reduction. Use the bound 1186 for the second scaled determinant.
