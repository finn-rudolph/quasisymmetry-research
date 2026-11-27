Last updated 2026-11-27 12:30 by X49

# Raw (h,s) corner and bounded g1-edge at 65521

Use a valued field above p = 65521, with ring O, maximal ideal m and normalized valuation v. All residue ideals are over the algebraic closure of the residue field. Model J is M48's stage-10 model. The 76 constant-pivot raw rows and the 17 torus core rows use separate zero-based row indices below. All characteristic-zero calculations use exact rational coefficients, with denominators prime to p. Results are unrefereed. Modular calculations and the closures based on them have CLAIM grade.

## A. Raw (h,s) corner with g1 a unit

### Residue set and failure of the original graph

Assume h,s belong to m. The guarded raw residue ideal at h=s=0 is the linear sheet L, together with the inverse equation for g1. The sheet has k3v0 = −g1/12, and the other 15 normals in `raw49.NORMAL` vanish. Its free coordinates are g1 (inverted), k4v0 through k8v0, and k8v1. The symbolic model has 22 raw unknowns in addition to h,s,g1. Two of the raw unknowns disappear from the specialized rows. `symbol49.py face` checks both ideal inclusions in Singular at p, agreeing with the prior msolve basis. Substitution of L into the rational face gives zero in every row.

The raw normal Jacobian in the 17 columns (s, the 16 sheet normals) has full rank everywhere on L at p. Fifteen successive rational monomial pivots leave columns s,k4v4 and a two-column minor ideal. The 369 distinct remaining minors with g1 inverted give the unit ideal. The h-column is exactly −28 k8v1 times the k8v6 column on L. Thus the 18-column Jacobian has rank 17, with tangent h and dh(k8v6)=28 k8v1. The exact order-two Hensel test at (g1,k4v0,k5v0,k6v0,k7v0,k8v0,k8v1)=(1,2,3,5,7,11,13), on s=0, leaves coefficients 116480 and −116480 in raw rows 56 and 71.

The absence of the requested graph holds on the entire open k8v1 ≠ 0 of L. The quotient argument below also applies to formal series through any centre on this open with good quotient Jacobian, which includes all residue centres at p. An s=0 graph with formal h nonzero would have T=Y=0 in the quotient. Since T=h*k8v6, this implies k8v6=0. Then Y=−2h*k8v1 implies k8v1=0 as a power series, contrary to its constant term. Allowing the free coordinates to move does not change this argument.

### Quotient of level 8

Let z=k3v3, C=k8v6 and set

```text
U = s*k8v0 − (2h+s)*k8v1
beta = (4h²+12hs−8z)/7 + 1/14
Y = U + beta*C
T = h*C.
```

The exact polynomial identity in each raw row is F = F_low + aY + dT. Here F_low sets the level-8 coordinates to zero. The script checks the original form F = F_low + aU + bC and exact divisibility d=(b−a*beta)/h. Row 56 has (a,d)=(280,0), and row 54 has (a,d)=(0,−96). Thus on a zero, if every raw coordinate through level 7 is integral, Y,T are integral, regardless of level-8 valuations. In particular v(k8v6)≥−v(h). The free level-8 direction (2h+s,s,0) in (k8v0,k8v1,k8v6) leaves every raw row unchanged. Individual pole orders of its first two coordinates are not invariants of the equations.

The guarded quotient face at h=s=0 is exactly the same linear system on the lower normals, with Y=T=0 in place of the highest normal. Its free coordinates are g1 and k4v0,…,k7v0. For the quotient normal Jacobian, sixteen rational unit pivots leave a two-column minor ideal. With g1 inverted it is the unit ideal at p in both Singular and exact modular msolve. The row substitutions verify an exact quotient zero with the same horizontal coordinates (h,g1,k4v0,…,k7v0):

```text
s=0,  k3v0=−g1/12−h³/3,  Y=T=0,
all other lower normals zero.
```

Take a hypothetical valued zero at the corner. Compare it with this explicit zero at its actual horizontal coordinates. Their normal coordinates agree in the residue field by the quotient face computation. Select a square Jacobian minor that is a unit there. The differences of these rows at the two zeros are a matrix times the normal-coordinate differences, by polynomial subtraction one coordinate at a time. This matrix reduces to the selected Jacobian block, so it is invertible over O. The two zeros agree. This gives s=0, a contradiction on the torus. It excludes the whole raw-integral part and all raw poles confined to level 8 at this corner.

### Earlier raw poles and gate

In the rows supported through level ℓ, for ℓ=4,5,6,7, the top block is affine and the coefficient of kℓv0 is divisible by s. After replacing it by uℓ=s*kℓv0, the two residue possibilities from the level-3 equation are z=0,1/8 if level 3 is integral. For either value, the top block with highest level exactly ℓ has unit rank two. The pivot columns are uℓ and k4v4, k5v4, k6v5, k7v5, respectively. The other two top columns vanish at h=s=0 in each block. At level 4 the two-by-two minor from rows (2,9) is 16/3 or −16. These are exact checks, including the zero columns. The two pivots bound the scaled v0 variable and the companion when the entering columns are integral. The block alone provides no bound on the entering columns. Later rows must be included before classifying simultaneous poles.

One depth test treats a first pole at k4v0 of order v(s), with v(h)≥v(s) and all other raw coordinates through level 5 integral. Set h=sH and k4v0=u4/s. Multiply each row by a power of s to retain its lowest s-coefficient, and invert g1*u4 in the residue ring. Through level 4 the residue scheme has dimension six. Including all rows supported through level 5 gives a unit ideal at p. This chart excludes the specified pole even when levels 6–8 are unbounded. The mild pole wall v(u4)>0, v(h)<v(s), other first pole coordinates, and simultaneous poles were not covered.

**Stage A gate verdict: FAIL.** There is no original s=0 graph on the positive-dimensional open k8v1 ≠ 0, and a complete finite earlier-pole cover was not obtained. The quotient closes the portion just described and supplies a replacement for the original A1 graph. Its hypotheses cover all (h,s)-valuation ratios and arbitrary raw level-8 poles with integral lower levels. Since x,z,w are among those lower coordinates, this closure does not reach the mixed strata with poles in the three core coordinates. The depth-5 test additionally covers the specified raw k4v0 pole. A first pole lower in the chain can still affect the core jet.

## B. Bounded g1-edge with hs units

Here x,z,w are integral and g1 belongs to m. Write W=w−h³s and n=(z,W,g1). The previous accepted exclusion applies on the rank-two sheet, and the prior order-three T1 holds over the entire bounded edge. These calculations address rank at most one and z a unit.

### B1. The rank-drop curve

The primitive exact cross-product kernel V used by X47 satisfies

```text
A = 17h³s+24h²s²−3xh+5hs+3s²
D = 3s(16h²+1)+32h³(h²+1)
V_z = −17 A/53248
V_g = −17 D/26624
h V_W is in (A,D).
```

Thus Gamma_V is A=D=0 with hs inverted. It is parametrized by s=−32h³(h²+1)/(3(16h²+1)) and x=(17h³s+24h²s²+5hs+3s²)/(3h). The denominators and also h²+1 are units on the residue curve. All normal rows vanish simultaneously nowhere on it at p.

Let M be the exact matrix of linear normal coefficients. In an entry-unit chart M_ij, eliminate column j from each row using row i. The remaining pairs of linear coefficients are polynomial multiples λ_a of a single primitive pair. This is checked by exact re-multiplication, using the rank-two syzygy M V=0 on the ambient base. The row combinations
λ_b(M_ij F_a − M_aj F_i) − λ_a(M_ij F_b − M_bj F_i) cancel every linear normal term. The script can divide a common factor of their coefficients when the divided identity still cancels over Q. Its coefficients are integral at p. Hence the resulting leading normal forms, along with those of rows already of order at least two, must vanish on any residue direction of n. To see this, choose t of least valuation among n and reduce the combination divided by the appropriate power of t. Coefficients in this calculation are evaluated at the actual moving base, so movement transverse to Gamma_V contributes no dropped linear term.

On the rational curve, solve the surviving exact linear equation for n_j in each entry-unit chart. Set one remaining normal direction equal to 1, in turn. On the chart with row 7 and the W-column, after inverting the common base factor C4=h⁴+51286h²+64156, both tests have length 36, with the same degree-36 eliminant E36 in h. This is computed by Singular and the quotient lengths are checked by exact msolve. On the row-7 pivot wall, row 0's W-pivot and inversion of the additional common factors give two unit tests. All omitted residue centres lie over a finite set even without the wall exclusions: it is enough to retain the roots of E36, C4 and the degree-20 numerator P20 of the row-7 pivot after removing guaranteed base units. Its factorization and E36 are in `evidence/B_gamma.txt`. The two W-pivot walls meet on h⁴+57331h²+61170. The named next test is a relative cubic compatibility computation at the residual normal directions of these finite h-fibres. It must allow transverse shifts of A,D and distinguish normal directions with least valuation in g1 from those with larger g1 valuation.

### B2. Common multiplier zeros

Use the multipliers of V in pairwise cross products of the linear rows, with monomials in hs removed. With hs inverted their exact lexicographic ideal over Q has the graph given by

```text
H8 = 10752h^8−3040h^6−1952h^4−331h²−21 = 0
45s = 2688h^7−928h^5−460h³−84h
720x = 31456h^7−6736h^5−5765h³−1323h.
```

The inverse of hs is given by the fourth polynomial in `evidence/B_geometry.txt`. The residue scheme also has length eight. Substitution verifies every multiplier in the finite residue algebra, and H8 is squarefree at p, so these eight points exhaust it. Row 0's W-pivot is a unit at all eight. The three projective tests using the exact ambient syzygies on this pivot still have dimension one and project onto all eight h-values. This is a failure of the quadratic test, with no conclusion about the actual valued zeros. The named higher-order test is to find local generators of the divided linear-row module at the eight centres and to cancel its moving-base terms at the next order. The same four irreducible residue quadratics account for C4 and the extra two base factors of the row-0 chart in B1.

### B3. The z-unit residue set

Let F_i at g1=0 be A_i*x+B_i, where A_i is independent of x. The A_i have common factor h²Q/48, with Q the 22-term polynomial produced by `zsplit49.parts`. Up to unit factors, the divided x coefficients of rows 5 and 0 are 3s²−z and 3hs²+12s³−zh. They cannot vanish together on the hs torus. Therefore on Q≠0, solving a pivot for x and imposing its pair determinants against every row is equivalent to the full face system. The X47 projection keeps both pivot families. Its use of Y=3h⁴s*w and the monic quadratic from row 7 is exact. These substitutions and guards preserve all face zeros.

The Q≠0 projection with hszQ inverted has an exact modular basis of 301 elements in the Kummer cover. Contracting its monomials and using the induced weight order gives an algebra of length 1134. In Singular all original projected normal forms are zero. FGLM gives a five-polynomial lex graph with a squarefree h-eliminant of degree 1134. Reconstruction of x by one of the two pivots shows that these are actual face residues of the full model. The output hash and factor-degree list are in `evidence/B_zfinite.txt`. The algebra has no F_p-rational h, which explains why the previous tests at h=1,2,3 missed this piece.

On Q=0, x is free and it suffices to consider the B_i. The coefficient of w in Q is −16h²(3h²+3hs+2z). On its unit open solve for w, clear the unit denominators, and retain the six nonzero substituted rows. The small basis in z,h,s and the inverse variable has dimension one and h-eliminant of degree 18. On 3h²+3hs+2z=0, substitute z=−3h(h+s)/2 with h+s inverted and retain Q along with all the B_i. The basis in w,h,s and the inverse variable has length 16 and h-eliminant of degree 16. Both charts were computed by exact msolve and Singular. Their h-eliminants have the same squarefree part of degree 16. Thus the entire z-unit face is described explicitly, including its positive-dimensional part. Direct degree-one projection tests on the whole face without the Q split did not give its location.

For lifting, X47's order-two T1 on z a unit applies to these centres. The named remaining test is T2 for the order-two thick ideal on the finite off-Q algebra and on the two Q charts. One can start by computing the exact g1-adic graded pieces on each chart and checking their p-regularity. A reduced residue algebra or an empty generic line is insufficient for that step.

### B4. Fan reruns

The three X47 fan scripts reran with the same exact core and all outputs agreed byte for byte. The commands and hashes are in `evidence/README.txt`. They pertain to initial systems, with the same occupied cones and mixed divisors as X47. No cone remaining occupied is excluded by a rerun.

## Scope

The results are relative to the exact M48 raw exporter and X47 core. Substitutions, divided rows and polynomial identities were checked over Q. Mod-p exclusions use two solvers where listed, and the exact graph argument uses the full quotient equations. No claim here closes the outstanding g1-edge loci, earlier poles at the (h,s) corner, or other parameter boundaries. Stage C was not entered under the gate.
