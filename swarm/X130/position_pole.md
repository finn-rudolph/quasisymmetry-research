# The finite-curvature position pole

The argument uses three frozen order-zero rows and their derivatives. Heights use the reciprocal of the position sum. Lower-case letters in this note denote field elements or their images in a quotient. The two cases in the residue calculation are algebraicity and transcendence **over the rationals**.

## The bounded differential chart

Write s=c+d, p=1/s, and E=pD. The Lean speed lemma proves that E preserves every valuation cutoff. At an exact shift faster than the order of s, the graded alternative in PlaceShift is forced to be transversal because the residue of t is transcendental and its derivative has order ν(s). The product cd has order 2ν(s), so its first and second derivatives have the exact transversal orders. Isolating the second derivative in the velocity trace contradicts the lower bounds for the other terms. The two positions have the order of s by the two slope guards and triviality on the algebraic base. In particular p is nonzero and has positive order. The two normalized positions are units.

The integral coordinates are

$$
 C=pc=(1+r)/2,\quad H=pd=(1-r)/2,\quad r=p(c-d),\quad
 l=p(u+v),\quad m=p(u-v),\quad e=p^2\eta,\quad A=pa,\quad B=p\delta t .
$$

Here δ is the nonzero profile constant `k.dl`. The old a is integral because the algebraic centre and t are integral. The two normalized velocities are integral by logarithmic differentiation of c,d. The monic η term of the u equation gives integrality of e. These results, including the inverse letters and the constant letters, are in `PositionPoleBounded.lean`. The residue of t is a unit. Thus ν(B)=ν(p)>0.

Let U,V,T,P₀,P₁,P₂ denote the six polynomials `PositionPoleData.seeds`, in that order. Their input order is (r,l,m,e,A,B). For reproducibility, homogenize the frozen D_u,D_v,D_e,R0_Xi,R1_W12,R2_W21 to weights 2,2,3,6,7,7, respectively. The weights of (t,c,d,a,u,v,η,t⁻¹,c⁻¹,d⁻¹) are (0,1,1,0,1,1,2,0,−1,−1). Constant letters have weight zero. Terms of depth ≥2 have a factor p² times an integral element. In the first two layers the only old letters besides normalized positions, velocities and η are t,a,δ. A term of depth d there has exactly d factors of a or δ. Pair each with p. After taking out t²CH,tCH,CH in the last three rows, each remaining factor of δ has one t to form B. The extracted factors are units. This gives P₀=P₁=P₂=0 modulo p². All occurrences of congruences below take place in a quotient on which E descends.

Set K=(l+rm)/2+2r²+rB. Differentiation of c,d,t,a gives

$$
 Ep=-Kp,\quad Er=(1-r^2)(m/2+2r+B),\quad
 EA=-KA-A^2-2BC+p^2h_F,\quad EB=B(2-2A-B-K).
$$

The other three equations modulo p² are El=U+V−Kl, Em=U−V−Km, Ee=T−2Ke.

## Residue equations

In the residue field A=B=0. The induced rational derivation Δ has components

$$
 Δr=(1-r²)(m/2+2r),\quad Δl=-l(2+l+K),\quad
 Δm=2e-(l+K)m,\quad Δe=-3l(m+rl)/2-(l+2K)e .
$$

Here K=(l+rm)/2+2r². Also 1−r²=4CH is a unit. Write pᵢ=Pᵢ|_{A=B=0}.

If r is algebraic, then Δr=0 by separability. Hence m=−4r, K=l/2 and Δm=0 gives e=−3rl. On this locus p₁−p₂=−48l⁵−248l⁴−480l³−128l²−512l. Thus l is algebraic and Δl=0 forces l=0 or −4/3. Substitution excludes −4/3. Now e=0 and p₀=−128(r²+1) gives r²=−1. In particular m²=8(r²−1).

Suppose r is transcendental. Work over ℚ(r). Evaluation into the residue field is injective on the coefficient field. Write p₀=−16e²+be+c. Reduce polynomials modulo p₀ as univariates in e. The remainder of p₁−p₂ is divisible by l. Call its quotient L. If l≠0, all seven linear polynomials obtained from

$$
 L,\quad p₁+p₂,\quad Δp₀,\quad ΔL,\quad Δ(p₁+p₂),\quad Δ²p₀,\quad Δ²L
$$

by taking remainders vanish. In forming ΔL, differentiate L itself. At the actual solution L=0. For each such hᵢ=aᵢe+bᵢ one has −16bᵢ²−baᵢbᵢ+caᵢ²=0, and aᵢbⱼ−aⱼbᵢ=0 for each pair. Put Z=m²−l² and replace even powers of m using m²=l²+Z. The certificate generator multiplies these equations by powers of l,Z and by at most one extra m before reducing. Rational row scalings clear content and denominators. The 42 selected equations give a 42 by 43 integral polynomial matrix M(r), annihilating the vector x of the 43 monomials in `columns`. It includes 1.

For clarity, the specialization test establishes a polynomial obstruction even if a root would escape to infinity at the specialization. Let M=[S|v] and w=(−adj(S)v,det S). Then (det S)x=x_last w. The specialization r=2 in characteristic 1009 gives det S=203. The monomial identity x₁₃x₂₅=x₄₂x₂₉ uses indices starting from zero. In the specialized w divided by det S the four entries are 171,168,1,970, respectively, violating that identity. Consequently both det S and the binomial in w are nonzero rational polynomials in r. Transcendence implies that both evaluate nonzero. Since x has a unit coordinate, the vector relation forces x_last≠0 and the binomial in w must vanish, a contradiction.

Now l=0. Use the norms of the remainders of p₁+p₂ and Δp₀ and their cross product (these equations did not use division by l). Each equation at l=0 is divisible by z=m²−8(r²−1). If z≠0 their three quotients vanish. The indicated eight monomial multiples then annihilate (1,m,…,m⁷). Their square coefficient matrix specializes to determinant 996 at r=2 modulo 1009. This determinant is nonzero over ℚ(r), a contradiction. Finally Δz equals 4me modulo (l,z). The unit 1−r² makes m nonzero on z=0. Thus e=0.

## First positive order

Both cases have positive order for N=(l,e,z,A,B), with z=m²−8(r²−1). Let μ be the minimum of their orders. It is positive and finite because νB=νp is positive and finite. Mod out the valuation ring by the ideal of order strictly greater than μ. This ideal is stable under E, and the products of any two entries of N vanish in the quotient. Also p² vanishes. At least one component of N survives. The equations in the first section can consequently be differentiated to any order in this quotient. Substitution of m²=8(r²−1)+z gives a representative of m-degree at most one. For an existing factor of N the z correction vanishes. For a bare power (m²)ᵏ keep the term k[8(r²−1)]ᵏ⁻¹z. The formula Ez=2m Em−16r Er supplies the fifth-coordinate calculation. The resulting vector field preserves the ideal generated by N, as the exact check verifies.

The coefficients of P₀, its derivatives of orders 1 through 4, and P₁, on this square-zero ideal form rows over ℚ[r,m]/(m²−8(r²−1)). For transcendental r use P₀ and those four derivatives. The conic is parameterized by j=m/(2(r−1)), with r=(j²+2)/(j²−2), m=8j/(j²−2). Both denominators are nonzero on the solution, and j is transcendental since r is. At j=1 the determinant is 778222015609621708800, hence it is a nonzero rational function and specializes to a nonzero residue at the actual j. For algebraic r, take P₀ through its third derivative and P₁. At m=−4r, r²=−1 the determinant equals −103079215104r, as checked at i (evaluation embeds ℚ[r]/(r²+1) into ℂ). The determinant in either case lifts to a unit of the quotient of the valuation ring, since it has nonzero residue. The square matrix then annihilates N only if N=0. This contradicts the definition of μ.

The arithmetic can be reproduced from the checkout root with the following commands. The generator checks the source hash, exact polynomial divisions, monomial identities and both specialized ranks. The normal-data generator computes cofactors in the square of the normal ideal and both inverse matrices. The separate normal calculation recomputes the derivative and the two normal determinants over the rationals and the Gaussian rationals.

```sh
SW_CORES=12-15 swarm/sw run X130 lean/gen/position_pole.py --lint-json lean/scratch/X130lits.json
SW_CORES=12-15 swarm/sw run X130 lean/gen/position_pole_normal.py --lint-json lean/scratch/X130normal-literals.json
SW_CORES=12-15 swarm/sw run X130 swarm/X130/check_normal.py
SW_CORES=12-15 swarm/sw run X130 swarm/M173/review/lint64.py lean/scratch/X130lits.json lean/scratch/X130normal-literals.json
```
