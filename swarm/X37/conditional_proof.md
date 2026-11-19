Last updated 2026-11-18 23:07 by X37

# The imaginary second jet on the diagonal

For every characteristic-zero invariant vacuum line jet of (AX) through stage 9, assume k0 = 1, s0 = 0 and g0 = -8h0 with h0 nonzero, in M31's normalization. Write r_j + i y_j for the j-th coefficient of M31's m. If r2 = r3 = 0, then y2 = 0. The argument applies over any characteristic-zero extension and the hypotheses r2 = r3 = 0 must be supplied separately.

## Passage from the raw equations

On r2 = 0 put b_j = s_j + (j+1)y_(j+1)/2. The raw stage-5 row gives (16h0+g0)b1 = -g0 y2. Hence b1 = y2 on this diagonal. For a counterexample put B = b1 and assume B nonzero. Use B as a coordinate, leave the a_j unchanged, and divide all y_j, all free r_j and the b_j for j >= 2 by B. These are invertible rational substitutions wherever B is nonzero. In particular the scaled y2 equals 1. The surviving variable named s2v in conditional.py is b2/B.

Start with the exact Cartesian conditions of the requested nominal stage from M31's qexp.QEng. Its earlier elimination of the transverse coefficients requires g0 nonzero, which holds here (M31/theorem.md, Fact E). The script conditional.py chooses the D[j-1,0,1] rows for the successive y_(j+1) and the T[j,1,0] rows for a_j starting at j = 2. It subsequently uses further affine rows with monomial pivots in h0 and B. The code checks both linearity and the allowed factors at every step.

For any selected row c*x - n = 0, c is a nonzero rational times h0^i B^j and n is independent of x. A solution has x = n/c. Replacing a different row F of x-degree d by c^d F(n/c) preserves its vanishing on this domain. Conversely one recovers x by this formula, in reverse pivot order. Dividing a row by a power of h0 or B and by a nonzero rational factor preserves its zero set. Zero rows and repeated monic rows may be deleted. Induction gives an equivalence on h0 B nonzero. The saved pivot lists include the row label and the exact pivot after clearing previous denominators.

## Exact checks

At stage 10 with r2 = r3 = 0 the reduction has 16 equations in h0, B and b2/B. Introduce tt and append h0*B*tt - 1. The script lift.py clears rational denominators in each equation, computes multipliers in Singular for the constant 1, and multiplies them with the integer generators in a separate FLINT calculation over the rationals. Equality to the constant polynomial 1 excludes a simultaneous zero in every characteristic-zero extension. This calculation does not require an assumption on the sign of h0 or B.

## Stage 9 by three univariate resultants

The same implication holds already at stage 9. Use the stage-9 export generated at level 9. After the named substitutions and the additional affine unit pivots of conditional.py, the only variables are h = h0, b = b1, and W = b2/b1. Substitute b = h*V. In each equation all exponents of h now have the same parity, as verified term by term in parity.py. Remove the lowest power of h, then replace h squared by H. Reduce successive rows by earlier rows by exact multivariate division, preserving their joint ideal. The four retained equations have total degrees 2, 3, 4 and 5. Replace V by 1/Z, clear powers of Z and remove monomial factors in H and Z. Here H and Z are nonzero because h and b are. Apart from those units and nonzero rational constants, the label of each equation identifies its source row.

Let A, B, C, D be the resulting polynomials labelled T[2,3,0], T[0,2,3], T[2,1,2], T[2,0,3], respectively. Compute P = Res_Z(A,B), Q = Res_Z(A,C), R = Res_Z(A,D), S = Res_Z(B,C). At every step remove powers of H and normalize by a nonzero rational constant. A common zero of the four original rows gives a common zero of P, Q, R, S in (H,W). Consequently its H-coordinate is a common root of Res_W(P,Q), Res_W(P,R), Res_W(P,S). These nonzero univariate polynomials have degrees 31, 33 and 51. The first two have gcd of degree 8. The gcd of all three is 1. This is a contradiction. Vanishing of each resultant at a common root follows directly from the Sylvester determinant, including specializations that lower a leading degree. Removing powers of H is valid on the stated domain.

The exact FLINT computation is resultants.py, with the three monic-polynomial hashes in runs/diag_s9_resultants.txt. Thus r2 = r3 = 0 implies y2 = 0 at every such stage-9 point and at higher stages. The full diagonal assertion would additionally require a way of establishing its antecedent or excluding the remaining charts.

The four primitive integer equations are stored in stage9_equations.json (69 terms, 3,539 bytes). The standalone checker verify_resultants.py reads those integers and computes the resultants and gcds in Singular without FLINT. It reproduces the degrees 31, 33, 51, 8, 0. As a fault check it shifts each equation by its value at (H,Z,W) = (1,1,1), planting a common zero with both guards nonzero. It then finds a final gcd of degree 1. Run `bash swarm/X37/replay.sh exact` to reconstruct the four equations, compare them byte for byte with the archive, and run both exact checkers. The independent native M27 stage-9 export with r2, r3 appended also yields [1] for y2 inverted at both 65521 and 32009; see `bash swarm/X37/check_diagonal.sh 9 append`. These are modular checks of the full diagonal under the same two additional hypotheses.
