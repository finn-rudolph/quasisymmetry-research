# Theorem C, general form: the depth-three bound

Status (2026-11-14): D3 and the general-form local Theorem C proved below, with exact symbolic identities and completed checks at two primes. Awaiting independent swarm referee review.

This fills the D3 step left open in `swarm/M12/theorem.md`. The required kernel dimension at N=9 is **36** for the top three degree blocks; 37 is the top-four value. The argument uses a smaller leading subspace than M12's entire t-independent symbol kernel.

## 1. Statement and notation

Use M12's general class-(c) normal form, not its Boozer restriction:

    u = partial_s, B = partial_t, det(g)=1,
    g_tt=b(psi,t), g_st=c(psi,s),
    g_pt=w(psi,t)+Lambda(psi,s), w_t=b_psi+p'(psi).

The four unknowns are E=g^{psi psi}, F=g^{psi s}, Lambda, c. The two latter functions may vary with s. The data b,w,p' are fixed when linearizing. Let M_N be the matrix with all Ricci equations through degree N-2 and the first-order Raychaudhuri equation Ric(B,B) through degree N-1, exactly as in M12. M_N^{>K} restricts its columns to degrees greater than K.

Let a=nabla_B B and a_perp=a-(a.B)B/|B|^2. All statements below concern actual smooth flat background jets, with B divergence-free and nonzero. Assume

    a.B != 0, a_perp != 0, E>0,

and the frozen second-order curvature kernel at degrees N-1 and N maps onto all t-affine Raychaudhuri polynomials. These are open conditions and hold at seeds A,C,D. Write m=N-2; we use N=9, m=7.

**Lemma D3 (structural form).** Under these conditions,

    dim ker M_N^{>N-3} >= 2N+18.

In particular the dimension is at least 36 when N=9. Near A,C,D the top-two kernel has dimension at most 30 by its modular rank minor and semicontinuity, so at least six independent degree-7 leading parts extend through degrees 8 and 9. One is the relabelling part. The proof does not require a closed magnetic orbit; closed lines motivate this normal form.

**Theorem C, general form.** Let J0 be the adapted 11-jet of Solov'ev seed A, C or D. There is a neighborhood of J0 such that every general-form class-(c) equilibrium with C^12 adapted normal-form coefficients and an adapted 11-jet in that neighborhood at one point has, locally, a nonzero function k(psi) for which k u is Euclidean Killing. Assume the normal form is defined on a neighborhood with grad p!=0, B!=0 and positive definite Euclidean pullback metric. In that neighborhood c=C(psi) and D=C'-Lambda_s are flux functions. At the seeds C0 is respectively 19/10, 7/5, 5/3, hence nonzero.

The use of an 11-jet and C^12 is deliberate: the general form uses N=9. M12's 9-jet/C^10 statement uses N=7 and concerns the Boozer form.

## 2. Geometric interpretation of the truncated matrix

A metric variation h is allowed precisely when

    tr_g h=0, h(B,B)=0, L_B sigma=0, sigma=i_B h.                 (2.1)

In adapted coordinates these say h_tt=0, h_tpsi and h_ts are independent of t, and the determinant variation is zero. The two remaining transverse components are arbitrary. Thus (2.1) is exactly the tangent space parameterized by dE,dF,dLambda,dc.

On allowed variations the second-order part of dRic(B,B) vanishes. Its coefficient through degree N-1 is therefore determined by the allowed N-jet. The matrix can equivalently be defined by

    dRic(h)=O(|q|^(N-1)), dRic(h)(B,B)=O(|q|^N).                (2.2)

This description is invariant under changing local coordinates. The jet filtration is invariant too. Once the lower curvature coefficients vanish, the first nonzero scalar Raychaudhuri coefficient transforms by the linear part of the coordinate change only. We may consequently work in Cartesian coordinates, with B0=e_z and transverse variables (x,y). In the linear change back to adapted coordinates, x,y do not depend on t and z is a nonzero multiple of t plus a transverse linear form. Spaces of polynomials of t-degree at most j correspond to those of z-degree at most j.

In Cartesian coordinates set S(zeta)=grad zeta+(grad zeta)^T. A polynomial h of degree at least 2 with zero linearized curvature is S(zeta), with zeta one degree higher, uniquely once lower Killing terms are removed. This is the polynomial Saint-Venant/Poincare lemma; in three dimensions zero linearized Ricci is equivalent to zero linearized curvature. For a homogeneous degree-r h the explicit homotopy is

    zeta_i = (h_ij q^j)/r - partial_i(h_jk q^j q^k)/(2r(r+1)).   (2.3)

The formula follows by integrating partial_i partial_j zeta_k = (partial_i h_jk+partial_j h_ik-partial_k h_ij)/2 and Euler's identity. It also verifies exactness directly. We use it only in degrees >=5.

## 3. A curvature-lift lemma

Suppose an allowed q-jet h satisfies dRic=0 through degree q-2 and the Raychaudhuri equation through degree q-1. Then it extends by one homogeneous metric degree to an allowed jet whose **entire curvature** vanishes through degree q-1.

Proof. By (2.3), write h=S(zeta) through degree q. Append an unknown homogeneous zeta_{q+2}. At the new degree the constraints h(B,B)=0 and L_B sigma=0 determine, respectively, partial_z zeta_{q+2,z} and partial_z^2 zeta_{q+2,perp}. They can be integrated as polynomials. The vertical component of the second constraint is automatically compatible with the first, by

    (L_B sigma)(B)=B(sigma(B)).

The remaining integration freedom is a transverse constant-in-z vector G, a z-linear transverse vector z A, and a constant-in-z vertical scalar f. At this stage div zeta_{q+2} may be nonzero.

Its coefficients of z-degree >=2 vanish exactly when the previous Raychaudhuri residual vanishes. To see this without an integrability assumption, let T=2 div zeta_{q+2}, the new trace defect. Correct the metric at this degree by k_ab=-(T/2)delta_ab, k_az=k_zz=0 (a,b transverse). This restores trace zero while preserving the leading h(B,B) and L_B sigma constraints. Since S(zeta) is pure gauge on a flat background, its curvature is zero. The frozen formula gives

    dRic_zz(k)=-(1/2)partial_z^2 tr(k)
              =partial_z^2 div zeta_{q+2}.

This equals the Raychaudhuri residual of the original allowed q-jet: its value cannot depend on the free next-degree allowed transverse coefficients. Thus the assumed equation makes div zeta_{q+2} affine in z. Prescribing div_perp A and div_perp G removes these two coefficients; divergence of homogeneous transverse vector polynomials is onto. The added vector field then has zero divergence, satisfies all allowedness constraints, and gives a pure-gauge curvature lift. QED.

This lemma also applies to a single frozen full-symbol element, viewed as a jet with all lower terms zero. It explains why no extra second-order obstruction enters the following argument.

## 4. Frozen symbols and a smaller leading subspace

The dimension calculation of M12 Section 3 can be stated in the following form. At metric degree r, the frozen second-order curvature kernel on allowed variations is

    zeta=(z(a_h-grad f)+v, f), div_perp a_h=Delta f,
    v=rot chi, rot chi=(chi_y,-chi_x).

It has dimension 3r+7; h=S(zeta) is z-affine. Its Raychaudhuri image is in the 2r-1 dimensional space of z-affine homogeneous polynomials of degree r-1. Hence the **full** frozen symbol kernel has dimension at least r+8. Near the stated seeds the Raychaudhuri map is onto at r=8,9 (exact certificates give ranks 15,17).

For the leading metric degree m, restrict further to z-independent zeta0=(v,f), with

    div_perp v=0, a0.zeta0=0.                                 (4.1)

This defines X0. After rotating and rescaling coordinates/field, write a0=(1,0,d), d!=0. Then

    v=(chi_y,-chi_x), f=-chi_y/d,

where chi is an arbitrary homogeneous binary polynomial of degree m+2. Thus

    dim X0=m+3.                                                (4.2)

There are no Killing ambiguities at these degrees. Every member belongs to the full leading symbol kernel: its Raychaudhuri symbol is -a0.Delta zeta0=-Delta(a0.zeta0)=0. This is stronger than the usual requirement that a0.zeta0 be harmonic; it removes the two harmonic directions.

Every X0 element has a one-level joint extension. Indeed, the curvature-lift lemma supplies zeta1, whose forced quadratic part is

    zeta1=z^2 U+z V+W,
    U_perp=-(S(v)b+d grad f)/2, U_z=-(b.grad f)/2,
    b=(1,0).

Because b.v+d f=0,

    U=-(1/2)partial_x zeta0.                                  (4.3)

The only possible z^2 term in the next Raychaudhuri residual is -a0.Delta U=0. All remaining terms are z-affine. Surjectivity of the frozen degree-(m+1) curvature kernel onto these polynomials removes them. This proves the needed one-level extension on X0, independently of the broader f-type version of M12's D2.

The space of pairs (h_m,h_{m+1}) produced in this way, including all homogeneous degree-(m+1) full-symbol freedom, has dimension at least

    (m+3)+(m+9)=2m+12.                                       (4.4)

## 5. The cubic cancellation

For any pair in (4.4), the curvature-lift lemma supplies a second correction zeta2. Its z-degree is at most 4. We prove that the remaining Raychaudhuri residual has z-degree at most 2. This includes the whole middle-symbol freedom, not merely one selected lift.

Here are the complete algebraic formulas for this step. They are also an exact symbolic certificate in `symbolic_high.py`; all derivatives of the arbitrary functions are treated symbolically over the rational function field in the background parameters.

Write r=(x,y),

    M=grad B(0)=[[A,B,1],[C,-A-d,0],[c1,c2,d]],
    B1=M(x,y,z),
    B2=z Q r+z^2 e+H(r),

where Q is any 3-by-2 matrix, e=(e1,e2,e3), and H is any transverse quadratic vector polynomial. The trace of M is zero by div B=0. No restriction on Q or e is used.

Let g=grad_perp f, K=[[A,B],[C,-A-d]]. The divergence-free first lift has

    U=-partial_x zeta0/2,
    V_perp=(f,0)+rot eta, V_z=-g.Kr,
    W=(W1,W2,f1),

with arbitrary homogeneous eta and arbitrary transverse functions W1,W2,f1 subject only to the lower divergence equation. The symbolic cancellation below holds even without that lower equation. Set S_j=S(zeta_j), sigma0=S0 e_z, sigma1=S1 e_z+S0 B1.

The forced part of zeta2 is obtained by polynomial integration of

    T := partial_z zeta2,z
       = -B1.S1 e_z - B2.S0 e_z - (B1.S0 B1)/2,

    partial_z^2 zeta2,perp
       = -grad_perp T - partial_z(S1 B1+S0 B2)_perp
         -[(B1.grad)sigma1+M^T sigma1
           +(B2.grad)sigma0+(grad B2)^T sigma0]_perp.            (5.1)

These are exactly h(B,B)=0 and L_B sigma=0 at the new degree. The terms H(r) and the new integration constants affect only z-degree <=2 of zeta2. Arbitrary W1,W2,f1 are retained in the certificate; they cancel from the high coefficients. Directly from (5.1),

    [z^4]zeta2=(1/8)partial_x^2 zeta0,
    [z^4]div zeta2=0.                                         (5.2)

To display the other identity compactly, put L=Delta chi and G=[z^3]div zeta2. Expansion of (5.1) gives

    6G = -(Kr.grad)partial_y L
         + A(chi_yyy-3chi_xxy)-2B chi_xyy
         + C(chi_xxx-chi_xyy)+2d chi_yyy
         + ((c1+1+2e3)/d-2e1)partial_y L
         + 2e2 partial_x L - partial_y Delta eta.              (5.3)

For clarity, the first-order Raychaudhuri operator used to compute the residual follows by expanding div(L_B sigma)-(1/2)Delta(h(B,B)). For trace-free allowed h it is exactly

    dRic(B,B) = -a.div h -(B.grad h):M
                -B_j M_ki(partial_k h_ij-partial_i h_kj)
                -h:grad a.                                  (5.4)

Here M_ki=partial_i B_k and a=(B.grad)B; repeated Cartesian indices are summed. Terms involving the last expression in (5.4) have z-degree <=2 at the degree of interest. Substitute h=S0+S1+S2, retaining the correct homogeneous orders, into the other terms. Equations (5.1)-(5.3), with f=-chi_y/d, give the polynomial identities

    R4 := [z^4]Res = 0,
    R3 := [z^3]Res = -5 partial_x G.                           (5.5)

This is an identity in arbitrary chi,eta,W1,W2,f1 and arbitrary M,Q,e as above. It can be checked by differentiating (5.3): the coefficient of each derivative of these arbitrary functions in R3+5 partial_x G cancels. `symbolic_high.py` constructs (5.1) and (5.4) independently, asserts (4.3), (5.2), (5.3), and (5.5), and returns literal zero, with rational symbolic arithmetic and no sampling.

The curvature lift is divergence-free, so G=0. Consequently R3=R4=0. Residual terms of higher z-degree cannot occur: zeta2 has degree at most 4 in z, zeta1 at most 2, and zeta0 is independent of z; in (5.4) the successive coefficient degrees are 0,1,2. This proves the required support bound Res in {z-degree <=2}. QED.

## 6. Dimension count: proof of D3

Apply the degree-N frozen curvature kernel to cancel the z-affine part of Res. This is possible by the stated surjectivity. Modulo these corrections, the only residual is z^2 times a homogeneous binary polynomial of degree

    (N-1)-2=m-1,

a space of dimension m. Thus the space of triples (h_m,h_{m+1},h_{m+2}) satisfying all equations has dimension at least

    dim(pair space) - m + dim(full symbol at degree m+2)
      >= (2m+12)-m+(m+10)
       = 2m+22 = 2N+18.                                     (6.1)

All choices of intermediate lifts are linear choices between finite-dimensional vector spaces. Different choices do not affect this lower bound. The triples have zero jet through degree m-1=N-3. They therefore lie in ker M_N^{>N-3}, proving D3.

This argument avoids needing a background-independent formula for all six potentials. A precise intrinsic characterization is available: start with the homogeneous chi in (4.1), perform the two curvature lifts, and require the z^2 residual to lie in the image of the middle full-symbol freedom. Near the seeds this selects at least six independent leading h_m, and exactly six in every certificate case. Their leading (dLambda,dc) is exact, namely d phi, because sigma0=grad f. The finite-field certificate integrates this pair to phi and prints its annihilator in the ordered basis psi^i s^(N-1-i), i=0,...,N-1. It verifies that this space equals the leading space of the full top-three matrix kernel, not just an arbitrary six-dimensional subspace. The relabelling potential psi^(N-1) belongs to it.

## 7. Seed ranks, rational arithmetic, and the open set

For A,C,D, `certify.py` reproduces at p=33554393 and p=67108859:

    M9: 550 columns, rank 507;
    top1,top2,top3 nullities: 17,30,36;
    frozen curvature-to-Ray ranks at degrees 8,9: 15,17;
    dim X0=10; surviving leading space dimension 6.

Both a.B and |a_perp|^2 are nonzero modulo these primes, so their rational seed values are nonzero. Denominators used by the seed construction are units at the primes. Positivity is a real-geometric property of the actual seed metrics, not inferred from a finite field.

The direction of the rank comparison matters. The modular rank gives rank_Q M9 >=507 and hence dim_Q ker M9 <=43. D3 gives dim_Q ker(top3)>=36, since the real proof applies to the rational seed matrix and real and rational ranks agree. The seven relabelling vectors with independent leading degrees 0,...,6 have independent projections and lie in ker M9, so dim_Q ker M9 >=36+7=43. Therefore

    dim_Q ker M9=43, dim_Q ker(top3)=36,
    dim_Q pi_6 ker M9=7.                                    (7.1)

The modular top-three rank supplies the matching upper bound of 36 there. This supplies both inequalities; modular ranks alone would not suffice.

More generally, the proof works at any symmetric solution jet in the Zariski-open set on which: C0!=0, a.B!=0, |a_perp|^2!=0; the degree-8 and degree-9 frozen maps have ranks 15 and 17; and M9 has a nonzero 507-by-507 minor. Intersect with E,b>0 and the valid normal-form locus. D3 and the seven relabelling vectors then give (7.1) throughout that set. It contains A,C,D. Near any such seed, semicontinuity of the fixed minors and D3 give the required upper/lower bounds on the actual solution jets, without a claim about all non-solution jets.

## 8. From D3 to a Killing field

The argument is M12 Section 2 with N=9,K=6; it is repeated to fix the hypotheses. Put

    v=partial_s(E,F,Lambda,c), r=(0,E,-c,0).

Relabelling s -> s+alpha(psi) gives kernel vectors alpha v-alpha' r at every solution jet. By semicontinuity and D3, near J0,

    dim pi_6 ker M9(J) <=43-36=7.

The eight-dimensional space of alpha of degree at most 7 therefore has a nonzero element with alpha v=alpha' r modulo degree >6. It cannot have a zero of positive order at the base point: alpha' r would start one degree earlier than alpha v, and r0!=0 because E>0. Normalize alpha(0)=1. Then v=A(psi)r through degree 6 at the point.

Apply this at every nearby point. The zero-jet relation gives E_s=c_s=0, F_s=A E, Lambda_s=-A c, with A=F_s/E. The first-jet relation gives A_s=A_t=0, so A depends only on psi. Thus C=c is a flux function and D=C'-Lambda_s is too. With k=exp(integral A dpsi),

    L_(k u) g = (kA-k') r =0.

Moreover [k u,B]=0 and (k u)(p)=0. Hence the equilibrium is locally invariant under a nonzero Euclidean Killing field. This proves the stated general-form theorem.

## 9. Analytic global continuation and limits

If B and p are real analytic on a connected domain in R^3 and the theorem applies at one point, the local Killing field is the restriction of a single global affine Euclidean Killing field K(x)=a+omega cross x. The analytic tensors L_K B and K(p) vanish on a nonempty open subset; the identity theorem makes them vanish throughout the domain. Thus the same K preserves the fields everywhere. To conclude that its full one-parameter group also preserves the chosen domain requires the corresponding domain/boundary invariance; that is a separate geometric condition.

This is local rigidity near the stated symmetric seed set, not a proof that all class-(c) equilibria are symmetric. It does not cover jets avoiding that set, C=0, the acceleration degeneracies excluded above, or regularity below the stated C^12 hypothesis. Finite nonsymmetric solution jets used for checks do not establish nonsymmetric actual solutions.

## 10. Reproduction

Run only through the swarm helper, from the repository root:

    swarm/sw run X2 swarm/X2/symbolic_high.py
    swarm/sw run X2 swarm/X2/operator_identity.py
    M12_PRIME=33554393 P1_PRIME=33554393 swarm/sw run X2 swarm/X2/certify.py
    M12_PRIME=67108859 P1_PRIME=67108859 swarm/sw run X2 swarm/X2/certify.py

The certificate constructs actual seed jets and M12's nonsymmetric low-order solution jets, verifies their solved Ricci/Ray orders, checks the leading displacement using (2.3), enforces a.zeta0=0, checks the high residual cancellation and equality of the six-dimensional leading spaces, and records the potential annihilators. It also checks that the top-three matrix depends only on the background through degree 3: truncation at degree 2 changes it; truncation at degree 3 leaves it unchanged. M12's solution jets solve all Ricci numerators through degree 2 and Raychaudhuri through degree 3, more than the flatness needed for this check.

Exact symbolic outputs: `runs/symbolic_high.txt`, `runs/operator_identity.txt` (an independent derivation of (5.4) for completely arbitrary B and symmetric h, retaining the trace term). Finite-field outputs: `runs/certify_p33554393.txt`, `runs/certify_p67108859.txt`. The polynomial symbolic identity is the proof of the cancellation; finite-field samples are reproducibility checks, not substitutes for it.
