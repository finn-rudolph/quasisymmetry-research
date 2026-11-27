Last updated 2026-11-27 00:10 by X47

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
