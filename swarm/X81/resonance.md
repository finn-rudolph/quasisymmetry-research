# Exactly where the universal axis recursion can lose rank

Written characteristic-zero derivation for every angular eigenvalue, strict modes and both families of first Jordan sources. It sharpens X79 inverse/axis.md: **degree six of the flux always suffices as initial data**, and generically degree four suffices. The only possible additional free coefficients occur on two explicit nested resonance loci. The statement describes uniqueness of formal continuation from the indicated initial jets, conditional on consistency.

Use the normalized flux W and radius one. Let d=W_zz(0), ell=W_RR(0)/d and b=W_Rz(0)/d. Thus E=ell−b²>0. Use strain u=A_x, w=(A_y+Z_x)/2; the pair is nonzero and may be complex. Write L=lambda/d, also zero for both zero-angular sources. At step m, once the two meridional displacement equations and divergence have been integrated, the new mode data are just h x^(m−1) in Z. The remaining fresh data are the two real harmonic flux coefficients and one real GS profile coefficient. In the twist closure the fresh columns, up to nonzero scalars, are D_s W_m and

    P=(L+m b)x^(m−2)+(m−2)x^(m−3)y,

where D_s=u(∂xx−∂yy)+2w∂xy. For lambda=0 the same formula follows from the twist rather than division by lambda. Axial or horizontal Jordan sources only change known lower terms (X79 inverse/axis.md (2)–(4)). Apply the physical planar Laplacian to eliminate the harmonic columns. The two remaining columns up to nonzero constants are ΔP and D_s applied to x^e (W₂/d)^k, e=m mod 2, k=floor((m−2)/2).

Use X=x, Y=y+b x, so W₂/d=(E X²+Y²)/2. Let

    c=w+b u,       j=2b c−(1+b²)u,       T=L+4b.

Then D_s=u∂XX+2c∂XY+j∂YY. In these coordinates ΔP, divided by (m−2)(m−3), is T X^(m−4)+(m−4)X^(m−5)Y (drop the last term for m=4). The profile columns in four successive degrees are

    m=4      Eu+j
    m=5      (3Eu+j)X + 2cY
    m=6      E(3Eu+j)X² + 4EcXY + (Eu+3j)Y²
    m=7      E(5Eu+j)X³ + 6EcX²Y + 3(Eu+j)XY² + 2cY³.

Thus at m=5 dependence requires 3Eu+j=2cT. At m=6 dependence requires Eu+3j=0 and (4/3)Eu=cT. The latter pair implies the m=5 condition. At m=7 dependence would require c=0 and Eu+j=0 from the highest two Y powers. Now u≠0 and the profile column is 4E²u X³, whereas ΔP has a nonzero X²Y component. This contradiction proves full column rank at m=7 for every allowed input. At m≥8 the injectivity argument of X79 inverse/axis.md applies. Alternatively the profile column has the quadratic factor (E X²+Y²)^(k−2) with k≥3, and cannot be proportional to ΔP, which has at most one factor other than X. Nonvanishing of the profile follows by the binary constant-coefficient operator kernel argument there.

Where the two columns are independent over C, they determine h and the profile uniquely; if inconsistent there is no prolongation. Recover the real harmonic terms from the remaining closure. D_s is injective on the real harmonics of degree m≥3 for every nonzero complex pair (u,w), including u²+w²=0. This proves the flux-degree bounds: four off the m=5 resonance, five where only m=5 is resonant, and six everywhere. At either resonance m=5 or 6 the h column is nonzero, so at most one new real scalar, the profile coefficient, can be free there. Reality or other residual equations can remove this freedom.

For the rotational Jordan sector normalize alpha=1, u=−1, w=h_axis/2, L=0. A simultaneous degree-five and degree-six resonance necessarily has b≠0, ell=1+2b² and 3b h_axis=4b²−2. This follows by solving j=−Eu/3 and 4b c=4Eu/3. A degree-four loss of both projected columns requires b=0 and ell=1. These are the round Hessians already treated by X79. In the nonround sector, there are two freely chosen lower scalar data at degree three (the new shear and pressure), at most one at degree four, and the degree-five/six cases just listed. The initial geometry/strength and axis shear determine the translation part of the source by beta/d=1−ell+h_axis b. The full nonround rotational Jordan family has dimension at most seven in normalized coordinates: the four geometry and mode parameters (ell,b,g=d²,h_axis) and the three generic lower data. On the m=5 locus its one equation removes at least one dimension and at most one lower parameter is gained; on the nested m=6 locus the explicitly parametrized axis data have codimension two and at most two lower parameters are gained. This is a uniform dimension bound on the constructible images of finite prolongations, regardless of their consistency. The round branch uses X79's stronger bound. The rank computations alone do not imply that any such data satisfy the remaining obstruction equations.

resonance.py checks all eight columns and the nesting identity symbolically. Reproduce with SW_MEM_GB=2 swarm/sw run X81 swarm/X81/resonance.py.
