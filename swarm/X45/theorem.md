Last updated 2026-11-27 02:11 by X45

# A valuation obstruction at the g = 0 edge

**Statement.** Fix a number field K, a valuation v above 65521, its ring O, maximal ideal m and residue field k. Use v(0)=+∞. Suppose a nominal axis-type stage-11 point over K on hgs≠0 violates (AX)(i). Form its M40 stage-9 representative as below. Write t=e7_1, and let the low coordinates be the fourteen entries at levels 3,4,5. If g∈m, the low coordinates belong to O, and h,s,κ are units, then

    v(g²t)=0,                v(gt)<0,                v(P5)≥v(g).

In particular each of the two cases in PRIOR_ART §1 is impossible. This is local at the chosen place and in the stated coordinates. The implication uses the one-prime Z₀ CLAIM (98b7cf3a). The unit-P5 exclusion below is independent of that CLAIM. The row identities and augmented minor here are exact calculations over Q integral at the stated prime, internally checked. No assumptions on ramification or real asymptotics enter.

## From nominal equations to the witness slice

On g≠0 the qexp reconstruction (8da8c3b8, M71 Proposition E) gives a harmonic potential jet of degree L with the coefficients of T,D zero through degree L−4. It reconstructs the potential. To get a witness, extend its homogeneous harmonic terms to a harmonic polynomial by taking all subsequent terms zero. Use formal series over K. Write B=grad χ, F=B·B, G=B·grad F, N=grad F × grad G, W=N·B and A'=B×grad F. Since W(0)=2g≠0 the formal field u*=N/W exists. The low-jet dictionary 892a2711 and slice agreement 176699ef give the M40 normal frame, (h,g,s)=(h₀,g₀,s₀), B(0)=u*(0)=e_z, grad F(0)=2e_x, A'(0)=2e_y. Here s is the symmetric xy coefficient of the first witness jet. The following corrections start far above it.

The identities in M64 result §1.1 give u*·B=1, u*(F)=0, [u*,B]=(T/W²)A', div u*=−D/W² and A'·grad(T/W²)=B·grad(D/W²). For L=11 the first possible remaining degree of either scalar quotient is m₀=8. Write τ,d for their homogeneous parts of that degree, allowing zero. The syzygy gives 2∂yτ=∂z d. Choose a homogeneous f of degree 9 with ∂z f=τ and 2∂y f=d. Integration in z followed by a polynomial in x,y with y-derivative d(x,y,0)/2 constructs it. In u=u*+fA' the degree-eight bracket changes by −(∂z f)A'(0) and divergence by 2∂y f. Both vanish through degree eight, and u·B=1 exactly. Truncation to χ through degree 10 and u through degree 9 therefore satisfies stage 10 (dot product through degree 9, bracket and divergence through degree 8). If needed project onto the stellarator parity by averaging the witness and its symmetry transform. The equations are affine linear in the witness for fixed symmetric χ and the required low jet has this parity. All steps are over K; this construction requires no integrality of the potential coordinates or of u*.

The stronger wording in PRIOR_ART §1, with nominal L=10 also, admits a second correction. The preceding integration with m₀=7 gives u·B=1, u(F)=0 exactly and bracket/divergence of order ≥8. For R=[u,B], curl B=0 gives B·R=u(F)−B(u·B)=0. Thus R₈=(r₁,r₂,0). If d'=(div u)₈, the identity div R=−B·grad(div u) gives ∂x r₁+∂y r₂=−∂z d'. Integrate ∂z v₁=r₁, ∂z v₂=r₂, choosing the z-independent term of v₁ with x-derivative −d'(x,y,0), the other constant zero. Then (v₁,v₂,0) is homogeneous of degree 9 with horizontal divergence −d'. Add it to u. Its dot product with B starts in degree 10 and its bracket changes R₈ by −R₈. Truncation gives the same stage-10 conclusion. These are finite-order implications.

M40 solves the Cartesian witness symbol level by level. Truncate the resulting stage-10 witness to level 9. Its five stage-10 necessary functions vanish (f306189d). On hgs≠0 the stage-9 affine family admits the K45 section e7_4=e8_0=e8_2=e8_5=e8_6=0: translate along the five fibre vectors, including their dependent-coordinate compensations. These functions kill the compensated fibre columns and the level-9 columns (M63 result §§4–5). Hence they still vanish on the section. This operation is over K before choosing a valuation condition. The low jet and h,g,s are unchanged. At special fibres we will use necessary equations only.

## Integral rows, slopes and rank

Put a,b,c,d=e3_0,e3_1,e3_2,e3_3, L=2d+h². Let E be the row-coordinate vector supported on stage 9, monomial (4,0,1). In the section the 28 stage-5 through stage-9 equations are f₀+A y=0, with 14 high unknowns y in levels 6–8. Write r_ijk for the stage-10 row of exponent (i,j,k), R=r_303. Use

    F₁=r_105,   F₂=r_114,   F₃=3R+r_123,   F₄=r_312+r_132−12(h+2s)R,
    l=r_321+2r_141−2(h+2s)(r_312−r_132),    H=2240hs l−Ω R.

Use H throughout for the polynomial that the brief calls 2240hs F₅ (M63 calls the polynomial itself F₅). Ω is the polynomial in M63 §5, substituted in the M40 three-jet by rows_q.py. rows_q.py builds the Taylor products [u,B], div u, u·B−1 in a harmonic basis over Q, solves the constant pivot blocks, and retains their even leading-row obstructions. audit.py verifies coefficientwise equality of every one of the 28 earlier rows to M56. Across those rows, the 12 stage-10 rows, Ω, and the five functions the denominator LCMs are respectively 960, 5760, 1, 1920. Scanning every monomial gives total degree in **all** level ≥6 entries at most one, including mixed products. Ω has high degree zero and none of the five functions uses a level-9 variable. This proves exact affinity and independence of every high directional derivative from the high base point. See audit.txt for the output and hash of the generated rational rows. compare10.py additionally checks every coefficient of all 40 rational rows against the validated native M40 engine at 65521 (compare10.txt).

Set κ=−120(3a−c+(h−s)L). The only nonzero components of k₀' are e7_1=1, e8_3=−3L+3hg. The components of k₁ are

    e6_2=1, e7_2=−5L/2, e8_4=5L²/2,
    e8_3=(72a(h−s)+12ch+24d²+48dh²−12e4_4+18h⁴−5h²)/2.

Direct substitution gives A k₀'=30gE, A k₁=κE+gD with D a polynomial integral at p. For κ≠0 put k(g)=k₀'−30g k₁/κ, hence A k(g)=−30g²D/κ. The exact chain is also 68342c39. For i=1,…,5 let f_i denote F₁,…,F₄,H. Put δ_i=κ df_i·k₀'−30g df_i·k₁ and Ω₀=Ω|g=0. Define

    P₃=(b+5c+s)h²−4chs+24as²+(24a+2b+10c+2h)d+4(h+s)e4_4−3e4_1+e4_3,
    P₅=(h−s)L²+2(3a−c)L−hL−e4_0+e4_1,
    X=bh+5ch−18as−d−gs.
    
audit.py gives E₅(0,1,0)+4P₃=4gX identically, so P₃=gX on the point. Each δ_i has constant coefficient zero and coefficient of g respectively

    0, 0, 1200P₃, −4800(h+2s)P₃, 2240·3600hs P₅−400Ω₀ P₃.

These are identities over Q before reduction, recovering the modular U35 check 13108f34 without a division by p or any p/g error. Writing Ω(g) in the last expression is valid modulo g; the literal coefficient is Ω₀. The five [g²]δ_i are printed in audit.txt. All higher coefficients are integral at p.

At g=0 take the 12 columns listed in audit.PIVOTS (omit e6_2 and e7_1), and denote their matrix A_s. The 12 rows paired there give determinant 28278471496166277120000 h³s³. Appending E and its row keeps that determinant. Since k₀' maps to zero and k₁ to κE at g=0, this proves rank 12+1_{κ≠0} on hs≠0. If κ is a unit, the original matrix with e7_1 deleted has an integral left inverse at the given point: the 13-row minor is a unit after reduction. This recovers prior test A. rank_intrinsic.py separately prolongs all 19 Cartesian high-kernel directions using M103/M63's definition engine and projects onto every compatibility row. After 12 unit pivots the residue matrix is divisible by 15 W_x, the quotient has a unit entry and all its 2-minors vanish; 15W_x is the displayed κ in this frame. This check uses the independent unreduced symbol rather than a copy of A. The augmented result uses the rational M40 construction: for

    M=[A_s,E,D],       S=(the 12 paired rows, (9,401), (8,121))

the 14-row minor at g=0 equals 1696708289769976627200000 h³s³. Its coefficient is a unit at 65521, independently of κ. rank.py gives the Bareiss determinants in rank.txt. The 14 remaining row labels are the complement of S among the 28 labels.

## The two exclusions of §1

Choose κ a unit. Decompose y=t k(g)+b' with e7_1(b')=0. An integral left inverse for the other 13 columns gives v(b')≥min(0,v(tg²)), with vector valuation the minimum of the entry valuations. For i≤4 we have df_i·k(g)∈g²O by P₃=gX. If gt is integral, b' is integral and both the stage-9 correction and these four t-terms lie in m. Reduce: the low jet and b' give a native g=0 solution of stage 9 and of F₁,…,F₄, with the five free coordinates and e7_1 zero, h,s,κ units. This contradicts Z₀. In fact exactly the same argument works whenever v(tg²)>0.

For the original case v(gt)<0 and P₅ a unit, dH·k(g) has valuation v(g) by the fifth coefficient and the integrality of its remainder. On the other hand v(H(b'))≥min(0,v(tg²))>v(gt) by affinity. The two terms in H(b')+t dH·k(g) cannot cancel. This proves the second exclusion, even independently of the augmented minor.

The native core in the first exclusion is M97 prior/z0_build.py and z0lib.py. Its constant-linear reductions then use only monomials in h,s (parameter pivots disabled). The final e5_1 and e6_2 substitutions invert only constant multiples of h^a s^b κ^r; clearing factors uses the same units. Our point has e7_4 and the four indicated level-8 free coordinates zero, as well as e7_1=0. M97 starts from the native equations, carries the four functions through its own substitutions, and drops the residual free directions on which those functions do not depend. This projects our point to the core irrespective of any difference in the choice of free coordinates. The square Kummer cover is surjective over an algebraic closure of k and Rabinowitsch variables invert hs and κ. The Z₀ input at 65521, SHA-256 2644417c9c946469fc2a725770c10688ec11ca381e03eae5c7b288a1056463d9, gave [1] with msolve master-spr, -g 1 -l 44 -m 2000. The stronger F₁,F₂ input 4bfa856729a49b9c0a620bc38586cb895e06844c86d1d4704db26993f38dd260 also gave [1] on master-v3. Provenance and grades in M97 result §0, REVIEW verdicts 1,4,5. These CLAIMs apply over every extension of the residue field.

## The two-link coordinates and the remaining wall

Assume h,s units and the low jet bounded; κ may now be any element of O. Uniquely write

    y=b+w k₁+t k₀',    w=e6_2,    t=e7_1,    b supported on the 12 short columns,
    U=gw,                V=30gt+κw.

Stage 9 is exactly f₀+M(b,V,U)=0. The S-minor is a unit over O, hence (b,V,U)=−M_S^{-1}(f₀)_S is integral. In particular g²t=(gV−κU)/30 is integral. The residue equations are the 14 scalar coordinates of

    (f₀)_{Sᶜ} − M_{Sᶜ} M_S^{-1}(f₀)_S = 0    at g=0.

In the earlier rank-13 coordinates, if κ is a unit and C=res(g²t), then b'=y−t k(g) has residue equal to the unique short-of-e7_1 solution of
A₀ b'=−f₀+30 C D₀/κ, with the 13 indicated pivot rows. In the new coordinates res(b')=res(b+(V/κ)k₁). Also C=−res(κU)/30. The new minor solves for C as well. This gives both descriptions of the same limit conditions.

Define B_i=(df_i·k₀')/(30g). These are integral polynomials because [g⁰]δ_i=0 identically and κ is a nonzero polynomial in a domain. Set α=(0,0,1200,−4800(h+2s),−400Ω₀), β=2240·3600hs, and J_i=(δ_i−g[g¹]δ_i)/g²+α_i X. All are integral at p. Using P₃=gX and affinity gives, exactly on stage 9,

    0=f_i(b)+V B_i−U J_i/30                              (i=1,…,4),
    0=H(b)+V B₅−U J₅/30−βT/30,      T=wP₅,     gT=U P₅.

Since β is a unit, T is integral, and res(U)res(P₅)=0. The first four equations reduce simply by g=0, including J_i|₀=[g²]δ_i+α_i X|₀. On κ≠0 one may replace res(U) by −30C/res(κ), so the four C corrections have sign +C J_i/κ. The fifth equation determines res(T); if res(U)≠0 it determines res(P₅/g)=res(T/U). It imposes no further residue equation on the other coordinates when T is eliminated as a free variable. A further-order lifting obstruction could add conditions.

On κ a unit the first exclusion proved v(g²t)≤0. Its integrality gives equality, hence U is a unit, v(gt)=−v(g) and P₅=gT/U. This proves the statement. All limiting equations are necessary. No lift of any residue point has been inferred.

**Corollary using the one-prime wall tests.** Under the same assumptions except for the unit requirement on κ, every bounded-low candidate at unit h,s has both κ and W₂ in the maximal ideal. Here W₂ is the quadratic coefficient of W along the symmetry line. If κ is a unit then P₅∈m by the theorem, and WALLPK excludes the residue system. If κ∈m and W₂ is a unit then res(U)res(P₅)=0 splits the residue into the KU and KP systems. Both are empty at 65521. The three unit results, engines, and hashes are given in strata.md under R1 and R2. The corollary has CLAIM grade at 65521.

**Reproduction.** From the repository root run each of rows_q.py, audit.py, rank.py and rank_intrinsic.py using `swarm/sw run X45 swarm/X45/<file>` in that order. The first creates the ignored rational cache; audit.txt, rank.txt and rank_intrinsic.txt contain the small outputs. The previous grade for Z₀ is retained. The present proof and new exact calculations await lane review.
