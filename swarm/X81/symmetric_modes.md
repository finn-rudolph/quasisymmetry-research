# Nonzero non-Killing exponents on an arbitrary reflected tokamak

W is any up-down symmetric normalized direction flux, with d its vertical second derivative before normalizing W_zz=1, ell>0 the radial-to-vertical Hessian ratio and g=d². The profiles S,V are unrestricted. Here lambda≠0,±i can be complex and need not give periodic angular dependence. Use L=lambda/d, rho=1+gL², X=1/rho. Thus X and X−1 are units. Take the nonzero complex axis strain ratio (u,w) up to scale, allowing either component to vanish on the separate pure charts. No polynomial unknown for the full flux is required beyond its two lower free inputs on the ordinary mixed chart.

## Both strain entries nonzero

Set u=1, nu=Lw≠0 and K=gL/w=(rho−1)/nu. The six independent inputs are ell,g,nu,X,h,s, with h a free mode coefficient and s=S_1. Every admissible angular mode maps to this torus chart. Conversely the change can be inverted up to simultaneous sign on the complex guard: L²=(1/X−1)/g, w=nu/L. The vertical displacement below has its constant axis value M/L subtracted, M=(nu+ell−1)X. Split the two meridional amplitudes into even and odd functions of z by writing A=A_r+w A_i and Z=Z_r+w Z_i, with A_r,Z_i even and A_i,Z_r odd. This is just a decomposition in parity, also for complex mode values. The regularized equations of generic_ed.md give the starting terms

    A_r=X+x,   A_i=KM y,    Z_r=−y,    Z_i=(2−KM)x.

The corresponding derivatives of the mode split with coefficients g nu and K because T for (A_r,Z_r) is odd, U,N are even, and the parities for (A_i,Z_i) are reversed. For example

    (A_r)_x=rho A_r/R−g nu T_i+g R (N_r)_x,
    (A_i)_x=rho A_i/R−K T_r+g R (N_i)_x.

Integrate these and the vertical derivatives and divergence as in the general angular system. Only the coefficient H of x^(m−1) in Z_i remains. In the even and odd parts of the twist curl at flux degree m the fresh columns are

    2(∂xx−∂yy)W_m + (m−1)nu H x^(m−2),
    4∂xy W_m + (m−1)(m−2) H x^(m−3)y, respectively.

Hence all mixed coefficients of W_m follow by integrating the odd curl. The resulting H column in W_m is −(m−1)x^(m−2)y²/8, independent of every variable parameter. GS and the even curl fix the other terms. At m=3 keep H=h and determine V_0. At m=4 keep S_1=s and determine H from the y² row of even curl plus twice GS. At m≥5 the y² even curl determines H, then the highest even-y slot of GS (odd m) or curl plus twice GS (even m) determines the fresh profile. Pure powers are fixed by GS. These pivots are nonzero numerical constants. The remaining even and GS slots are necessary. This covers complex lower inputs and all even harmonic and profile coefficients. even_exponent.py computes the equations. even_exp_verify.py restores the toroidal displacement and substitutes the original three actual cylindrical components at three exact rational geometries with h and s still symbolic; see even_exp_verify.txt.

The sixteen necessary polynomials through flux degree nine have a small torus representation. In the unit order ell,g,nu,X the exponent matrix in even_exp_n9.txt keeps ell,nu unchanged and represents old g as 1/G and old X as G/Y. Both lower inputs remain unchanged. After clearing monomial units the total degrees are 6–24. Guard the four unit variables, X−1, and the V_0 computed in degree three. See box_solve.py and the n=9 input hash in even_exp_n9.txt. At degree eight a complete workstation msolve attempt stopped without an answer at signal 11 after using 1.23 GB (even_exp_full_p.txt).

## Pure polarizations

For u=0 normalize the odd strain to one and scale the even group of amplitudes by L. For w=0 normalize u=1 and scale the odd group by L. The alternating parity equations are the same with the products B=L times the relative scale and K=gL divided by it; even_exp_pure.py sets (B,K)=(1,rho−1) and ((rho−1)/g,g), respectively, using an overall rescaling on the first chart. For u=0 the new flux is absent in the even curl. Its x^(m−2) slot fixes H, the odd curl fixes all mixed flux terms, and the interior GS coefficients determine the new profile from m=5 onwards. V_0,S_1 remain free. The physical guards are ell,g,X,X−1,V_0. On this entire pure-shear sector the degree-seven equations contain a power of the guard at 40009 and 40031, a two-prime CLAIM including noninteger exponents (even_exp_shear_p.txt, even_exp_shear_p2.txt).

For w=0 the new flux is absent in the odd curl, so its y¹ slot fixes H. The even curl and GS then have the same profile pivots as even_rotation.md. V_0 is free, and the exact ell=1 or 1/3 charts can have one further free profile. The remaining odd curl slots must also vanish. Direct Singular at degree seven reached its 25-second cutoff on the generic four-variable chart (even_exp_diag_p.txt).

## When the diagonal axis forces reflection

Assume only a diagonal definite Hessian, a purely imaginary non-Killing exponent L and real normalized flux and profiles. In the mixed case normalize u=1 and suppose w is purely imaginary and nonzero. The two groups of the equations are now their actual real and imaginary parts after division of the latter by w. If all lower terms have reflected parity, the additional unknowns that can break it at flux degree m are an odd homogeneous flux term and a real integration constant J multiplying x^(m−1) in Z_r. In particular the new real profile enters only the even block. The odd flux must be harmonic by GS. In the imaginary twist the new data have coefficient 4∂xy W_odd+(m−1)(L/w)J x^(m−2). Thus W_odd equals −(L/w)J x^(m−1)y/4 plus a possible pure y^m when m is odd. At m≥4 the x^(m−3)y coefficient of its Laplacian forces J=0 and then the harmonic vanishes. At m=3 the pure y³ cancels the GS trace. The real twist plus twice GS at y¹ now requires (1−L/w)J=0. Consequently every such mode forces the whole equilibrium to have reflection, except possibly when w=L and its asymmetric cubic is nonzero. This is an induction over arbitrary real harmonic and profile data. It also applies to nonperiodic imaginary exponents.

For pure diagonal strain choose the relative imaginary scale so L divided by that scale is nonzero. The parity-breaking part of the imaginary twist has no fresh flux contribution. Its pure x^(m−2) slot forces the extra real Z constant to vanish. The odd harmonic flux is then killed by ∂xx−∂yy, which is injective on real degree-m harmonics for m≥3. For pure off-diagonal strain, take u=0 and choose the imaginary relative scale 1/L. The odd real twist has no fresh flux contribution and its x^(m−3)y slot forces the extra real Z constant to vanish. The even imaginary twist forces ∂xy W_odd=0, which again kills a harmonic of degree m≥3. Both pure strains therefore force reflection at every diagonal definite Hessian. Their reflected-chart obstructions apply to these unrestricted equilibria.
