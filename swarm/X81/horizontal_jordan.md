# Horizontal Jordan fields at a definite magnetic axis

Written derivation and exact characteristic-zero elimination, internally checked. At either horizontal Killing exponent, every non-Killing Jordan representative has **nonzero diagonal component of its meridional axis strain**. This statement holds for every member of class T, including arbitrary tilted Hessians, asymmetric Cauchy data and analytic profiles. Its equivalent source formulation is that a pure horizontal rotation cannot be the Killing source, with the horizontal rotation generators centred in the plane of the circular magnetic axis. The remaining cases can have a horizontal translation in their source.

Scale the axis radius to one. Use the normalized flux W with direction (W_z,1,−W_R) and the profiles S=U+V and V of X79 inverse/axis.md. Work at exponent i. The conjugate gives −i. Write x=R−1,y=z. After subtracting horizontal translation and rotation Killing eigenfields, the two meridional displacement values A,Z at the axis vanish. Write its axis strain entries as u=A_x and w=(A_y+Z_x)/2. They cannot both vanish for a non-Killing representative by the first-jet uniqueness argument in X79 inverse/axis.md. The meridional components of the first Jordan source at angle zero satisfy

    2i k_R=u−t_* y,        2i k_z=t_* R.

Indeed these are the two horizontal Killing generators, and the axis equations of X79 inverse/axis.md (2) give A_x=u, A_y=t_*, Z_y=−u. Put W₂=d(ell x²+2 tau xy+y²)/2, so d≠0 and ell>tau². With D_s=u(∂xx−∂yy)+2w∂xy, compatibility of the two derivatives of A at the axis gives Z_x−t_*=2i D_s W₂. Thus

    t_*=w−i d[u(ell−1)+2w tau],        Z_x=2w−t_*.

For u=0 normalize w=1 by complex scaling. More generally the following polynomial recurrence covers every case in which u,w have a common complex phase. Normalize the real pair to u²+w²=1. Substitute the preceding source and first jets into X79's nonzero mode equations (2), with L²(A,Z)=−(A,Z)+2i(k_R,k_z). At total flux degree m≥3, integrate the two equations for the derivatives of A, then Z_y=−A_x−N, retaining h x^(m−1) in Z. As in X79's recurrence the closure of the A derivatives is retained in homogeneous degree m−2. All fresh terms of this equation, after division by −i, are

    2D_s W_m + (m−1)[(i+m d tau)x^(m−2)+(m−2)d x^(m−3)y] h.

Since W_m is real, the constant-y and linear-y slots of the imaginary part determine Im h and Re h, using only d≠0. Set the fresh GS profile coefficient V_k for m=2k+3 or S_k for m=2k+2. Solve the Poisson equation for W_m with free harmonic top. The first two y-slots of the real equation fix both real harmonic components with determinant proportional to u²+w². Retain every residual slot. This gives necessary conditions with every harmonic and every profile coefficient allowed. aligned_axis.py implements these steps and aligned_verify.py substitutes its lifted jets back into the original cylindrical strain and divergence equations and GS at four rational geometries, including a tilted mixed strain with symbolic V_0. See align_verify.txt.

For the off-diagonal chart, write g=d² and t=tau². Replace each profile coefficient of index k by a new unrestricted variable divided by d^(k+1). The resulting equations have definite parity in d and tau after separating real and imaginary parts, as verified monomial by monomial. Divide only powers of nonzero d and, on the tilted chart, nonzero tau. aligned_pure.py eliminates a fresh profile only if its linear coefficient is a monomial in nonzero chart coordinates.

* Untilting (tau=0), through m=7, the elimination fixes V_0,S_1,V_1,S_2,V_2. The five remaining rational polynomials in ell,g have (ell g)^6 in their ideal. See pure_axis_q.txt.
* For tau≠0, m=6 already suffices. The four profile pivots leave eight rational polynomials F_j in ell,g,t. Form the g resultants of F_0 with F_1,F_2,F_3. Strip numeric content and powers of ell,t,ell−t, all units in the physical chart. The three bivariate degrees in (ell,t) are (20,10), (25,10), (29,13). The t resultants of the first with each of the others, after removing ell and ell+1, have degrees 418 and 518 in ell and gcd one over Q. All real physical solutions would have to be common zeros, and ell>t>0 excludes all removed factors. See pure_res_q.txt. The initial direct rational standard-basis run timed out. Direct standards over both small primes had already returned a zero guard remainder.

Reproduce the rational calculations from the repository root:

    swarm/sw run X81 swarm/X81/aligned_verify.py
    swarm/sw run X81 swarm/X81/aligned_pure.py axis 7 --solve
    swarm/sw run X81 swarm/X81/pure_resultant.py --count 6

All experimental checks and the universal eliminations above are internal. The strict horizontal Killing exponent has no non-Killing solution with zero axis strain by the same first-jet uniqueness argument. In fact a strict representative has u=t_*=0 from its source, hence w=0 by the displayed relation and the reality of d tau.
