# The planar system embeds in the general system

## Lemma

Consider L2/M7's local closed-line tower at a generic axis point, with the same normalisations and nonzero unit denominators. Impose a planar axis and the reflection constraints

    tau=0, q=0, f_n=0,
    c_n,k,cos=0 for every nonzero angular harmonic.

Then the map components T_n and Pn_n are even functions of z, and Pb_n is odd. Every Phi_n is odd in z. Consequently the general Phi_2,...,Phi_{N+1} residual map, restricted to this subspace, consists exactly of the planar residual map and identically zero cosine rows. Every zero of the planar system is a zero of the general system at the same Taylor/radial truncation. The assertion holds over the real numbers and over either finite field used in X1.

### Proof

Let R be reflection across the plane of the axis, so R t=t, R n=n and R b=-b. The initial map X_1 satisfies X_1(s,-z)=R X_1(s,z). With tau=0, differentiation in s commutes with R. Differentiation in z reverses the parity, so X_{n,z}(s,-z)=-R X_{n,z}(s,z). Euclidean dot products are invariant under R. Thus X_m dot X'_{n-m} is even, and both its z derivative and X'_m dot X_{n-m,z} are odd. The formula for Phi_n is therefore odd whenever the lower X_j have the asserted parity.

The eliminated tower preserves this parity by induction. In equation (b), the lower-order dot product is odd, c_n contains only sine harmonics, and angular antidifferentiation gives an even T_n; the free angular mean g_n is also even. Equation (a) and the mean radial force equation then give an even Pn_n. In the Jacobian equation (c), a spatial reflection and reversal of the angular coordinate contribute two minus signs, so the Jacobian is even. The operator D[Y]=n sin(z)Y+cos(z)Y_z maps odd Y to even functions and even Y to odd functions. Its kernel cos^n(z) is even. Choosing f_n=0 and the same top-cosine gauge as M7 therefore selects an odd Pb_n. This completes the induction. Angular differentiation and finite Fourier projection have the same parity algebra over the stated fields (their characteristics are not 2), so the coefficient statement follows there as well.

## Consequence for the proposed local decision

The general off-solution function count through Phi_5 is -1, while the reflection subfamily through Phi_5 has count zero. These are compatible: a nonlinear zero set may lie in a special subspace where the Jacobian rank changes. A solved planar control through Phi_5 is simultaneously a solved general-system truncation. Therefore that same finite truncation cannot exclude the entire varying-B0 branch. A possible obstruction must restrict a precisely specified nonplanar stratum, use further Taylor prolongation of Phi_5, or continue to later radial conditions such as Phi_6. Even success at every finite Taylor degree would still require a compatible infinite extension and a convergence argument for analytic existence.

This lemma does not assert that the planar control actually has analytic solutions, or that any local finite jet has a periodic/global extension. A count-zero control and a finite-precision zero are not existence theorems.

## Simple curvature zero

The same proof applies to the regularized tower with sig'(0)=0,
kap=-sig' nu/sig^3, and sig(0),nu(0),sig''(0),j1 nonzero. Division by
s is the linear map T(a)=(a-a(0))/s, which commutes with angular reflection.
Its numerator constant is imposed separately as a point equation. Each
normal numerator is even, so its sine point rows vanish identically;
the cosine point rows and the even mean-force point rows must still be
imposed. For S4 the five automatically zero rows are the sine entries of
pt_a2 (one), pt_a3 (two), and pt_a4 (two). All other point equations are
retained by the planar solver. Thus a planar zero of the regularized Phi
and point equations is a zero of the full general regularized tower.
