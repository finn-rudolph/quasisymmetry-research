Last updated 2026-11-27 00:29 by X47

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
| h positive, s,g units | integral | Pole of (sg+16z²-2z)/h excluded exactly below. Further finite-ratio equations in hnormal.txt, implicit.txt and hr5.txt. |
| g positive, h,s units | integral | The exact sheet z=0,w=h³s and its first transverse conditions in gwall.txt and gnormal.txt. Off-sheet and exceptional loci require separate checks. |
| Two parameters positive, third a unit | integral | All three first Newton fans leave nonempty divisors at every tested cone and ray in their complete positive fans, faces.txt. |
| Three parameters positive | integral | Open. |
| One or more parameter poles, all three jet coordinates integral | integral | All pair fans with third parameter a unit in faces.txt. See pair restrictions below. Simultaneous three moving parameters open. |
| Some nonunit parameter, including poles | any jet pole | Open outside any refined chart explicitly identified below. |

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

Define the 1,769 cofactor coefficients to be adj(M)e[R], in the order C, and set all other coefficients to zero. The pivot rows give D e[R] by the adjugate identity. The displayed relations imply d_r times the residual is zero in each other row. Since Q[s] is a domain, every residual is zero. This is an exact determinant formula over Q[s] for all polynomial cofactors of D(s)g². Its denominator has degree at most 22,997. The normalized rows used to form A are necessary for the guarded jets even at values of s where an earlier scalar denominator in the core model has zero guard. The original application is only for s,g nonzero.

Reproduce with supp.py A ... --power 2, aline.py, aleft.py and aleftq.py (arguments and logs in NOTES.md). The exact polynomial identities and nonzero determinant certify the line test asked for in the brief. This gives a dense open of the line. The roots of D, including possible artificial rank drops, have not been excluded on this line. Expanding the full right cofactors is unnecessary for verification.
