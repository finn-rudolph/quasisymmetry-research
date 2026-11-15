# X21 second-referee audit: X19 rotational exceptions

Status: **ACCEPTED with the explicit hypotheses and limits below**. This is an independent written audit of X19's accepted statements, not an independent Cartesian stage-equation assembly. The latter is the parent X21 agent's separate task. I read `X19/theorem.md`, `axis_profiles.md`, `blowup_geometry.md`, `resonance_rigidity.md`, `secular_rigidity.md`, their audit notes, the pencil-generation/certificate scripts, and the needed X17/X15/M18 geometric inputs. I rederived the arguments below before comparing the earlier audit notes.

Dependencies: the X15 embedded symmetric-low-jet manifold N_L (dimension 3L+14), the complete vacuum symbol theorem, M18's explicit transfer formula, X17's finite-type/lifting theorems, and the indicated exact rank inputs. Their independent audits belong to the other X21 workstreams. No numerical rank or inference from modular rank *upper* bounds is used here.

## Verdict table

| Statement | Verdict | Scope/evidence |
|---|---|---|
| X19 Theorem 1 / axis_profiles A: new k²=1/11 exception | ACCEPTED | Explicit analytic field/mode, hand substitution and guards checked below. |
| X19 Theorem 2 / axis_profiles B: invariant classification | ACCEPTED | Real k≠0, R>0, z≠0; invariant sector only except at separately ranked seeds. Finite type justifies the dilation spectrum; Jordan chains are excluded. |
| Blowup B1 / X19 Theorem 3 | ACCEPTED | Requires the stated embedded incidence manifold of exactly the given dimension and a pure column outside the mixed span. Arbitrary-contact sequences and one-parameter formal arcs are covered. |
| Blowup B2: persistent D_L | ACCEPTED | Five stream-plus-A tails, all top tails; L≥7. The normalization uses the full symmetric family, not the six-parameter exceptional family. |
| Blowup B3 / X19 Theorem 5: triple-kernel stratum | ACCEPTED | Conditional on exact stacked ranks 18/20/22 at L=10/11/12. Does not classify one- or two-mode strata. |
| X19 Theorem 4: covered normal cones | ACCEPTED | Uses the listed exact directional/pure ranks. Seven samples alone cover only seven open cones. |
| Blowup B4 / X19 Theorem 4a: all real directions | ACCEPTED | Exact rational polynomial certificate checked independently below, including a new-prime Hilbert bound. Exactly the three listed real deficient directions. |
| Blowup B5 | ACCEPTED | Jointly analytic parameter/spatial families, or formal parameter series with spatially analytic coefficients on a common neighborhood. Does not cover completely formal spatial series or arbitrary nearby germs. |
| Resonance Theorem R / X19 Theorem 2a | ACCEPTED, subject to parent X21 independent rank reproduction | Embedded 27-dimensional singular family plus ranks 953/973/974 at stage 11 imply full nonlinear/formal germ rigidity. Proof is valid at both real embeddings of Q(sqrt(11)). |
| Secular Lemma 1 and Theorem 2 | ACCEPTED | Full angular cylinder, single-valued witness, constant-monodromy potential, and analytic spatial coefficient hypotheses are essential. |

No substantive error was found in these statements. The distinction between finite jets and germs, and between unrestricted local germs and globally single-valued angular families, must remain in the report.

## 1. Explicit k²=1/11 mode, guards, and lifting

Put rho²=R²+z², c=z/rho=tanh(t), s²=1-c² and m=rho²s². The metric is

    g=d rho² + m(dt²+d phi²),   B=C m^(-1)(k partial_t+partial_phi).

For a phi-invariant vector v=P partial_rho+Q partial_t+V partial_phi, write A=2P/rho-2cQ. Directly applying the divergence formula with volume density m and the Lie derivative of this metric gives the four equations in `axis_profiles.md` (4):

    P_rho+A+Q_t=0,
    k(P_t/m+Q_rho)+V_rho=0,
    k(A+2Q_t)+V_t=0,
    k V_t+A=0.

For P=(4/5)rho³cs², Q=rho²s², V=(k/5)rho²(-7+11c²), one has

    A=-(2/5)rho²cs²,   Q_t=-2rho²cs²,
    P_t/m+Q_rho=(2/5)rho(7-11c²),
    V_rho=(2k/5)rho(-7+11c²),   V_t=(22k/5)rho²cs².

The first three equations vanish; the last is (2/5)rho²cs²(11k²-1). This independently verifies the special ratio and discriminates against generic k. Moreover S_rhorho=P_rho=(12/5)rho²cs² is nonzero when z≠0.

The contraction h0=kQ+V=(2k/5)(2z²-R²) is harmonic and independent of phi. Therefore phi*h0 is harmonic: both factors are harmonic and their gradients are orthogonal. At general C the choice f=-C² phi h0 has Kf=-C h0=-B.v with K=C^(-1)partial_phi. Combined with div v=0 and S_v B=0 this is the full linearized witness system.

I also checked the guards without symbolic code. F=C²(1+k²)/R² and B_R=-Ckz/(Rrho) give

    G=2C³k(1+k²)z/(R⁴rho).

Since F_R=-2C²(1+k²)/R³ and G_z=2C³k(1+k²)/(R²rho³), the cylindrical determinant is

    W=-F_R G_z B_phi=4C⁶k(1+k²)²/(R⁶rho³).

Thus the source's R>0,z≠0,Ck≠0 hypotheses place the background in U. Its extra mode is transverse to N_L already by base strain, so all regular-rank criteria fail. The normalized witness is unique on U; consequently |B|²|K|²=1+k² distinguishes 12/11 from the original family's 2.

## 2. Invariant-mode classification and finite spectral argument

For k²≠1 let a=k²/(1-k²), d=(1+k²)/(1-k²), b=2k/(1-k²). Subtracting the last two strain equations and using divergence gives, reversibly,

    P/rho=cQ+a Q_t,  P_rho=-d Q_t,
    V=-bQ+V0(rho),  P_t/m-d Q_rho+V0'/k=0.

The transverse Hessian restriction in the B-perpendicular basis
(e_rho,(e_theta+k e_phi)/sqrt(1+k²)) is diag(0,-k cos(theta)/(rho² sin²(theta))). Its tracefree part is nonzero on the stated domain. Hence X17's order-nine finite-type theorem applies. Dilation preserves the local equation space and phi invariance; on this finite-dimensional complex vector space its Jordan decomposition is legitimate. This proves completeness of powers of rho times polynomials in log rho, rather than assuming a separated ansatz is complete.

For an ordinary dilation eigenvector with coordinate weights P=rho^(lambda+1)p, Q=rho^lambda q, V=rho^lambda v, the first two equations give

    p=cq+a q',  (lambda+1)p=-d q'.

The separate cases q=0 and lambda=-1 give precisely rotation and axial translation. Otherwise

    q=A cosh(t)^(-beta),
    beta=(lambda+1)(1-k²)/(1+k²(lambda+2)),
    p=e c q,  e=d beta/(lambda+1),  v=-bq+v0.

The denominator cannot vanish for a nonzero eigenfield: the equations would force (lambda+1)cq=0 on an interval. Neither beta nor e vanishes in the remaining case. With w=cosh²t, the final equation requires

    [(e(1+beta)-d lambda)-e beta w] w^(-beta/2)

to be constant. Differentiating in w forces beta=2 and e(1+beta)=d lambda. The resulting lambda(lambda+1)=6 gives lambda=2 or -3. The first yields k²=1/11; the second yields excluded k²=1. This remains valid for complex lambda and excludes other eigenvalues.

The Jordan-chain tests are also sufficient, since any longer block contains a length-two block. At lambda=-1 the residual contains independent nonconstant terms log cosh(t) and sinh²(t), with the latter's coefficient -1/d nonzero. At lambda=0 a chain forces beta0=2 and hence k²=-1/5, impossible for real k. At lambda=2,k²=1/11, differentiating the first-two-equation solution in lambda gives the only inhomogeneous solution modulo the eigenmode. Here beta=10(lambda+1)/(lambda+13), so beta'(2)=8/15; the final residual has unavoidable log(w) coefficient 32/75. Constants and w^(-1) cannot cancel it. Thus no omitted generalized eigenvectors exist. For k²=1 the source correctly uses X17's direct five-dimensional invariant calculation instead of this singular reduction.

The conclusion is only an invariant-sector classification for generic k. The complete seven-dimensional V(B) result at k²=1/11 additionally uses the stage-11 rank and finite-type injectivity.

## 3. Directional blow-up B1 and formal arcs

Select r=n-d-q independent equation rows; their zero set M is an analytic (d+q)-manifold containing every zero and N. Choose analytic coordinates (s,a) with N={a=0}. The remaining equations R satisfy R(s,0)=0 and DR(0)=0. Their second derivatives modulo im DE are exactly the corresponding Hessian columns: derivatives of the coordinate embedding contribute DE times a vector and disappear in that quotient.

In a projective chart a=r0 v(eta), analytic division gives

    F(s,r0,eta)=R(s,r0 v(eta))/r0.

At the seed, eta derivatives vanish, s derivatives have rank k(w), and the r0 derivative is half the pure Hessian column. The outside-span assumption therefore makes rank DF=k(w)+1. The selected divided-equation zero manifold P has dimension d+q-1-k(w). The assumed embedded incidence family lies in P, has that same dimension, and lies in r0=0; its inclusion is locally open by the manifold inverse-function theorem. Thus P equals that family near the point, excluding all zeros with r0≠0. This is a valid nonlinear zero-set argument, not merely a tangent-cone count.

For a one-parameter formal arc, choose a normal coordinate of minimal nonzero order as r0. Ratios of the other normal coordinates by r0 are formal series, so the projective chart is valid. R=r0 F=0 implies F=0 in the formal integral domain. Since r0 vanishes on the smooth selected F-zero manifold, r0 lies in the local analytic ideal of the selected F components; substitution contradicts nonzero r0. This verifies arbitrary finite contact order. No assertion for arbitrary multivariate formal maps follows just from one covered direction, as the source correctly notes.

If every real projective direction is covered, compactness supplies the ambient-neighborhood result. Seven successful sample directions by themselves do not supply that coverage; B4's separate polynomial certificate does.

## 4. Persistent tails B2 and resonance D_11

The six-parameter axis/center/scale family is embedded at a low stage: the affine Killing field determines axis line and speed (five parameters), and the potential gradient determines the remaining displacement of the spherical center along that line. This holds for either fixed nonzero resonant k.

A mode may have nonzero level-one data. The FULL symmetric family maps submersively onto (B0,K0) with B0.K0=1, since K0 may vary arbitrarily and two transverse derivatives of the invariant harmonic profile may vary independently. Subtracting an analytic symmetric tangent therefore sets the mode's level one to zero and changes no strain coefficient. The correcting tangent need not belong to the six-parameter exceptional family; the construction uses only that it is a full linearized solution.

At fixed first jet, the level-(L-1) symbol splits into stream (dimension L), A (two), and B (two). M18's formula gives

    T(stream)=2(H13 partial_y-H23 partial_x) Delta(psi),

surjectively onto homogeneous P_(L-4)(x,y) of dimension L-3. Both stream and A images stay in this fixed polynomial space for every valid second jet, even strained ones. Thus ker(T restricted to stream+A) has dimension 5. The X15 exact tail construction then gives the embedded family

    z=s+h+q_s(h)+k_top,   dim=6+5+(L+5)=L+16.

Recovery from levels ≤L-2, L-1, L proves embeddedness, not just a parameter count. Two B directions must not be added: their strain derivative can leave the stream image.

At such a finite-tail point, a normalized mode e with e_1=0 interacts with h only through (L-1,2), at equation level L. Its interaction with all level-L tails is absent because that would need e_1. The differentiated transfer obstruction remains in the stream image, so a level-(L-1) stream correction cancels it; complete symbol compatibility supplies a level-L correction. Products of either correction with the tails start at 2L-3>L. The corrected vector is therefore in the exact Jacobian kernel at finite tails, not just at infinitesimal tail values. Corrections leave low strain jets unchanged. This proves persistence for one mode at k²=1/11 and for three at k²=1.

At k²=1 the three modes are detected by the strain **one-jet**, which includes derivatives of strain; their base strain alone has rank only two. There is no contradiction with the zero-base-strain direction. The source distinguishes these notions correctly. At the new resonance the single mode has nonzero base strain.

For the original seed, dim D_11=27 and its projectivized three-mode bundle has dimension 29. With d=47,q=3,k(w)=20, B1 requires exactly 47+2-20=29, so its incidence hypothesis is met. B3 is likewise a valid equal-dimension argument: the derivative of the normal Jacobian matrix is the **stack** of the mixed maps; ranks 18,20,22 leave kernels 26,27,28, exactly dim D_L. A union-image rank would not prove this conclusion.

## 5. Independent exact pencil audit and characteristic-zero transfer

I independently regenerated all 25 degree-18 maximal minors from the saved rational pencil using a separate fraction-free determinant implementation, and checked equality to the published polynomial data. This does not reassemble Cartesian equations; it audits the entire algebraic certificate after its quotient-pencil input.

Reproduction files (all X21-owned):

- `rotation_pencil_check.py`;
- `rotation_pencil_verify.sing`;
- `runs/rotation_pencil_check.txt` and `.json`;
- `runs/rotation_pencil_singular.txt`.

Run completed in 13.129 seconds through `swarm/sw run X21`, with all output inside X21. The independent checks proved the isolated block determinant

    q=(a-2c/3)^2+(9/100)(b-40c/9)^2,

and the two block columns have no entries outside their two designated rows. Thus away from the single real zero-strain point, the full mixed rank equals two plus the reduced 21-by-18 block rank. Choosing columns complementary to the common kernel is valid for every direction: each pencil coefficient factors through that fixed quotient, so the same chosen complement identifies its whole domain for every linear combination.

Over Q, Singular independently reduced all 25 recomputed minors to zero modulo the candidate affine ideal and the point at infinity. At the **new prime 100019**, after denominator-unit checks, the homogeneous ideal has Krull dimension 1, multiplicity 4, and Hilbert numerator

    1+2t+...+18t^17-6t^18-30t^19-54t^20-77t^21.

This is the same Hilbert function bound as the older p=32003 certificate, independently reproduced at another prime. Its eventual value is 4.

The transfer direction is correct. At every degree, a modular nonzero coefficient-matrix minor remains nonzero over Q, so the characteristic-zero quotient Hilbert function is **at most** its modular counterpart. Hence there are at most four distinct projective characteristic-zero zeros of the selected-minor ideal. The two Gaussian-rational affine points, the affine origin, and [23/120:1:0] are four distinct verified zeros; they exhaust the locus. Only the origin and the point at infinity are real. Adding the isolated q=0 real direction leaves precisely the three possible deficient real directions. Exact rational rank evaluations at those points give the recorded 19,19,18; these individual ranks are part of the supplied exact matrix data, not independently rerun here.

This is a valid exact proof, not an inference that a finite-field zero set automatically lifts unchanged. The two nonreal candidate zeros need not actually make the *full* pencil deficient; for the real conclusion it suffices that the selected minors have no other zeros.

## 6. Resonance nonlinear rigidity, arithmetic interface, and formal germs

At k²=1/11 the geometric upper bound rank J_11≤1001-(47+1)=953 comes from N_11 plus the explicit transverse mode. A nonzero modular 953-minor at a split good prime gives the matching characteristic-zero lower bound over Q(k). Reduction at k modulo p is a homomorphism after inverting the checked denominators. Either real embedding of Q(k) is injective, so the same nonzero algebraic minor is nonzero at either sign of k.

The tangent basis obtained by imposing base-strain rows on ker J is legitimate: the exact kernel is TN plus one mode with nonzero base strain, so that restricted kernel is TN. Nonzero elimination pivots at the good prime produce a basis over the localized algebraic field reducing to the modular kernel. This is the required justification for using modularly computed tangent columns in the augmented lower bound.

The persistent D_11 has dimension 27. Differentiating J(z)e(z)=0 along D shows H(e,TD)⊂im J. Therefore the mixed increment is at most 47-27=20; adding the pure column raises it by at most one. The certified increments 20/21 establish the exact ranks 973/974, rather than relying on modular upper bounds.

Selecting 953 rows makes M 48-dimensional, and N is its hypersurface a=0. The remaining equations divide as E_j|M=a h_j. The augmented increment gives rank Dh=21. At every point of D the extra transverse kernel forces h=0: differentiating a h in that normal direction gives (da)e*h=0 with da(e)≠0. Thus the 27-dimensional D fills the 48-21=27 dimensional selected h-zero manifold. All h-zeros lie in a=0, so no E-zero can leave N. This excludes every contact order.

For formal spatial germs, a vanishes on that smooth h-zero manifold, hence a=sum c_j h_j locally analytically. Multiplying gives a²=sum c_j E_j on M. Substituting formally translated solution jets and using the integral-domain property yields a=0. Every strain coordinate vanishes on N, and then the formal translated strain vanishes identically. This correctly handles nonconvergent nonlinear formal germs; it does not rely on a sequence of actual points. For actual C^11/C^10 witnesses, recentered jets vary continuously and the same conclusion follows pointwise.

The complete seven-dimensional V(B) claim then follows from the separately verified finite-type theorem: stage-11 kernel projection through stage 9 removes high tails while retaining the witness eight-jet. Every mode lifts, and every member of V(B) is determined by that eight-jet. Therefore there are six Killing modes plus exactly the displayed exceptional mode.

## 7. B5 and full-angle secular rigidity: hypotheses matter

For a parameter family whose first nonzero strain coefficient is order k, the coefficients below k can be matched by a symmetric family using the Killing field coefficients and harmonic Cauchy data. The first difference is therefore a full linearized solution at the original seed. Its three normal amplitudes are constrained by B4 to log, P2, or the zero-base-strain combination.

The zero-strain combination is excluded for the stated spatially analytic families by a fixed dilation about the spherical center. The background is unchanged; modulo Killing fields the two Legendre modes scale by lambda^(-3) and the log mode does not. Thus the mixed zero-strain direction moves to a direction outside all three exceptions for lambda≠1 close to 1, contradicting B4. A common spatial neighborhood is needed because this changes the physical evaluation point. The source expressly excludes arbitrary completely formal spatial series; that limitation is correct and must be retained.

On a full angular cylinder, angular averaging is a separate valid obstruction. A single-valued gradient variation has constant potential monodromy, so averaging Kf=-B.v yields a constant equal to a combination of

    1, rho^(-1), rho^(-3)A(c), log(rho)+one function of c.

Radial independence eliminates all non-Killing coefficients. This is unavailable on an unrestricted angular patch, where -phi*h is a permissible harmonic potential variation.

The formal-family argument in `secular_rigidity.md` correctly aligns the lower-order Killing field by a formal Euclidean transformation, eliminates its axial translation coefficient by averaging (the nonconstant factor 1/rho prevents nonzero pitch), and rescales the remaining rotation. At the first nonzero strain order the equations then reduce exactly to the averaged linearization. Analyticity in the parameter converts vanishing strain coefficients into actual family rigidity. These operations preserve constant monodromy on a sufficiently small full-angle subdomain. No unrestricted local-germ conclusion follows, and none is claimed.
