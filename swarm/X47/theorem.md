Last updated 2026-11-27 08:38 by X47

# The one-prime cover for piece A

These are partial, internally checked results at p = 65521, pending referee review. Write x,z,w for k3v1,k3v3,k4v4 and g for g1. All residue equations are over the algebraic closure of F_p. A zero over C gives an algebraic zero by the Nullstellensatz. At a place above p of its number field, extend the valuation to a finite extension whenever roots for a chart are needed.

## Inputs

M48's localization inverts h s g. Our rebuild used its 18 rational monomial pivots, each with p-unit coefficient. The 17 exact rows have p-integral coefficients and reduce to the normalized mod-p rows as a set. See coreq.txt and corep.txt. The rebuilt Q pickle has SHA256 a8059a6b1d83d555eacfe6dc128e232d4e9ae52a12696d9dbbd06b6cdd8a411e, the mod-p content has SHA256 4f1bafca18e969bc91b7fdc9ae3d3fa07b28846bb8a50eccd4072063f10e3ca5. Rebuild with M107/prior/core107.py and coreq107.py, passing the mod-p file to the latter's --check.

The UNIT at 65521 comes from the complementary Q != 0 and Q = 0 charts of M48, facts ec049f39 and 43c16443. M106's weighted AN input SHA256 is 937967b93e91affa2112f4804c351cb967b927757b47a3b9a9314334086892aa, and B's is 9c787f3ea47df7a6c72d89c94bfdf316aa514138141cee06ff756f2beeb46d13. The two UNITs yield the unsplit UNIT by M83 Section 0, Lemma S. The full-size modular UNIT is a refereed CLAIM. The local algebra in the next sections gives conditional conclusions relative to model J and the cited computations.

## Cover at this checkpoint

| Parameter valuations | Jet valuations | Evidence and status |
|---|---|---|
| h,s,g all units | integral | Closed by the UNIT and Lemma U. |
| h,s,g all units | any pole | Closed by the three weighted charts below. |
| s positive, h,g units | integral | Closed by the exact thick ideal below. |
| h positive, s,g units | integral | Closed. The pole arguments make both (sg+16z²−2z)/h and P/h integral. The simple-root chart lifts at order 4. The adapted z=1/32 chart and the z=1/24 chart off its graph lift at order 2. The remaining graph closes by an exact unit Jacobian argument. |
| g positive, h,s units | integral | At z=0 the residue must have w=h³s. The rank-two sheet closes by the full second normal equations. The rank-drop curve, its isolated exceptions and the z-unit chart remain. |
| Two parameters positive, third a unit | integral | The first fans in faces.txt survive. For h,s positive with g a unit, the refined fans force z=0 or 1/8 in the residue. In the sector v(h)>v(s) they also give integral (sg+16z²−2z)/h and a unit w pivot. |
| Three parameters positive | integral | All 29 relatively open cones of the common fan have a dimension-four first divisor. The higher strict transforms are open. |
| One or more parameter poles, all three jet coordinates integral | integral | Every isolated pole with the other parameters units closes. Two-coordinate fans are in faces.txt and all three-coordinate fans in triple.txt, including their generators. Only surviving cones need higher tests. |
| Some nonunit parameter, including poles | any jet pole | For exactly one moving parameter, all 18 chart/sign fans are in mixed.txt. Empty cones close. Mixed jet infinity with two or three moving parameters is open. |

## Jet infinity above the parameter torus

Use weights (5,1,4). For an escaping jet choose c maximizing -v(x_c)/w_c and take a root tau with x_c tau^w_c=1. Every y_i=x_i tau^w_i is integral, tau has positive valuation, and the homogenized rows vanish. This covers ties and zero jet coordinates. For c=x,w the exact top-row systems are empty at p for parameter units. For c=z the thick ideal J=I+(tau^6) has a mod-p basis containing tau^5 in its ideal (D=1), checked by msolve and by Singular. The 64-element rational reconstruction is monic and p-integral. Singular over Q verifies the leading ideal of its own standard basis and inclusion of every generator of J. Its leading ideal after reduction agrees with that of J mod p. The X47 replay of all three charts and the four-prime reconstruction is in xinf.txt. Thus M85 Lemma G'' gives p-regularity of the thick quotient at every boundary point. Since tau^5 belongs to Ibar+(tau^6), multiplication or localization at tau=0 gives the T1 condition with k=6. Proposition F forces tau^6=0 at an integral zero there, contradicting v(tau)>0 and tau nonzero. These tests run on the Kummer cover of the two chart coordinates and the inverse guard. Every algebraic zero lifts by taking integral roots in a finite extension.

## The s-edge above the (h,g) torus

Use M107's Kummer cover (3,2,4) for x,z,w and weight 4 for the inverse guard of h g. Write I for the pullback of the exact rows together with the inverse guard. Put J=I+(s^5). The coefficient ring is Z_(65521). The reconstructed G comes from M107/prior/recon107.py using --edge s --k 4 --wk 3,2,4 --gw 4 --nprimes 24; its mathematical content is checked against J independently of the reconstruction. The archived local pickle hash is recorded in sverify.txt (pickles may contain the original run's paths).

The monic basis G has 62 elements and is p-integral. Direct Buchberger verification over Q by Singular's system("verifyGB",GG), with no isSB attribute, returned 1. Changing its first element by 1 returned 0. For inclusion J in (G), omit terms divisible by one of the ten monomial members of G and reduce the rest over Q. The remainders are zero. For Jbar it is legal to truncate every original row modulo s^5, because s^5 itself is a generator. Exact modular F4 gives coefficient-for-coefficient equality to G mod p and includes the monomial s^4. All checks are in sverify.py and sverify.txt. Its three tests take about 8 s, 1 s, 1 s, respectively (mod, inc, gb).

Lemma G'' gives T2 for k=5. The modular membership s^4 in Ibar+(s^5) implies s^4 in Ibar locally where s vanishes, since 1-s a is a unit there. Hence T1 holds for s^5 as well. Proposition F forces s^5=0 at any such valued zero. In piece A s is nonzero. This excludes the entire finite s-edge at every unit (h,g).

## The first blow-up at h=0

Assume h has positive valuation, s,g are units, and x,z,w are integral. Set b=sg+16z²-2z. Setting h=0 in the exact rows and adjoining the inverse of s g b gives a UNIT at p (hchart.txt). Hence v(b)>0, allowing b=0, and z and 8z-1 are units. Substitute g=(b-16z²+2z)/s into the exact rows and clear powers of s. This preserves the equations and introduces no pole on this face.

If b is nonzero and v(b)<v(h), write c=h/b. Substitute h=bc and divide each row by its exact least total (h,b)-degree in powers of b. In this chart b,c have positive valuation. Reducing at b=c=0 forces z=1/24, by the initial equations on the open cone in hchart.txt. The exact strict rows numbered 0 and 7 vanish identically on the sheet b=0,z=1/24 with x,w,s,c arbitrary (hnormal.py checks these identities over Q). Write them as a 2-by-2 polynomial matrix times (z-1/24,b). Its reduction at c=b=z-1/24=0 is their normal Jacobian. The two rows are

    (s^6/2560, -s^6/320)
    (-3s^4/128, 3s^4/64).

The determinant is -9s^10/163840, a unit at p for every unit s. The matrix is therefore invertible over the valuation ring at the original point. It forces b=z-1/24=0 exactly, contradicting b nonzero. This is an exact exclusion independent of any flatness certificate. The two normal rows and determinant were computed from the exact inputs in hnormal.txt.

Consequently b/h is integral, including b=0. In the other chart put a=b/h. The common boundary factor of the strict rows, up to units, is (24z-1)P, with

    P = 768 z³ s + 64 z s² a - 256 z w s + 16 z² a - 2 s² a + 3 s a² + 8 w s - 2 z a.

Row 7 has this entire boundary factor times a unit. Its derivative with respect to w at h=0 is L=z(24z-1)(32z-1)s^4/16. On the residue open where both linear factors are units, row 7 uniquely determines the successive coefficients of w modulo powers of h. The first nonzero coefficients of all sixteen other rows occur at h-order 2, with a common 102-term polynomial, linear in x. These necessary equations alone have a nonempty modular scheme. The two divisors z=1/24 and 1/32 are residue conditions at h positive, distinct from the exact z values on the h=0 plane.

## Pair fans for parameter poles and guard corners

For any two nonzero moving parameters, with third parameter a unit and all jets bounded, take the lower convex hull of their exponent pairs in each exact row. The union of inward edge normals partitions the positive quadrant for each fixed sign convention. On each open cone the initial terms are constant as a set. Include each boundary ray separately. The code uses integer hull operations and rational slopes. After a finite extension one may scale the initial coefficient of the first moving parameter to 1 without affecting the existence of a zero, by rowwise weighted homogeneity. The other moving parameter's initial coefficient and the third parameter are inverted. Jet residues can be zero. Each empty initial system modulo p excludes all valued zeros with that direction, by reducing the rescaled exact equation. Any normalization by a rational scalar must have p-unit leading coefficient for this conclusion; the input check is recorded with faces.py.

In faces.txt, dim=-1 means an empty divisor, other dimensions are residual schemes. With finite jets and third parameter a unit: if h,g have poles or if s,g have poles, every direction closes. If h,s have poles, only v(s)=4v(h) survives the first fan, with initial relation s_init g_init=-4 after setting h_init=1. The h-positive/s-negative quadrant closes in every direction, as do both mixed-sign h,g quadrants. For h-negative/s-positive the directions v(s)<=-v(h) close. See faces.txt for the full table including s,g with mixed signs. Nonempty divisors are necessary conditions.

## Piece B over Q

Suppose h=0 and s and g are nonzero. At stage 10, model J's native equations reduce using nine monomial pivots involving only s and g. The exact normalized row hash is 8518e7e7c34353aec906b7b28a62f4110a27b54a6a7a05bb26af8a37ea7e2952 (native10.txt). One equation is sg = 2z(1-8z), with z=k3v3. Thus z=0 and z=1/8 are impossible. Eliminate g and the higher jet variables using the pivots in plane_reduced.txt. Their only further excluded z values are 1/24 and 1/32. Native stage-9 equations at each fixed value already have basis [1] with s inverted over Q (plane_special.txt). The surviving open therefore has exactly the guards used below.

Set t=s², u=s k3v0, v=s k3v1. For each remaining equation substitute k3v0=u/s and k3v1=v/s, divide by its minimum power of s, and write every remaining even power as a power of t. The parity check in scaled.py is termwise. This yields twelve F_i in Q[z,t,u,v]. Every jet on the open gives a zero of these twelve with t nonzero.

Job BPLANE 30677661 reconstructed two identities D_j(z)t = sum_i C_ij(z,t,u,v) F_i. Both were multiplied out and verified over Q, including a corrupted-certificate control. The system content hash is c3f5e5da504a3a141bb5d1b00a63af9510b146fac75fecfe45b4dd302c612ebb. The certificate file hashes are b9bb1939e10942b6c2a7d849e8cd6d44571476ee46bea87de94a0000687b5795 (degree 460) and 12ba9092eb6e46b289574d76b73d5c2291dc5f4b5deda1f5bd149ae9e60586ef (degree 473). Up to a nonzero rational constant their exact gcd is

    z^11 (8z-1)^9 (24z-1)^4 (32z-1)^8 (312z+1) (3z-5).

At a zero with t nonzero both denominators must vanish. The first four factors have already been covered. At z=-1/312 and 5/3 the exact rational specialized ideals contain t² and t, respectively (bexception.txt). This exhausts the gcd. Thus no such stage-10 jet with h=0 exists over the algebraic closure of Q. The K65 supports affect discovery only. Verification and the gcd are exact. See rounds/R11/cluster_out/X47_BPLANE/BPLANE_30677661.txt, cluster/README.md and the large certificates retained by the orchestrator. Evidence is internally checked, pending referee review.

## Exact fallback line for piece A

Fix h=3 and let s vary. Use g² as target on the unguarded 17-row core in x,z,w,g. A certificate D(s)g² is enough to exclude every guarded jet on this line with D(s) nonzero. The point lift supplies 2,336 cofactor monomials, as against 10,471 for target 1 with an extra inverse. With these supports the polynomial multiplication matrix A(s) over Q[s] has 1,846 rows and 2,336 columns. Its right-hand side e is the coefficient vector of g². The system hash is 474fc1450451ea7a31f5674e20500b0b257f3e2704e607f2396a0d90ce070c6f.

Choose the 1,769 rows R and columns C specified by aline.py and its K65 struct routine. Put M=A[R,C] and D=det(M). At s=1710794921 modulo 2147483647 the exact determinant is 1676251574, so D is a nonzero polynomial over Q. For each of the 77 other rows r, aleftq.py computes and multiplies out an exact identity

    d_r A[r,C] = sum_(i in R) b_ri A[i,C],     d_r e[r] = sum_(i in R) b_ri e[i],

with d_r nonzero and d_r,b_ri in Q[s]. The support of each left relation is sampled for discovery only. Verification uses the original polynomial entries on every selected column. The largest support has 135 pivot rows. The 77 verified left relations have SHA256 9b7a3e4f1a1315f5ef62a37f844645d77629033b611f63279714d2d56d854b11.

Define the 1,769 cofactor coefficients to be adj(M)e[R], in the order C, and set all other coefficients to zero. The pivot rows give D e[R] by the adjugate identity. The displayed relations imply d_r times the residual is zero in each other row. Since Q[s] is a domain, every residual is zero. This is an exact determinant formula over Q[s] for all polynomial cofactors of D(s)g². Its denominator has degree at most 22,997. The core is applied only on its original domain s,g nonzero.

Reproduce with supp.py A ... --power 2, aline.py, aleft.py and aleftq.py (arguments and logs in NOTES.md). The exact polynomial identities and nonzero determinant certify the line test asked for in the brief. This gives a dense open of the line. The roots of D, including possible artificial rank drops, have not been excluded on this line. Expanding the full right cofactors is unnecessary for verification.

## Three-parameter and mixed jet fans

For three moving parameters and bounded jets, intersect each sign orthant with the positive simplex for absolute valuations. In each row the exposed exponent is constant in the relative interior of each normal cone. triple.py constructs the common refinement by exact homogeneous polygon clipping. Its floating-point hull proposes candidate vertices only. At every vertex of each computed polygon the code checks every input exponent against the selected minimum, and checks exact total area one. Interiors for distinct exponents cannot overlap. This certifies the fan used for the test. Each two-dimensional cell of the simplex, each interior edge and each interior vertex has an explicit relative-interior representative in triple.txt. Reinstating the signs on the listed generators recovers its cone of valuations. The reduction and initial-coefficient normalization are the same as for the two-coordinate fan. An empty modular divisor or a constant p-unit initial row closes that cone.

| Signs of v(h),v(s),v(g) | Empty / total cones |
|---|---|
| +++ | 0 / 29 |
| ++− | 3 / 19 |
| +−+ | 5 / 15 |
| +−− | 5 / 5 |
| −++ | 2 / 5 |
| −+− | 14 / 19 |
| −−+ | 4 / 5 |
| −−− | 12 / 13 |

The only possible all-pole directions are in the relative interior of the cone spanned by (-1,-1,-3) and (-1,-4,0). In particular v(s)+v(g)=4v(h). The only remaining cone with h,s poles and g positive is spanned by (0,-1,1) and (-1,-4,0) and satisfies the same linear relation. The generators on the boundary of an orthant belong to the separately tested lower-dimensional sign patterns.

With one moving parameter and bounded jets, every single pole closes uniformly over the other parameter units (mixed.txt). For jet infinity, fix the (5,1,4) chart by its maximizing coordinate as above. Take the common two-coordinate Newton fan in tau and the moving parameter on the exact homogenized rows, with the other two parameters units. Homogenized jet residues can be zero. mixed.txt lists open cones alternating with their exact break rays by slope v(parameter)/v(tau), giving every initial dimension for each of the three charts and both signs of each parameter. For positive g the w-chart closes for every slope. For positive h on the z-chart all slopes greater than 1/2 close. The complementary charts retain divisors. No proof for an occupied divisor follows just from this test.

## The finite g-edge

Suppose g has positive valuation, h,s are units and the jet coordinates are bounded. At g=z=0, the gcd of the restrictions contains W=w-h³s. If W is nonzero in the residue field, divide every restricted row by W. Row 7 then gives w as the polynomial in h,s displayed in goff.txt, with constant pivot after division by h⁴s. Substitution in all rows and inversion of hsW gives [1] at 65521. Thus any residue with z=0 belongs to the sheet W=z=g=0. Every exact row vanishes identically along that sheet for all x,h,s.

Let n=(z,W,g) and form the 17-by-3 linear normal matrix M at the sheet, over Q[x,h,s]. The cross product of rows 5 and 6 divided by its polynomial gcd gives a primitive vector V. Direct contraction is zero for all 17 linear rows. Each nonzero pair cross product is a polynomial multiple of V. The g-coordinate of V is proportional to 32h⁵+32h³+48h²s+3s. The rank-drop locus consists of V=0 (dimension one at p on hs nonzero) and the common zeros of all cross-product multipliers (dimension zero there).

At a rank-two centre choose a unit component V_j and put t=n_j/V_j using V evaluated at the actual, possibly moving, x,h,s. In the residue field the initial normal vector must lie in the kernel: divide the original rows by a component of n of least valuation. Consequently n_j has that valuation and t is nonzero. The two exact equations with a nonzero complementary linear minor imply n−Vt belongs to t² times the valuation ring: the j coordinate is zero, the two linear rows on the other coordinates have unit determinant, and their higher terms belong to t². Write n=Vt+t²e. For a row with lowest homogeneous normal form F_d, gcone.py checks F_d(V)=0 identically, even for d=2,3,4. Division by t^(d+1) followed by reduction therefore gives an affine-linear condition on e with coefficients in the residue field:

    grad F_d(V) · e + F_(d+1)(V) = 0.

Taking primitive polynomial syzygies of the gradients gives 39 necessary equations in the base coordinates. gsecond.py verifies the syzygies and checks p-integrality before reducing. Inverting hs and in turn V_g, V_z, V_w gives dimension-zero schemes of respective lengths 22,16,22 at 65521. Some minors survive on their supports. This excludes every rank-two centre outside the finite union of these schemes. The initial kernel alone excludes none of these directions. The schemes are only necessary and can overlap. The curve and the finite points at rank drop require other charts.

## Generic two-parameter base in characteristic zero

The same Cramer circuit works before specializing h. Build A(h,s) from the full seventeen rational core rows with the same multiplier monomials and column indices. aplane.py checks every monomial of each selected product occurs in the enumerated output basis. It constructs the original entries as bivariate polynomials in Q[h,s] and recomputes all 77 left identities with the same conjectured supports. Every coefficient of each identity on every selected column and of its target relation is checked in Q[h,s]. The SHA256 digest of the 77 relation digests is 9bff54f1aeb84b87d407ee9d883cb466cf1299284c44727c305411fe02911a10. The run took 71 seconds (aplane.txt). Scalar normalizations are in Q, and the polynomial denominators of the row relations are nonzero and are cleared before testing the residual.

Put D(h,s)=det A(h,s)[R,C]. It specializes at h=3 to the polynomial with the nonzero determinant witness above. The same adjugate proof now gives an exact identity D(h,s)g² in the ideal generated by the model-J core over Q[h,s,x,z,w,g]. Therefore every putative piece-A counterexample projects to D(h,s)=0. This is a partial characteristic-zero result over the whole two-parameter base, including any algebraic value of g, and bypasses boundary integrality on the open D nonzero. The polynomial is supplied as an explicit determinant circuit. Its vanishing is necessary only, and no calculation here establishes that all or any of its points lift. This does not prove the requested all-parameters theorem.

Two direct checks evaluate the right coefficients by solving the square pivot system and multiply by all 1,846 rows of the original evaluated core. At (h,s)=(5,191) the determinant is 54548 modulo 65519 and 17792 modulo 65521. A one-entry corruption fails in both cases (acontrol.txt and acontrol21.txt). The bivariate generator also checks all seventeen rows specialize coefficientwise at h=3 to the line system before verifying the 77 relations. In particular D mod 65521 is a nonzero polynomial. The cofactors adj(M)e and the determinants use only p-integral coefficients of the original core. Thus the same exact identity gives an explicit D(h,s) certificate at the g-edge, with Dg² already in the modular ideal. The minimal order-jump locus can be smaller than D=0.

On the remaining z-unit chart on g=0, write each row as A_i x+B_i. All A_i have a common exact factor H, recorded in goff.txt. Use Hx as the new unknown, which only enlarges the projection on H=0. Row 7 is a quadratic in w independent of x with leading coefficient L=3h⁴s, a unit. Put Y=Lw and reduce the linear-x minors modulo its monic quadratic in Y. The quadratic and nineteen resulting relations linear in Y, with hs z inverted, have dimension one at 65521 (greduce.py and greduce.txt, 316 weighted basis elements). This bounds the dimension of the necessary (h,s) projection by one, including H=0. It does not bound the dimension of the forgotten x-fibres. The direct block-elimination probe to write this plane projection explicitly stopped with a solver signal and supplies no eliminant (gproject.txt).

## Follow-up on the strict finite h-edge

HSTRICT3 (30679652) completed at p=65521 with an exact 565-element modular basis for the full strict chart modulo h⁴ (Kummer weights x³,w⁴,a², guard weight 16). Its normal form of h³ is the single monomial h³. Thus uniform order 3 fails. The 565-element basis content hash is 64a9f1adf0098099ab4cbda38e568b7ca133721800e7051f871226bb2e2dc86e. The HANN3 probes below locate part of its support. The eventual closure uses other charts.

On the strict chart with z, 8z−1, 24z−1, 32z−1 and s units, the exact T2 condition for order 3 follows directly from the row expansion, without reconstructing a global basis. Put R=Z_(65521)[x,z,s,a] localized by those factors, and L=z(24z−1)(32z−1)s⁴/16. Set H=h/L² and write w=W/L. Row 7 has W coefficient 1 and the remaining W dependence is divisible by H after this substitution. Its unique computed formal root through H² lifts to every local ring at H=0 of the quotient modulo H³. Indeed the expansion around the computed root factors its difference by a polynomial congruent to 1 at H=0. Hence quotienting by row 7 and H³ is the same locally as eliminating w by the truncated root.

hregular.py checks that each of the other sixteen rows has zero constant and linear H coefficients after substitution. Each H² coefficient is divisible by one primitive polynomial E in R. Row 5 is a unit times E at that order, with multiplier -243 z⁶s²⁶(32z−1)⁴(24z−1)⁵/3328 in the row scaling used by the script. The verified normalized E has 102 terms, linear in x, and SHA256 f5ee9286f36ef4cae21fde179d2be859a5d690bcbeb29c16f774fdfa97726d31. All numerical denominators used by the expansion and the divisions are prime to 65521. The truncated chart ring is therefore locally the localization of

    R[H] / (H³,H²E).

As an R-module this is R ⊕ RH ⊕ (R/(E))H². Because R/(p) is a domain and E reduces to a nonzero polynomial in it, R/(E) has no p-torsion. This proves T2f for order 3 on this open. T1f follows at every point where one of the order-three cancellation coefficients is a unit. These coefficients are the leading coefficients after subtracting the multiples that cancel H²E across the other rows. The tested set of coefficients and E is generated in hregular.py. Any points left here require a sharper T1f or a higher-order analysis. The two pivot walls at z=1/24 and 1/32 need their own T2 treatment.

## Refined finite h,s corner with g a unit

Start on any of the seven positive h,s cones or rays from faces.txt. hscorner.py forms exact combinations cancelling initial forms in h and s. Multipliers are polynomial and the only factors removed from whole exact rows are pure powers of h and s, which are nonzero for the original jet. The expanded family subdivides each original cone by all break rays of its new rows. After this refinement, adjoining the inverse of z(8z−1) to the initial ideal always gives UNIT modulo 65521. Thus a bounded-jet counterexample at the h,s corner with g a unit has z residue 0 or 1/8.

For each centre c, hszfan.py uses the complete three-coordinate fan in (h,s,z−c) when z−c is nonzero. Excluding the empty initial cones leaves 65 of 115 other cones at c=0 and 10 of 35 at c=1/8. For v(h)>v(s) only one relative interior per centre survives. On each such interior the exact exponent fan forces v(z−c)=v(s) and the modular initial equations give sg=(2−32c)(z−c) in initial coefficients. This is checked by power membership. Exact sections z=c have no candidate when v(h)>v(s), as certified by the separately refined two-coordinate fans.

In this open sector put H=h/s, Z=(z−c)/s and b=sg+16z²−2z. Then H and b/s are small, while Z is a unit. Substitute

    h=sH, z=c+sZ, g=(2−32c)Z−16sZ²+b/s.

Using six shortest original rows, the Newton fan in (H,s,b/s) is empty in the whole cone v(b/s)<v(H), for both centres. Its proof is a nonzero constant modular initial row after removing unit monomials. Thus a=b/h is integral, with b=0 also allowed. The resulting strict row 7 has unit w derivative at H=s=0, equal after the indicated monomial division to Z/16 at c=0 and 3Z/64 at c=1/8. The exact Hensel expansion in the smaller-valuation coordinate of H and s is in hscseries.py. The necessary residue ideals through degree seven still have dimension 3 in both anchor charts. Further branching at those residues is required. For the complementary sector v(h)≤v(s), the first residual cones and the exact-section results are in hszfan.txt.

## Rank-two closure on the finite g-edge sheet

Keep the notation n=(z,W,g) and V from the finite g-edge section. At a rank-two centre with unit V_j, set t=n_j/V_j at the actual base coordinates. Because the residue normal vector is a nonzero multiple of V, t has the least positive normal valuation. Solving the two exact linear pivot equations modulo t² gives n=tV+t²E with integral E and E_j=0. These conclusions use the invertible complementary minor at the centre. The polynomials comprising V give the exact kernel of the linear normal matrix for all values of the moving base. Thus using values of V at the actual base also controls any movement in x,h,s.

For each exact row F, let F_d be its lowest homogeneous normal component. The identity F_d(V)=0 makes the coefficient of t^d in F(tV+t²E) identically zero. Since t is nonzero, the actual zero gives the residue equations

    grad F_d(V) · E + F_(d+1)(V) = 0.

The earlier syzygies are a subset of their implications. gthird.py retains the entire affine system in the two free coordinates of E instead of only the sampled polynomial syzygies. It first imposes the known finite base ideal on each V_j-unit chart and then reduces and adjoins all seventeen equations for E. For j=g,z,w the three exact modular standard bases are [1] at 65521. Their Singular script hashes are a4f2fe0701ebdd99, 263496461bebd1a6, 49c42a0f4af4b054. See gthird_all.txt. Thus the sheet contributes no finite g-edge counterexample with normal rank two. The lower-rank case survives its first projective normal tests (glowrank.txt). With V=0 the base is a curve and the normal chart schemes have dimension 2. At the finite all-multipliers-zero locus the normal chart schemes have dimension 1.

In the earlier weighted g-edge basis modulo g³, the normal form of g² is g². The basis contains the pure elements giving g²z and g²(w−h³s), by faithful-flat Kummer descent (gpure.txt). Hence off the sheet, in particular at a z-unit centre, T1f holds for order 2. This information does not establish T2f there. The quotient on the z-unit subchart prior to reinstating x has dimension one as in greduce.txt.

The h-edge order-three obstruction on the simple-root open was checked further in hregloc.py. Eliminating x by E where its coefficient is a unit leaves a modular candidate scheme of dimension one and a weighted basis of 409 elements. The complementary zero-pivot scheme has dimension zero and a weighted basis of 151 elements. These bounds apply to the simultaneous vanishing of the necessary order-two E and the order-three cancellation polynomials. Proposition F excludes their complement on this open, using the exact T2 computation above (hreggen.txt, hregloc.txt). Exact truncation and powers of verified guards justify the x elimination. The zero-dimensional length 28160 in the Kummer ring includes the cover multiplicity.

There is also a smaller T2 problem at the next order of the regular finite h-edge. After eliminating w through H³, and using row 5 as the order-two generator, the exact local ideal modulo H⁴ takes the form

    (H²(E+H E'), H³ B_1,..., H³ B_m, H⁴).

Here the B_i are the order-three cancellation polynomials used above, up to unit factors in R. The H-adic graded pieces are R, R, R/(E), R/(E,B_1,...,B_m). For the top piece, if an order-two coefficient cancels exactly, that coefficient is a multiple of E and must be zero since R is a domain. The remaining order-three contributions are exactly generated by E and the B_i. This also follows by multiplying H²(E+H E') by H first. Since the first three pieces are p-regular, T2 for order 4 on this open is equivalent to p-regularity of the last, smaller coefficient-ring quotient. No characteristic-zero basis or T1 at order 4 has yet been checked for it.

## Local HANN3 probes and projection of the order-three obstruction

The copied input 776ebba1 and normalized basis 64a9f1ad match HSTRICT3. Singular gives literal normal form h³ in the complete bounded chart modulo h⁴. The classes (24z−1)h³, (32z−1)h³ and their product-factor multiple are all nonzero. Four basis rows have all terms divisible by h³. Their quotients generate a six-element standard basis of dimension 4 contained in the annihilator. This is an upper bound on the support of the order-three obstruction. See hann3_probes.txt.

The leading monomials of the same exact modular basis give a stronger point about its projection. Of all leading monomials with h-exponent at most 3 and support in s,z,h, the only two are s⁹z⁷h³ and s¹⁰z⁶h³ (hannleads.py and hannleads.txt). No leading monomial divides z^n h³ or s^n h³ for any n. Therefore neither F_p[z] nor F_p[s] contains a nonzero annihilator of h³. The support of that class projects densely to each coordinate line, since even a univariate polynomial vanishing on the support would give an annihilator after taking a power. In particular the order-three failure survives off the union of the two exceptional z walls, even after inverting their defining factors. This statement uses the whole family, whereas passing at a fixed residue value of z or s can reflect loss of the class under specialization.

There is an exact description of the support on the simple-root open. The displayed filtered form for the ideal modulo H⁴ gives its degree-three submodule R/(E,B_1,...,B_m) multiplied by H³. The same proof applies modulo p because R/(p) is a domain and E mod p is nonzero. Hence on that open the local order-three failure locus is precisely the simultaneous vanishing of E and the order-three cancellation coefficients. It has dimension at most one by hregloc.txt, and at least one component dominates the z line by the leading-monomial test. T2 for order 3 applies outside the two pivot walls, so this is the remaining order-three T1 issue there. A higher-order lift on that component is still required.

After adjoining the guard, the pure-row lower ideal equals (h,P,guard) in the weighted chart (hannpure.txt). In particular P itself annihilates h³. On z=1/24 its equation fixes w. On z=1/32 it becomes 3(128 s a²−2a+s)/128 in unweighted coordinates and implies s=2a/(128a²+1) with both a and the denominator units.

A separate exact valuation argument restricts the pivot walls, including at points where T2 was not computed. The normal rows in hfirst.pkl, which came from exact cancellation of the common boundary multiple and division by h, have the form P U_i+h V_i with p-integral coefficients. Their boundary systems at z=1/24 and z=1/32 are empty if P is inverted (hannwall.py). Each centre must therefore have P=0 in the residue field. Where some U_i is a unit the exact equation forces P/h to be integral. At z=1/32 this holds at every point with s a unit. At z=1/24 the common U_i-zero scheme with s inverted is exactly

    a = -1/(27s),    w = (s^(-2)+5)/432,

with x free. This graph is verified by mutual ideal inclusion at 65521. It is the only possible centre on either wall where P/h can have a pole. When P/h is integral, the 17 affine normal equations U_i(0)(P/h)+V_i(0)=0 at either residue value, with P=0, still leave dimension-two schemes (hannwall_ratio.txt). These are necessary conditions. The new charts do not decide the remaining strict h-edge.

## Excluding the pole of P/h on the strict h-edge

The graph just identified at z=1/24 can also be excluded for v(P)<v(h). Work over the completed valuation ring. Put d=h/P, so v(d)>0 and d≠0. Write the exact seventeen first normal rows as F_i=P U_i+h V_i(h). The three variables z,w,a reduce to the graph with z₀=1/24, w₀=(s^(-2)+5)/432, a₀=−1/(27s) at the actual x,s. Dividing by the nonzero P gives the polynomial equations

    G_i = U_i + d V_i(dP) = 0.

Let L₀=Z_(65521)[x,s,s^(-1)]. Every U_i vanishes at the exact graph over L₀. For rows 0,1,6 of hfirst.pkl, the Jacobian of U in z,w,a on that graph has determinant a p-unit times a Laurent monomial in s (hann_wallpole.txt). Hence these three G_i have a unique formal root through the graph in L₀[[d]], found by solving with that constant normal matrix at each degree.

To identify this root, impose P=0 provisionally. Near the graph, w is eliminated by its unit coefficient 8s(1−32z). Write Ũ_i,Ṽ_i for U_i and V_i(0) after that substitution and clearing powers of this unit. hann_pole_graph.py calculates their compatibility polynomials Ũ_i Ṽ_0−Ũ_0 Ṽ_i. All are divisible over Q by the same 102-term polynomial E after discarding unit powers. Over Q[x,s,s^(-1)] the restrictions of E and Ũ_0 to (z₀,a₀) vanish. The derivative of Ũ_0 in z is a p-unit times a power of s and its a derivative is zero there. Both E_a and the restricted Ṽ_0 are p-unit multiples of a power of s times

    K = 46656 x s³ − 68688 s⁴ + 1944 x s − 2874 s² + 289.

Consequently, after inverting K in Q[x,s,s^(-1)], the two equations E=0 and Ũ_0+dṼ_0=0 have a formal solution z(d),a(d) through (z₀,a₀). Adjoin w by P=0. Since Ṽ_0 is a unit, all the compatibility polynomials then imply Ũ_i+dṼ_i=0 for every i. Here h=dP=0, so these are exactly the restrictions of the G_i. The formal solution with P identically zero therefore agrees with the unique root of the three original pivots over the localized coefficient ring.

The natural map from L₀[[d]] to Q[x,s,s^(-1),K^(-1)][[d]] is injective. Thus P evaluated on the original formal root is identically zero already over L₀. This lets us specialize x,s without inverting K, including on its residue zero locus. At any actual valued zero, the formal root can be evaluated since d is small and s is a unit. The three equations have unit Jacobian at the common residue, so the actual zero and the evaluated formal root agree by the polynomial difference identity with invertible normal matrix. It follows that P=0, contradicting the pole-chart assumption.

Together with the unit U₀ at z≠1/24 and the first wall tests, this proves P/h is integral on the whole bounded finite h-edge. The exact computation uses the existing first normal rows and the formal uniqueness argument. It rules out another pole chart rather than the finite P/h chart. The latter retains the regular obstruction curve and the two dimension-two affine normal schemes stated above.

The full local HANN3 colon timed out at 1200 seconds and 1.11 GB peak (hann3_colon.txt). Its literal remainder and dimension were recorded before the quotient began. A second timeout is reported below. The closure arguments bypass the full annihilator.

## The uniform modular order on the simple-root strict chart is four

The two-hour direct HANN3 repeat timed out at 1.23 GB and left no colon (hann3_colon_local.txt). It repeated the remainder h³. To determine the next order, use the existing simple-root chart and the unit rescaling h=L²H. Use row 7 to eliminate w modulo H⁵. All the other rows have a common exact H² factor at this precision. In the guarded coefficient ring R over F_p, let G_i be the resulting rows divided by H² and truncated modulo H³. Then h⁴ membership in the original thick ideal is equivalent to H² membership in (G_i,H³). The formal pivot is a unit Jacobian, so this statement holds at every centre of the simple-root open. It also applies to the Kummer weighted presentation by faithful flatness.

Write G_5(0)=cE with c a unit as before, and G_i(0)=q_i E. Subtract q_i G_5 from cG_i and divide by H to form A_i+H B_i modulo H². Then

    H² in (G_i,H³)  iff  H in (G_5 mod H², A_i+H B_i,H²).

For the forward implication, in an identity for H² involving G_5 and the new H-multiples, the coefficient of G_5 must itself be in (H) by reducing at H=0. Indeed cE is nonzero in the guarded polynomial ring, which is a domain. Cancelling H gives the right-hand identity. The reverse implication follows by multiplying by H. This reduces the modular computation to order two and omits w without restricting x or parametrizing its pivot locus. Only guard units common to each whole truncated row are divided out.

At fixed z=13 and z=17, leaving s symbolic, h³ fails and h⁴ passes before this second division (hcjets13.txt and hcjets17.txt). Direct un-deflated testing on the whole simple-root open terminated with signal 11 after 52 seconds (hcjets_reg.txt). In the twice-reduced presentation, exact modular F4 gives a 467-element basis on the complete open. Singular finds H has zero remainder. The H²-truncated input SHA256 is 975d572075348786c32543cb6065027bd21a2f8944048cf5957e84c829f658d2. It uses x³,s²,a² with guard weight four. The run was 69 seconds at 1.33 GB (hcdeflate_reg.txt). Thus (T1f) holds throughout the simple-root chart at order 4, and order 3 is ruled out on that open by the earlier support result. This does not verify characteristic-zero T2 at order 4 or any upper bound on the two pivot walls. It removes the direct full h³-colon computation from the critical path.

Both exact pivot-wall fibres z=1/24 and 1/32, with s still symbolic, have least modular order 4 (hcwall_probe.txt). Fixed-wall testing does not control the local family in a neighbourhood of either wall. These are two more lower-bound witnesses for the unlocalized strict chart and give no uniform upper bound there.

At order 4 on the simple-root open, characteristic-zero T2 reduces to the exact coefficient ideal described above. The independent p image of this ideal equals the thin H=0 basis coefficientwise. Its leading form is stable across the two test primes and 24 large primes, with 466 basis elements and up to 511456 coefficients. This is evidence for a reconstruction path, not T2. An initial exact Q computation at both z=13 and 17 timed out. For the x-pivot-unit part of these fibres, the modular coefficient schemes have reduced length 84 at each test prime, with a squarefree degree-84 s-projection. The exact sign quotient s²,sx,sa lowers the basis size but not the coefficient count or runtime with the current Kummer weights (hcflat_parity.txt). At 744 CRT bits, only 154 of 1398 sampled coefficients match the two small primes. The extended HREG4FLAT request targets the original smaller-cost coefficient problem, with exact G'' verification required after reconstruction.

On the z=1/24 wall at the exact first-normal graph, the finite P/h case requires the h-coefficients V_i(0) to vanish since U_i vanish there. This leaves six residue points in (x,s). Eliminating x via its unit slope in K, the exact projected gcd, up to s-unit factors and a nonzero scalar, is 369360 s⁶+29070 s⁴+327 s²+14. The slope in K is a unit at zeros on the s-torus since the constant part at 24s²+1=0 is 579/2. This computation concerns the first equations at the graph with r finite. There is still a free r coordinate at those six centres and it does not prove their closure (hann_wallpole_graph.txt).

For the wall neighbourhoods use the bounded ratio r=P/h directly. At z=1/24 eliminate w from P=h r using the unit w coefficient in P. The equations are r U_i+V_i(h)=0 with w substituted. At z=1/32 the unit U_0 eliminates r, leaving U_0 P+h V_0=0 and U_0 V_i−U_iV_0=0. Multiplying by powers of known units preserves the ideal near the respective wall. In either chart, adjoining (c z−1)h^k and h^(k+1) only specializes the coefficient of h^k. If h^k has zero remainder, an identity in the enlarged ideal yields (1−u(c z−1)−v h)h^k in the original modular ideal. This factor is a unit locally at the wall, giving relative T1. The initial local order-two runs terminated on signal 11 after 31 and 42 seconds (hcwall_thin2.txt). HWALL2 computed these two truncated inputs on the cluster.

## Exact order-four flatness closes the simple-root h chart

HREG4FLAT ended after 256 prime images and 7936 CRT bits. Only 1144 of 1398 sampled coefficients matched both small test primes. This yielded no rational candidate or characteristic-zero check. The large reconstruction is superseded by the following exact presentation.

Use the exact coefficient ideal K=(E,A_1,...,A_10) from hregular.py in R=Z_(65521)[x,z,s,a] with s,z,8z−1,24z−1,32z−1 inverted. Keep the order of rows in hreg.pkl, starting with E at index 0. Write E=Dx+C. Every A_i has x-degree at most two. For each i≥2, form the polynomial numerator N_i=D² A_i(−C/D) in Q[z,s,a]. Write N_i=M q_i for the exact common gcd M of these ten-row-data indices 2 through 10. The quotients q_i for i=7,8,9,10 consist only of guard powers and scalar units. For j=7 the identities

    q_j A_i − q_i A_j = E L_i      (2≤i≤10)

are verified by polynomial division over Q. The scripts check that every coefficient of the generators, q_i and L_i is p-integral, and that the coefficient of the unit part of q_j is a p-unit. This does not invert D. Hence K=(E,A_1,A_7) on the entire simple-root chart (hregci_global.py and hregci_global.txt).

The image of this ideal modulo p has height at least three at every point in its support. One verification uses the exact modular coefficient basis of dimension one. Alternatively, where D is a unit, eliminate x. The only two necessary generators in z,s,a have 621 and 518 terms and are coprime mod p (hregci.py and hregci.txt). The modular section D=0, with the original guards, has dimension zero and length 440 in the unweighted variables (hregci_dim.txt), by independent Singular computation on the three-generator input. These two opens and sections bound the whole dimension by one. At every local prime containing K+p the three reduced elements have height three and therefore form a regular sequence in the regular local residue ring.

In particular every syzygy of the three elements modulo p is generated by Koszul syzygies, which lift to exact syzygies of the integral three-generator presentation. If p f belongs to K, reduce a coefficient vector for this membership modulo p, lift and subtract its Koszul syzygies, and divide the remaining coefficient vector by p. Thus f belongs to K in the local ring. This proves p-regularity of R/K everywhere over p. The lower H-adic graded pieces of the thick order-four chart were already p-regular. This coefficient calculation gives T2 at order 4. Combined with the complete simple-root modular T1 at order 4, Proposition F excludes every integral h-edge counterexample at a simple-root centre. No basis reconstruction is needed.

HWALL2 returns zero on the adapted 1/32 input (01645226, 536 basis elements, dimension 3), establishing relative T1 at order two. The archived 1/24 input (600b63ca, 519 elements) used the constant guard 217*iv^4−1 modulo p due to variable shadowing in hcwall_thin.py. Its nonzero remainder is inconclusive on the intended localized chart. The same correction applies to the archived order-one test at 1/24. The 1/32 generator resets the symbols and used its stated guard. The 1/24 generator is fixed. The following proof for 1/24 uses the correct guards throughout.

## Exact order-two flatness on the adapted z=1/32 wall

Here U_0 is a unit. Work in the guard-localized coefficient ring S over Z_(65521) in x,z,w,s,a with s,z,8z−1,24z−1 inverted. Put δ=32z−1. Write the adapted rows as Q=U_0 P+h V_0 and C_i=U_0 V_i−U_i V_0. All expressions below in h are truncated modulo h². Clearing powers of P_w=−8sδ to project w along P=0 gives constant terms c_i=C_i(0) with a common gcd. The common quotients include guard units, with a pivot at C_6. h32flat.py checks the exact identities d c_i−d_i c_6=P q_i with all coefficients p-integral and d a guard unit. In degree one, subtract q_i Q from U_0(d C_i−d_i C_6). This gives h times the fourteen additional coefficient rows B_i. Thus the adapted ideal mod h² is generated by Q,C_6 and h B_i.

The two lower equations at h=0 are P and c=c_6(0), where the index 6 denotes C_6(h) and c its constant term. The linear polynomial P in w is primitive because its constant part at δ=0 is 3((128a²+1)s−2a)/128. Therefore P is prime over Q and mod p on this open. At δ=0, solving s=2a/(128a²+1) uses units on the s-torus and leaves a domain. The exact restriction of c to that section is nonzero over Q and mod p (24 terms after clearing a guard, h32relation.txt). Thus P,c form a regular sequence modulo p, with p-regular quotient over Z_(p), and δ is a nonzerodivisor modulo (P,c) over Q. The latter follows by the regular sequence P,δ,c and permutation in local rings at the wall. The h-adic pieces of the adapted quotient are S/(P,c) and S/(P,c,B_i). For the second description, a cancellation of the constant coefficients is a Koszul syzygy of P,c. Lift it using Q,C_6(h), subtract it, and divide the remaining coefficient vector by h.

The top coefficient ideal has exactly four generators after the guards are inverted. The code projects first by solving P in w away from δ and then by the affine x equation E from c. The x slope and constant part of E are coprime over Q. The second group of B_i, namely indices 1 through 13 in h32flat.pkl, has a common projected gcd. Its quotients e_i include a guard unit at index 12 even without inverting δ or the x slope. h32relation.py verifies that all e_12 B_i−e_i B_12 have zero double projection, with p-integral coefficients. The vanishing means membership in (P,c) after inverting δ over Q, by primitive affine division by E. Since δ is regular modulo (P,c) over Q, the identities already belong to (P,c) over Q without that inversion. Since S/(P,c) is p-regular, the p-integral identities belong to (P,c) over S as well. Consequently S/(P,c,B_i)=S/(P,c,B_0,B_12).

This four-generator ideal has residue height at least four. At δ=0 the section has dimension zero and length 84, by direct Singular computation. Off δ, eliminate w. The two projected equations on the x-pivot open are coprime mod p in z,s,a, while the x-pivot-zero section gives length 440 and dimension zero. See h32height.txt. Thus the reduced equations form a regular sequence at every maximal ideal of their support. The Koszul argument proves p-regularity of the top coefficient quotient and hence of the whole adapted chart modulo h². This supplies T2 at order two. The positive relative T1 at 1/32 from HWALL2 then excludes the whole wall neighbourhood in this adapted chart. This proof does not use the failed characteristic-zero reconstruction.

## The adapted z=1/24 wall off the first normal graph

Put α=27sa+1. At the residue wall z=1/24, the complement of the first normal graph is exactly α≠0. All candidates have P=0 in the residue, and solving it in w recovers the graph equation for w when α=0. Let G_i denote r U_i+V_i(h) after substituting w=(h r−P|_{w=0})/[8s(1−32z)] and clearing powers of its unit denominator. At h=0 the r coefficient of row 6 is a unit times

    D_r = 1152z²s² + 640z³ − 48zs² − 48z² − sa.

Here D_r|_{z=1/24}=−α/27. The exact pivot check is h24pivot.txt. Localize R=Z_(65521)[x,z,s,a] by s,z,8z−1,32z−1,D_r. Row 6 solves for r formally in h, including on the wall. Its coefficient at h=0 is denoted L in h24runit.py. Scaling h by the computed power of the unit L makes all the truncated substitution coefficients polynomial. Write H for the rescaled h.

The remaining constants have a common polynomial E of 102 terms. Row 0 has constant term equal to a guard unit times E. With row 0 as pivot, subtract the known constant-term multiples from the other rows to obtain rows divisible by H. For relative T1 at original order 2 the tested ideal becomes the pivot row and those new rows divided by H, modulo H² and (24z−1)H. Indeed the coefficient of the pivot in an identity for H² in the original ideal modulo H³ and (24z−1)H² must be divisible by H, since reducing at H=0 gives a multiple of the nonzero E in a domain. Cancelling H gives the reduced test, and multiplying back recovers the original identity. Exact modular F4 gives a 577-element basis and Singular gives H remainder zero. The input hash is fda0c7a2dcf29b6b14a3ecdb072d0084c82d197a9d764a8a5d9147341319b297. See h24runit2.txt.

For T2, the exact truncation modulo H² has graded pieces R/(E) and R/(E,B_i), where B_i are the constants of the divided cancellation rows. This follows by the same cancellation argument and by multiplying the pivot by H. The first quotient is p-regular because E mod p is nonzero. For the second, write E=Dx+C. In the order of h24rflat.py, the projections of B_i after eliminating x for i≥1 have a common gcd, and the quotient for j=11 is a guard unit. The verified identities q_j B_i−q_i B_j=E L_i have p-integral coefficients and do not invert D. Consequently the top ideal is exactly (E,B_0,B_11). The two projected equations are coprime mod p where D is a unit. The D=0 section has dimension zero and length 440 by Singular. Thus the three generators form a regular sequence locally modulo p, and lifting their Koszul syzygies gives p-regularity as on the simple-root open. See h24rflat.txt. These two graded pieces give T2. Relative T1 and Proposition F exclude the whole α-unit part of the wall.

## Exact closure of the remaining first normal graph at z=1/24

Use G_i as in the preceding section, now with only s,z,8z−1,32z−1 inverted. Put ζ=z−1/24 and use α in place of a, with a=(α−1)/(27s). A residue solution with ζ=α=0 has K(x,s)=0 and

    F(s) = 369360 s⁶ + 29070 s⁴ + 327 s² + 14 = 0

by the first normal restriction above. The x coefficient of K is a unit at these points. The polynomial F has two distinct irreducible cubic factors modulo p. For a putative zero work in its complete valuation ring O, and lift its s residue to the exact root s₀ of F by Hensel. Determine x₀ by K(x₀,s₀)=0. Fix r at its actual integral value. At ζ=α=h=0 and x=x₀,s=s₀ every G_i vanishes exactly, for any r. The check in h24graph.py evaluates the equations in Q[s]/(F) with r symbolic, using the explicit inverse of the x coefficient of K.

The same script checks the Jacobian at the residue graph over each of the two cubic fields with r symbolic. The derivative in s is taken at fixed α, so it is ∂_s−(a/s)∂_a in the original coordinates. In the columns x,s, the determinant for rows 0 and 6 is a nonzero constant in r on each field. In the three columns x,s,h, the ideal of all 3-by-3 minors is (1) in each field's polynomial ring in r. Thus there is a unit 3-by-3 minor at every possible residue of r, in every extension of either field. See h24graph.txt.

The first determinant gives a formal solution x(ζ,α),s(ζ,α) over O[[ζ,α]] of G_0=G_6=0 at h=0 through (x₀,s₀). To check all remaining equations on it, write G_i(0)=r Ũ_i+Ṽ_i. The script verifies Ũ_0 is (24z−1) times a guard unit, every Ũ_0Ṽ_i−Ũ_iṼ_0 is divisible by E exactly, and the quotient for i=6 is a guard unit. The two solved equations therefore force E=0, and Ũ_0 G_i(0)=0 for every i. The series ring is a domain and Ũ_0 is nonzero there, so all G_i(0) vanish as formal identities. This argument permits evaluation even at ζ=0.

Evaluate the formal solution at the actual ζ,α, which have positive valuation or are zero. This produces a zero with h=0 at the same z,α,r and the same residues of x,s,h as the putative zero. Choose three rows whose Jacobian in x,s,h has a unit determinant at that common residue. After clearing the unit denominators in s, the polynomial difference identity between the two zeros factors the three differences of these rows as a matrix times the differences in x,s,h. The matrix reduces to the unit Jacobian block at the common residue. Therefore the differences are zero and the putative zero has h=0, a contradiction. Together with the other two charts and the pole exclusions, this exhausts the bounded finite h-edge for unit s,g.
