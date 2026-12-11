# X130 result

| Statement | Result |
|---|---|
| `QS.algebraicCentre_positionPole` | **Proved.** The original hypotheses supply the bounded chart and the contradiction. |
| Frozen `QS.NoSurfaceAlgCentre` | **Proved.** The public theorem is `QS.NoSurfaceAlgCentre.proof`. |

## Proof

The position sum s is transcendental over the algebraic base by the dimension hypothesis, so s is nonzero. The two slope guards give c, d and s the same negative order. At any faster exact shift, transversality determines the valuation of D²(cd). The cleared velocity trace contradicts that valuation. Thus E=D/s preserves every valuation cutoff. Its logarithmic derivatives of c and d bound the normalized velocities, and the monic η coefficient in Dᵤ bounds normalized η.

The frozen rows at indices 0, 1 and 2 and the first two homogeneous layers of the vector field suffice. Their residue equations force l=e=0 and m²=8(r²−1). The stationary calculation handles r algebraic over ℚ. For transcendental r, a polynomial Macaulay matrix has 42 rows and 43 monomial columns. At r=2 modulo 1009 an invertible minor determines its projective kernel point, which violates a monomial identity. The adjugate transfers this obstruction to ℚ(r). An eight-by-eight minor handles l=0.

Finally take the minimum of the five normal orders. It is positive and finite because one normal is δt/s. In the quotient above that order, all products of two normals vanish, yet a normal survives. The induced differential equations give a five-by-five matrix with unit determinant annihilating every normal. The generic determinant is certified at conic parameter 1, and the stationary determinant over the quadratic algebra with ω²=−1. This gives the contradiction. The full derivation and commands are in [position_pole.md](position_pole.md).

## Scope and reusable lemmas

The route uses the three frozen rows directly and stops after the first surviving normal order. It bypasses the varying-ratio integration and the extra metric rows in the source route. The local chart exclusion applies to any position chart with these three vanishing rows, an integral normalized alphabet, a scale of positive finite order, filtration-preserving scaled derivation and nonzero profile difference. The algebraic-centre and dimension hypotheses enter upstream when constructing that chart.

`QS.specialized_kernel_binomial` transfers a failed binomial identity from a specialized kernel point across an injective evaluation of the coefficient ring. `QS.TStar.exists_first_cutoff` constructs the quotient retaining the least positive order of a finite vector. Both lemmas are independent of the MHD chart.

No gap or frozen-statement amendment arose. A generalization to weighted charts with other residue curves was outside this lane.

## Verification

The proof implementation is commit `a8c4a19`, with its speed estimate at `7501ec1`. All three generated Lean data files come from the hash-pinned frozen TStar4 source. Their generators and output hashes are registered in `lean/STATEMENTS.md`. Both large-integer lints found zero coefficients of magnitude at least 2⁶⁴. The ground checks compare the polynomial identities to the frozen rows, verify the modular and rational inverse matrices, and verify ideal membership in the normal calculation.

`swarm/sw lean X130 lean/check.sh` passed. The build covered all 749 project files. The register checked all 200 frozen hashes, the forbidden-construct pass found zero hits, and the status table reports `QS.NoSurfaceAlgCentre.proof  frozen  proved`. Both this public theorem and the module-local `algebraicCentre_positionPole` have exactly the axioms `propext`, `Classical.choice` and `Quot.sound`.
