Last updated 2026-11-27 15:13 by X55

# G, Proposition Z and G* audit

No gap found in the implications from their stated finite inputs. I checked the \(C^1\) normalized witness and
rank step, the analytic Frenet jet curve and its nonzero projected velocity, the symmetric-type alternative,
both compact maximum calculations, and the circle/Hessian conclusion. The corrections below concern scope,
formulas, projection and the interpretation of certificates. See [the reconstructed chain](realgeom.md).

1. **Re-centring and actual curves.** M66 §6.4 writes an equality involving \(N_L\) and \(N_{L+1}\) and
   identifies iteration on a projection with the stage tower. Corollary R1 is a pointwise criterion after changing
   the permitted top stream coordinates. Its tangent space is the kernel of the jet-equation Jacobian. A curve of
   projected stage-\((L+1)\) points supplies pointwise tests, whereas its derivative need not supply the
   re-centring velocity. An analytic lift also requires control on the chosen charts. Even a pointwise soluble
   analytic linear equation such as \(t^2 v=t\) can force a pole at a rank change. On the same guarded set,
   absence of all moving analytic arcs implies absence of arcs obeying the prescribed velocity. Proposition Z uses
   the former, with the symmetric-type exception. The graph note at af717400 already qualifies the claimed
   equality. [M66 Proposition R, Cor. R1 and §6.4](../M66/result.md) · [X53 verdict 12(c)](../X53/REVIEW.md)
2. **Correct derivative in the normalized slice.** M32 Lemma 5's follow-up and Prop. 6 use
   \(-2s_2(T-\tau)\) for the derivative of \(P+u_{11}\) after re-normalizing. At a normal-form jet it is
   \(-2s_2(T-\tau)+u_{11}(P+u_{11})\) in physical arclength. The unnormalized identity in Lemma 2(e) is correct.
   The two agree on the symmetric-type locus, which is all Cor. 7 uses. A general Prop. 6 must assume a nonzero
   corrected rate, or use another nonzero component of the second-jet velocity. [M32 §4](../M32/theorem.md) ·
   [M32 verdict, Prop. 6](../ORCH/referee_round3.md#M32) · [M37 H.5](../M37/theorem.md)
3. **G* normalization and its scope.** M37 Remark G*.1 writes \(D(wE)=0\) for a dimensionless relative weight
   \(w\). The fixed-scale function to maximize is \(wE/\kappa^2\) in \(F_0=1\) units. Omitting the curvature
   factor drops the \(2s_1E\) term. The proofs and the graph's odd-exponent polynomial use the right factor.
   The codimension-one wording in M37 §4 and M66 §6.3 needs a rank check on the actual stage-\(L\) zero set.
   The stationary equation is affine in a third-jet acceleration at fixed second jet. Its restriction can
   vanish identically on a component, as at unit weight on the invariant locus, or miss a component
   altogether. The 44 ratio values show neither coverage of all \(a\ne0\) at stage 9 nor any stage-10
   dimension. The two inputs \((A^*_L)\) and \((A^a_L)\) retain non-invariant symmetric-type jets whenever
   their respective equations hold. [M37 §4](../M37/theorem.md) · [M66 §6.3](../M66/result.md)
4. **Bounds from real samples and certificates.** M36's local rank-three statement at A and E can now be
   certified. Its global description of all non-invariant real jets as a 3-fold \(Y'\) remains open.
   M66's exact non-extension applies to the six-jets at A and E and relatively to nearby compatible jets.
   This supplies no dimension bound on the other sheets, on the regular chart's ends, or at \(\eta=0\).
   On the \(\eta=0\) stratum, the pointwise statement still has all jets on that stratum in scope. The
   claim “only for arcs with \(\eta=0\) identically” in M66's case table applies to a reformulated
   **field** implication. The regular-chart reduction for the closed-axis case uses M23's Boozer
   obstruction at its accepted-in-outline grade. [M36 §5](../M36/theorem.md) · [M66 §§4 and 6](../M66/result.md) ·
   [X55 §§4–5](realgeom.md)
5. **Finite stage, formal solution and convergence.** A field gives a compatible sequence of jets. Existence of
   jets for each separate \(L\) does not by itself construct a compatible real sequence. Even descending
   semialgebraic images can shrink toward an excluded boundary, for example the sets
   \(0<x\le1/n\) with guard \(x\ne0\). Ordinary Artin approximation treats a finite system \(f(x,y(x))=0\)
   without derivatives of \(y\). Treating derivatives as independent unknowns loses their differential
   relations. Differential versions need their own hypotheses, and the general several-variable strong
   formal approximation assertion can fail. Neither curve selection nor these theorems supply a converse
   to the field-to-jet step used here. [Artin, *On the solutions of analytic equations*, Invent. Math. 5 (1968), Thm. 1.2](https://doi.org/10.1007/BF01389777) ·
   [Rond, *Artin Approximation*, J. Singularities 17 (2018), §5.2, Thm. 5.30 and Remark 5.31](https://journalofsingularities.com/volume17/rond.pdf)

