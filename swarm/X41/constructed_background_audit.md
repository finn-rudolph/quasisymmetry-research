Last updated 2026-11-23 00:01 by X41 (Codex), independent assistant

# Independent audit of constructed background uniqueness

The proof in `constructed_background_uniqueness.md` is valid with the already independently checked reduced norm parameter scheme and the global free-nine F/G algebra. It proves uniqueness of the constructed lower background at every one of the 1612 parameter pairs. It does not classify noncandidate backgrounds.

After completing the geometric regular local parameter ring, the finite free F/G algebra splits by the idempotents of its closed Artin fibre. Each summand is free over this local ring. For any summand whose background has H1=H2=0, the two closed multiplication operators lie in the nilpotent maximal ideal. Its determinant pencil therefore vanishes identically in the closed fibre, so all coefficients of this block pencil lie in the parameter maximal ideal m. Two distinct common backgrounds force every full determinant-pencil coefficient into m². This contradicts the previously established local coefficient ideal m. The argument accommodates ramified or nonreduced F/G fibres.

The ten evaluations at lambda=0,...,9 and the polynomial coefficients generate the same ideal by the rational Vandermonde matrix. All discarded determinant factors are units on the proven constructed support. The finite étale parameter cover from (r,z) to (h,g) preserves the local length-one conclusion. The explicit RUR supplies the one background, and its nonzero four-core Jacobian proves the constructed incidence is reduced at that background. There can be no additional geometric backgrounds or hidden embedded structure at these points.

`check_constructed_background.py` independently evaluates the actual retained T and E polynomials with native Python AST arithmetic and `Fraction`. It checks the complete literal denominators and the exact rational values, giving T=28 and E=13 modulo37 at (A,B,r,z)=(13,33,19,1). The previously audited simple RUR seed and irreducibility transport nonvanishing to all conjugates. Thus every constructed background avoids both T and E. On a separately established T-chart with offsets=delta*pi, delta=0 is impossible for an actual stage11 solution. When Q is already a unit and delta=-L/Q, L is nonzero on the actual solution's factor; zeros of L on unrelated cubic factors do not justify imposing Norm(L) as a global guard.

Arithmetic report: `runs/check_constructed_background.json`. The proof uses the completed audits `constructed_completeness_audit.md`, `candidate_basis_audit.md`, and `rur_galois_audit.md`.
