# Finite sets of guarded sampling centres can all miss regularity

**Evidence level.** Explicit analytic construction with a written proof and an exact rational sample, internally checked; awaiting referee. This gives real class-T data failing the full rank criterion at every point and stage in a specified finite sampling programme. It also distinguishes such examples from actual exceptions: almost all members constructed below have a regular centre elsewhere.

Fix R₀=2, I≡1 and the *same analytic pressure profile throughout*

    P(ψ)=3/2−3/[2(1−2ψ)²],     P(0)=0,     P′(0)=−6.

Use the vertical Cauchy line R=2. Choose the desired elliptic axis Hessian (a,b;b,d) with a+d=24, d>0, ad−b²>0; in particular one may prescribe the round Hessian 12 Id. Let z₁,…,z_r be any distinct nonzero reals sufficiently close to zero, and fix arbitrary finite stages L₁,…,L_r. There is a one-real-parameter family of analytic members of T on a connected neighbourhood containing the axis and these points, such that all the sampled points (2,z_i) satisfy (H) and all J_L there have deficient rank for every 9≤L≤L_i. On a round axis the rank is deficient at *every* L≥7 in this very same family. For all but at most 330 real parameter settings the tokamak has a stage-15 regular centre arbitrarily near the axis. For a non-round Hessian the bound is eight. Distances of the specified points can be chosen arbitrarily small before the construction; this supplies different equilibria as the sample programme is varied. It does not make a dense set of deficient centres in one equilibrium.

## The local model at the specified points

Use the X20/X23 analytic hyperboloidal pressure solution, with axial displacement and reversed poloidal sign. For Z=z−3/2, put

    T=√(4Z²−2R²),      ψ_h=(1−T)/2.

The branch of T near (2,0) is positive with value one. Directly this gives the X23 family with σ=−1, I=1 and pressure above, so it has its explicit local non-Killing strain. Its guards include (2,0) and hence all the nearby prescribed points. For instance relative to X20's tabulated rational point, reversing the poloidal sign sends G to −G and retains F. One can also verify directly using F=2/R²+3/T², G=8Z/(R⁴T). Theorem P then excludes a regular stage at any sampled model jet. This local model has noncompact flux surfaces and is used only to prescribe Taylor coefficients.

## An explicit algebraic family of Cauchy data

Choose integers N_i≥L_i+5. Set H(z)=T(2,z) and B(z)=(H−1/H)/2; these analytic functions are used only at the sampled points, where H>0. Let Q₀(z) be the ordinary Hermite interpolating polynomial with the following data: Q₀(0)=Q₀′(0)=0, Q₀″(0)=−2d, and Q₀ agrees with B through order N_i at each z_i. Let N(z) be the Hermite polynomial with N(0)=0, N′(0)=b, and jets through order N_i−1 matching (ψ_h)_R(2,z)=2/H(z) at each z_i. The minimal-degree representatives obtained by polynomial Chinese remaindering are canonical choices. Define, for any m≥10 and real c,

    Q_c(z)=Q₀(z)+c z^m ∏_i(z−z_i)^(N_i+1),
    L_c(z)=Q_c(z)+√(1+Q_c(z)²),
    ψ(2,z)=(1−L_c(z))/2,       ψ_R(2,z)=N(z).

The positive square root makes L_c>0 on the real line, so the pressure profile stays analytic along the entire interval between the prescribed points. The map Q↦Q+√(1+Q²) has inverse L↦(L−1/L)/2 for L>0. Consequently the tangential jets of ψ and ψ_R equal those of the hyperboloid at the prescribed points. At the axis the prescribed first derivatives vanish, ψ_zz=d, ψ_Rz=b, and GS gives ψ_RR=24−d=a. Noncharacteristic analytic Cauchy–Kowalevski applied along R=2 gives compatible open neighbourhoods covering a compact interval through the points. They patch by local uniqueness along that interval, for example in a sufficiently thin tube. Each member has compact nested flux tori around its elliptic axis. The construction only requires the testing points to lie in the connected analytic extension; it makes no uniform lower bound on the size of a compact-torus tube across this family.

Normal derivative induction in GS gives all mixed meridional ψ jets through N_i at each sample. Our profiles are identical, so all X18 matrices through L_i match those of the hyperboloidal model, also after recentering pressure. The rank deficiency follows. At a round axis `../type/round_ray.md` gives the separate all-stage deficiency.

Finally the first changed meridional coefficient at the axis has degree m. Its vertical Cauchy value has nonzero derivative with respect to c (the product at z=0 is nonzero), and its normal Cauchy increment is zero. Since the GS source of degree m−2 stays fixed, the degree-m difference is c times a fixed nonzero *real harmonic*. Higher coefficients may change with c. Exactly the pencil proof in `one_coefficient.md` applies because it uses only this first changed degree. Thus the stated finite bounds on truly exceptional c follow. This construction does not identify any E_all member. All axis Taylor coefficients in the resulting horizontal Cauchy data of the brief are recursively algebraic in the given nodes, Hessian and c, by the same GS recursion. For algebraic inputs each individual Taylor coefficient is in their finite real algebraic extension, with the Hermite coefficients and original profiles specified explicitly above.

## A rational example with an explicit regular witness

The optional extra Hermite node z*=1/200 can make *every* member regular by construction. At that node prescribe the vertical Cauchy jets ψ(2,z)=z−z*, ψ_R(2,z)=1, to order 14 and 13 respectively; in the Q coordinate interpolate B=(1−2(z−z*)−1/(1−2(z−z*)))/2 to order 14. Multiply the perturbation in Q_c by (z−z*)¹⁵ to preserve this additional jet. Take Hessian 12 Id at z=0 and the two guarded sampling nodes z₁=7/240 and z₂=9/380, matching the hyperboloid through flux degree 19 at each. At these points the reference T values are rational: the parametrization z=3/2−(u+8/u)/4, T=(u−8/u)/2 uses u=15/4 and 19/5. The Hermite polynomials have rational coefficients and respective degrees 57 and 53.

At the separate witness the GS recursion gives G=23/4 and (dF∧dG)(∂R,∂z)=414. Pressure and C are noncritical and nonzero as required (dp≠0,C=−6). The meridional reduction attains regular nullity 58 for J₉ modulo 40009 and 40031, hence also over Q by the symmetric lower bound. At each sampled node the exact nullities at stages 9,12,15 are 59,74,89: the two-prime nullities give upper bounds over Q and the known hyperboloidal non-Killing mode gives the matching lower bound for each stage. The full matching-jet construction gives rank deficiency at all intermediate stages as well. Thus the example passes any of those apparent-exception tests at the two sampling nodes and all such tests at the round axis, while it has the explicit stage-nine regular centre z*. The germ space is exactly the six affine Killing fields throughout its connected tube by Theorem P.

    swarm/sw run X79 swarm/X79/inverse/sampled_centres.py

`sampled_centres.txt` records both primes, guards, interpolation degrees and ranks. The code constructs the rational Hermite coefficients and checks each specified jet exactly. Enlarging the sample orders or including more nodes requires only a change of the interpolation data. The ranks at the separate regular witness remain unchanged.
