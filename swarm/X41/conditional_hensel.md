Last updated 2026-11-22 17:09 by X41 (Codex), structural assistant

# An algebraic stage-11 resonance from Hensel lifting

Evidence: exact construction with a complete written argument, unrefereed. The finite-flat and graph identities have the independent internal audit in `conditional_audit.md`; the successful finite-field seed, direct original-J control and scalar certificate evaluations are recorded in `positive37_control.md` and `runs/positive37_control.json`. Section 7 proves existence of an algebraic stage-11 resonance and its local isolation after fixing the free top tail. Necessity of the candidate low-normal formulas on every background is not assumed or proved.

## 1. Rings and exact hypotheses

Write X=a2, Y=a3 and define

    D=h*g*(g+8h)*(g+16h)*(g-2h)*(g-8h),
    S=Q[h,g,1/(g*(6h+g)*(2h-g))],
    R=S[1/D],
    A=R[X,Y]/(F,G).

Here F and G are the stored conditional cubic and quartic of `runs/candidate_presentation.json` and `runs/quadratic_elimination.json`. By `parameter_structure.md` Sections 3 and 6, and its independent audit, A is finite locally free of rank nine over the domain R. In particular it is R-torsion-free. This theorem concerns the explicit conditional family and does not require low-formula necessity.

Let R_all be the distinct nonzero residual polynomials of the conditional stage-11 presentation; the current deduplicated input has thirteen. Its ideal in R[X,Y] is denoted I_all. Put

    H1 = residual labelled D[0,0,7],
    H2 = residual labelled D[6,0,1],
    I_core=(F,G,H1,H2).

Use the exact stored residual polynomials, before substituting Y=-V/U, for H1 and H2. The graph remainders are different representatives obtained after a further coordinate localization. Nonzero rational scalings and the recorded parameter units do not change these ideals. The presentation supplies F,G,H1,H2 as residual generators up to those units, so I_core is contained in I_all.

The exact arithmetic input for the descent is the following stronger statement: for every remaining residual f in R_all, its class in A becomes ZERO after inverting the nonzero base polynomial

    d=Res_X(P,U) in R.

This is what the checked zero graph-remainder identities imply. The graph identification of A[1/d] with the corresponding monic-P algebra is scheme-theoretic, and all additional multipliers M,S in those identities are units on R. Thus this is equality of classes, not merely pointwise vanishing on reduced roots. The relevant identities and guard audit are in `conditional_audit.md` and `runs/check_conditional_singular.json`.

## 2. Exact descent lemma and equality of all thirteen equations

**Lemma.** Let R be a domain, M an R-torsion-free module, and 0!=d in R. The localization map M -> M[1/d] is injective.

**Proof.** If m maps to zero, localization gives d^n*m=0 for some integer n>=0. The scalar d^n is nonzero in the domain R, so torsion-freeness gives m=0. This proves injectivity. QED.

Apply the lemma to M=A. Every residual other than the four core generators has zero class already in A, hence belongs to (F,G) in R[X,Y]. It therefore belongs to I_core. Together with I_core contained in I_all, this proves

    I_all=(F,G,H1,H2) in R[X,Y].

No E41 or Res_X(P,U) guard is required in this ideal equality. The localization by d was used to check a class; torsion-freeness removes that localization from the conclusion. The factor 6h+g remains in R because it is part of the proved finite-flat chart. All original D guards also remain. Nothing here treats 6h+g=0 or D=0.

The distinction in the hypothesis matters. If one only knew that a remaining residual belonged to (H1,H2) AFTER localization, rather than that its class vanished in A after localization, one would have to descend through A/(H1,H2). That quotient need not be R-torsion-free, so the argument would not follow. The present zero-remainder input permits descent directly in A.

## 3. Conditional Hensel certificate

Fix a prime p. Let q1,q2,q3,q4 be integer polynomials in the four variables (X,Y,h,g) that represent F,G,H1,H2 up to nonzero rational scalars or parameter units of R. For example, clear rational coefficient denominators and use any primitive integer normalization. Require an exact identity showing each chosen q_i differs from its intended core generator by a unit of R; this prevents accidentally testing an unrelated numerator or omitting a nonunit parameter factor.

Suppose a residue vector

    xbar=(Xbar,Ybar,hbar,gbar) in F_p^4

satisfies all three conditions:

1. q_i(xbar)=0 in F_p for i=1,2,3,4.
2. det[d(q1,q2,q3,q4)/d(X,Y,h,g)](xbar) != 0 in F_p.
3. D(xbar)*gbar*(6hbar+gbar)*(2hbar-gbar) != 0 in F_p.

The first two conditions are exact finite-field arithmetic tests on these four integer polynomials. They are not a unit-ideal inference from modular elimination.

**Conclusion.** There exists a unique xi in Z_p^4 with xi mod p=xbar and q_i(xi)=0 for all four equations. It is a characteristic-zero solution of all thirteen conditional residual equations, and the four-core conditional incidence scheme has a reduced isolated geometric point there.

**Proof of existence and all residual equations.** The multivariable Hensel lemma applies to the integral polynomial map q:Z_p^4 -> Z_p^4 because its Jacobian determinant is a unit at xbar. It supplies the unique lift in that residue class. Condition 3 makes every parameter denominator defining R a p-adic unit at xi, so evaluation defines a homomorphism R[X,Y] -> Q_p. Every allowed rational scalar is nonzero and therefore invertible in Q_p, whether or not it is a p-adic unit. Thus q_i(xi)=0 implies F(xi)=G(xi)=H1(xi)=H2(xi)=0. The ideal equality in Section 2 then gives every residual f(xi)=0. QED for these conclusions; isolation and algebraicity are justified below.

Uniqueness means uniqueness within xbar+p*Z_p^4 for the four-variable system. It does not mean that the full global solution set has one point. In particular, hbar and gbar are prescribed residues, not fixed characteristic-zero values: the Hensel step solves for h and g together with X and Y.

## 4. Why rational identities with p-denominators are sufficient

The reconstruction identities and ideal membership relations are proved over Q. They need not have a well-defined reduction modulo p in their original presentation. A coefficient 1/p is a valid element of Q_p. Once the four integral polynomials have been lifted to an exact Q_p zero, every rational identity with the stated nonvanishing parameter denominators may be evaluated there.

Consequently, a failure of a high-normal reduction pivot or a rational denominator to reduce modulo p does not invalidate this forward lifting argument. It would invalidate an unqualified assertion that the original jet system and the reduced system were equivalent over F_p. That modular equivalence is neither assumed nor needed here. The modular tests concern only q1,...,q4; the return to the original equations takes place over Q_p.

This observation does not excuse a vanishing variable-dependent denominator at the lifted point. All such denominators used in the actual reconstruction must be nonzero there. The exact recorded D/S guards ensure this for the present conditional reconstruction. If an additional reconstruction denominator is discovered, its nonvanishing must be checked separately before invoking the conclusion.

## 5. Algebraicity and the precise isolation statement

Let K=Q(xi_X,xi_Y,xi_h,xi_g), a finitely generated field contained in Q_p. The Jacobian determinant of q at xi is nonzero in K because it is a p-adic unit. Differentiate the identities q_i(xi)=0 in the K-vector space of Kahler differentials Omega_(K/Q). The chain rule gives

    Jac(q)(xi) * (d xi_X,d xi_Y,d xi_h,d xi_g)^T = 0.

The matrix is invertible over K, so all four differentials vanish. These four elements generate K as a field, so Omega_(K/Q)=0. A finitely generated field extension of a characteristic-zero field has differential dimension equal to its transcendence degree. Hence trdeg_Q K=0: K is a finite algebraic extension of Q.

Thus xi itself is an algebraic point, with a chosen embedding K -> Q_p. This is stronger than merely deducing some algebraic point from the Nullstellensatz. At each geometric point obtained by embedding K into Qbar, the square Jacobian remains invertible. The Jacobian criterion, or the formal implicit function theorem, makes the local four-core scheme reduced and zero-dimensional. Since I_all=I_core on R, the same holds for the thirteen-equation conditional incidence scheme. The argument does not require a global zero-dimensionality theorem for that scheme.

The isolation statement is limited to the conditional four-coordinate incidence scheme, where the low-normal formulas have already been imposed and the affine background variables reconstructed. It does not prove isolation in the full normalized jet scheme, because necessity of those low formulas is still open. Any known free top-tail coordinate must also be fixed or quotiented before calling the reconstructed jet point isolated. Nor does this argument by itself prove that its parameter pair is isolated in the projection of the full resonance scheme. A p-adic embedding does not prove the existence of a real embedding or a real resonance.

## 6. Return to the original normalized Jacobian and the p=37 seed

Assume the exact high-normal and affine reconstruction identities of the conditional presentation on D!=0. At the algebraic point above, reconstruct the background coefficients, the low normal coordinates from their candidate formulas, and the remaining normal coordinates from the saved affine pivots. All denominators are nonzero in K. These identities imply the ORIGINAL stage-11 normalized Jacobian equations

    J_11(a,h,g)*v=0,  v_s0=1.

The normalization makes v nonzero. This is an actual characteristic-zero resonance constructed inside the conditional family, regardless of whether that family is complete. It is not a nonsymmetric solution of the nonlinear jet equations or a solution of the original equilibrium problem.

The exact finite-field seed and all control data are in `positive37_control.md`. In variable order (X,Y,h,g), the seed is

    xbar=(13,33,1,19) in F_37^4.

The control verifies simultaneous vanishing of the four core equations and all thirteen residuals, a unit square Jacobian determinant, nonvanishing of all required parameter guards, and nonvanishing of C,E,K. It also directly checks all 87 rows of the reconstructed original J11 over F_37 and their ranks. Those original-J modular checks are additional controls; the characteristic-zero existence proof uses Hensel followed by the exact rational reconstruction identities, not an unsupported good-reduction inference.

For a separate hand check of the small determinant reported in the control, elimination in its displayed four-by-four matrix gives first pivots 10 and 11 and the remaining two-by-two matrix [[12,7],[31,20]]. Thus its determinant is 10*11*(12*20-7*31)=14 modulo 37, as reported.

## 7. Actual existence and local full-incidence theorem

**Theorem (exact construction, written proof unrefereed).** There is a number field K with an embedding into Q_37 and a characteristic-zero normalized stage-11 resonance over K on the original guarded parameter chart. Its chosen p-adic embedding has

    (a2,a3,h,g) congruent to (13,33,1,19) modulo 37.

After fixing the free top-tail coordinate a8=0, this point is reduced and isolated in the FULL normalized incidence scheme, including variable h and g. In particular the characteristic-zero normalized stage-11 failure set is nonempty over Qbar. This theorem does not assert a real point or that h=1,g=19 as exact characteristic-zero numbers.

**Proof.** The exact control establishes all hypotheses of Section 3 with p=37. Hensel therefore gives xi in Z_37^4. Sections 2-4 show that it satisfies all thirteen conditional equations over Q_37. Section 5 proves that its coordinates generate a number field K and that the conditional incidence is reduced and isolated at this point. The reconstruction identities then give a background jet and a nonzero normalized vector v over K satisfying the original J11*v=0 with v_s0=1, as explained in Section 6.

It remains to upgrade conditional isolation to the full normalized incidence. The scalar control establishes that C and E are nonzero at the residue seed and have valid integral representatives there. They therefore remain nonzero at xi. On D*C*E!=0, the exact four-operation certificate of `runs/offset_linear_certificate.json.gz` expresses two independent linear forms in (u1,u2) as combinations of the FULL shifted equations. Their determinant is a nonzero rational multiple of h^2*g*(8h+g)*C*E. Inverting this determinant puts u1 and u2 themselves in that full ideal. The original linear u3 equation has invertible coefficient proportional to (8h+g)*C, so u3 also belongs to the full ideal.

Consequently imposing the three candidate low-normal formulas adds no equations to the localized full ideal: they already belong to it. The previously checked high-normal and affine background eliminations are triangular coordinate eliminations with invertible pivots on D!=0. Hence, with the free a8 fixed, the full normalized incidence and the conditional thirteen-equation incidence are scheme-theoretically identical in a neighborhood of xi. The latter is reduced and zero-dimensional by the square-Jacobian argument. This proves the claimed local full-incidence isolation. The independent C*K chart recorded in `runs/offset11_linear_certificate.json.gz` is also valid at the seed, but the C*E certificate alone suffices. QED.

The top-tail product described in `structural_analysis.md` Section 7 explains the qualification about a8. Restoring that free coordinate restores the corresponding smooth one-dimensional local product; it is not an isolated point of the unquotiented incidence scheme.

This theorem establishes a local incidence component and its single parameter image. It does not prove global finiteness of Gamma11, classify its other points, or rule out a different incidence component whose projection passes through the same parameter pair. The remaining global necessity and parameter-stratum questions are unchanged.
