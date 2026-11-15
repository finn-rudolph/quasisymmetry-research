# X6: the saturated top-block image

Status: Sections 1–3 prove the saturated-image identities in all normalized direction-field 2-jet coefficients. Section 4 gives generic local regularity with exact rank certificates. Section 5 excludes unconditional degenerate-critical regularity. Section 6 gives an exact rational counterexample to universal critical transversality, even with a nondegenerate critical orbit and R1. Weak G1 remains open. No global rigidity theorem is claimed.

## 1. A small polynomial matrix equivalent to the top block

Use M11's Cartesian form of V(B), at N=6. Normalize B=(B_x,B_y,1) near 0 and B(0)=e_z. This loses no information because V(fB)=V(B). In a fixed orthonormal transverse frame write

    B^1=(p x+q y+a z, r x+t y+b z,0),
    B^2=(sum c_j m_j, sum d_j m_j,0),
    (m_0,...,m_5)=(x^2,xy,y^2,xz,yz,z^2).

All 18 coefficients are independent. Put u=p-t, v=q+r, s2=u^2+v^2. Curvature zero is a=b=0; transverse shear zero is u=v=0.

Let L0, K be M11 Lemma 1. For a homogeneous vector k of degree N in ker L0, use the basis

    k=(-z f_x+chi_y,-z f_y-chi_x,f),
    chi=x^j y^(N+1-j), j=0,...,N+1; f=Re/Im (x+iy)^N.

There are N+4 vectors. Let E(k,B)=(Dk+Dk^T)B and R(k)=K(E(k,B^1),0). Direct differentiation gives

    R(k)=(a partial_y-b partial_x) Delta chi-2 Hess(f):M,
    M=[[p,q],[r,t]],

which is independent of z. Define the polynomial pseudo-lift

    w=(-integral_0^z E_0(k,B^1) dz,-integral_0^z E_1(k,B^1) dz,0),
    f1=Delta^{-1}([partial_z div w]_(z=0)),
    ell(k)=w+(-z partial_x f1,-z partial_y f1,f1).

Here Delta^{-1} is any fixed right inverse on binary homogeneous polynomials; the certificate uses sum_j (-1)^j integral_x^(2j+2) partial_y^(2j). Then

    E(ell(k),e_z)=-E(k,B^1),  div ell(k)=-z^2 R(k)/2.

Thus, when R(k)=0, all degree-(N+1) lifts are ell(k)+k1 with k1 in ker L0 at degree N+1. The remaining compatibility is

    H(k)+R(k1)=0, H(k)=K(E(ell(k),B^1)+E(k,B^2),0).

The map T:(k,k1)->(R(k),H(k)+R(k1)) is therefore kernel-equivalent to M11's top block. At N=6 it is 26 x 21: the upper block is binary degree 4 (5 rows), the lower block ternary degree 5 (21 rows). The frozen degree-8 freedom in the unreduced A8 adds exactly 12 kernel dimensions. The pseudo-lift and equivalence use row/column changes analytic in B's 2-jet, with constant invertible frozen pivots.

The lower polynomial H has z-degree at most 2. Its z^0 coefficients occupy 6 rows; its z^1 and z^2 coefficients occupy respectively 5 and 4 rows, ordered by increasing x-degree. Write R (5 x 10), H1 (5 x 10), H2 (4 x 10) for the degree-6 input k. The degree-7 input k1 enters only the six z^0 rows.

`reduced_top.py` checks all identities over Q in all 18 symbols. `check_reduced.py` independently compares kernel dimensions with the unreduced M8 A8 top block over finite fields; those sample comparisons are cross-checks, not the proof.

## 2. Polynomial graph identity across curvature zero

**Lemma X6.1.** Wherever s2!=0, the image of T is contained in an analytic rank-16 vector bundle Ehat. On the dense generic rank-16 locus it equals Ehat. This bundle extends across a=b=0, and no hypothesis on B^2 or the accident scalar is needed.

Proof. The six lower z^0 rows are included freely in Ehat. In the other active rows, write an output as (rho,eta,zeta) of dimensions 5,5,4. An exact identity is

    H2=F_R R+F_H H1,

where all entries of F_R,F_H have denominator a nonzero rational constant times s2. No curvature denominator remains. Explicitly, F_H has first two rows

    1/s2 [-a v, (a u+b v)/4, -(a v+b u)/6, (a u+b v)/4, -b u],
    1/s2 [-3a u, 3(-a v+b u)/4, -(a u-b v)/2, 3(-a v+b u)/4, 3b v],

and rows 3,4 are minus 3 times row 1 and minus one third of row 2. The following finite algebraic definition specifies F_R unambiguously and supplies a reproducible symbolic proof, rather than a sampled formula. For each binary degree-4 monomial g=x^j y^(4-j), set

    h=sum_(l=0)^j b^l/a^(l+1) integral_y^(l+1) partial_x^l g,
    chi=Delta^{-1} h,

and let I_R be the 10 x 5 matrix of these chi-modes (f=0). Then R I_R=Id and

    F_R=(H2-F_H H1) I_R.

Although this definition starts on a!=0, expanding the explicit degree-6 polynomials proves both (i) every entry of s2 F_R is polynomial, with rational coefficients and degree at most 3, and (ii) H2-F_R R-F_H H1 is the zero polynomial matrix. `saturate_top.py` performs these two exact algebraic checks in ALL 18 background symbols, and compares the a-aligned result with an independent symbolic 10 x 10 inverse (`graph_top.py aligned`). It uses no floating point or modular identity inference. Thus the identity extends to a=0 by polynomial continuity.

Define Ehat by the six free z^0 rows and the graph zeta=F_R rho+F_H eta, with all inactive rows zero. Its dimension is 6+10=16, analytically everywhere s2!=0, and it contains im T. M11's top-block rank formula (or any nonzero generic 16-minor of T) gives equality on a dense open subset. This proves the assertion. QED

## 3. Polynomial annihilator across shear zero

**Lemma X6.2.** Wherever (a,b)!=0, the same generic image extends as an analytic rank-16 bundle, including u=v=0 and including the accident locus.

Proof. Keep both curvature components a,b. Form the polynomial four-row annihilator

    C=[-s2 F_R | -s2 F_H | s2 I_4].

Using row labels C0,...,C3, define

    D0=(C2+3 C0)/s2,
    D1=(C3+C1/3)/s2,
    D2=(v C0+u C1/3)/s2,
    D3=(-u C0+v C1/3)/s2.

All entries simplify to polynomials, even at s2=0. Exact expansion gives D [R;H1;H2]=0. The determinants in columns (zeta_2,zeta_3,eta_0,eta_1) and (zeta_2,zeta_3,eta_1,eta_4) are respectively a^2/4 and b^2/4. Consequently D has rank 4 wherever (a,b)!=0, including u=v=0. Set Ehat to have free lower z^0 coefficients and (rho,eta,zeta) in ker D. Its rank is 6+(14-4)=16. It contains im T and agrees with the preceding Ehat on the dense overlap s2!=0, by dimension. `shear_saturation.py` proves all divisibilities, the annihilation identity and both minors with all 18 coefficients symbolic. QED

**Corollary X6.3 (curve-independent containing space).** At any normalized real direction-field 2-jet where curvature and shear do not BOTH vanish, let Q be the unreduced top block, Q0 its value, and Ehat_Q the bundle obtained by undoing the analytic frozen row reductions above. Then every curve-limit image of the Schur complement is contained in the single space

    E=Ehat_Q(0)/im Q0  in coker Q0.

For curves of generic top rank the limit is exactly E. At a generic curvature-zero point dim E=6; at a generic shear-zero point dim E=2. Curves contained in a lower-rank locus can have smaller limit image; equality for literally every curve (including constant curves) is not asserted or needed.

Proof. The top block can be reduced by invertible analytic row/column operations to constant frozen pivots plus T and zero blocks. Lemmas X6.1–2 give a constant-rank analytic bundle containing its image; undo these operations. In bases adapted to Q0, eliminate Q11. This maps Ehat_Q analytically to a rank-(rank Ehat_Q-rank Q0) bundle in the fixed cokernel, containing im G. At 0 the fibre is E as stated. Limits of subspaces contained in this continuous bundle remain in its fibre. Generic-rank curves attain its full dimension, hence equality. The dimension differences 6 and 2 follow from the critical/shear top ranks; deeper intersections may have larger E. QED

This proves the curve-containment part of M11's proposed criterion for both separate degeneracies, including curves within or tangent to the accident locus. It does NOT prove E cap im O=0 or exclude simultaneous curvature and shear zero.

## 4. A finite transversality certificate and generic local regularity

**Lemma X6.4 (augmented-image criterion).** Let A8(n) be M8's matrix, split into the columns of zeta-degree <=5 and >=6. Suppose at a real base jet the top block has an analytic containing image bundle Ehat_Q of rank 310. If

    rank [A8(n0) | a basis of Ehat_Q(n0)] = 472,                 (4.1)

then n0 has a neighborhood among ALL direction-field 7-jets on which every A8 kernel vector has zero strain at the base point. In particular a symmetric QS equilibrium jet satisfying (4.1) is locally regular, without needing M11's hypothesis R2.

Proof. There are 168 low-degree columns and 327 top-degree columns. Six fixed independent low-degree vectors are the Euclidean translations and rotations; they belong to the kernel for every B. Choose a constant 162-dimensional complement to these Killing vectors in the low columns. The top image is contained in the rank-310 analytic bundle. After choosing an analytic frame of that bundle, the augmented matrix has 162+310=472 columns. Condition (4.1) says they are independent at n0, and a fixed nonzero minor keeps them independent nearby. If A8(n) zeta=0, its low non-Killing part maps into Ehat_Q(n), so independence makes it zero. The remaining low part is Killing and the top part has zero strain at 0. Thus P holds throughout that neighborhood. QED

**Exact certificates.** `certify_limits.py` reuses the GS families and original Cartesian matrices of M11, with FLINT only replacing exact finite-field elimination. It obtains a basis of Ehat_Q/im Q0 by computing the first three curve defects. Corollary X6.3 proves these lie in the containing space, and their dimensions equal its entire dimension, so they span it; arbitrary-curve sampling is no longer an inference in this step. Results:

| stratum | prime | seed | rank Q0 | rank A8 | dim E | dim im O | rank augmented |
|---|---:|---:|---:|---:|---:|---:|---:|
| curvature=0 | 67108859 | 21 | 304 | 466 | 6 | 22 | 472 |
| curvature=0 | 33554393 | 22 | 304 | 466 | 6 | 22 | 472 |
| shear=0 | 67108859 | 23 | 308 | 470 | 2 | 22 | 472 |
| shear=0 | 33554393 | 24 | 308 | 470 | 2 | 22 | 472 |

In all four cases E cap im O=0. The full/reduced matrix calibration also passes 15 independently generated jets at EACH prime, including intersections of the accident and shear strata.

For the transfer from modular nonzero minors to characteristic zero, the required upper bounds are structural, not inferred from modular ranks:

- The frozen elimination gives rank Q=294+rank T. Lemmas X6.1–2 give a containing image of rank 294+16=310.
- At curvature zero and shear nonzero, R on harmonic f is an isomorphism onto the two-dimensional space of harmonic degree-4 polynomials. At degree 7 its rank is similarly 2, leaving 9 terminal modes. The two harmonic chi degree-7 modes have R=0 and H independent of z and harmonic of degree 5; their H can therefore be cancelled by terminal f-modes. Hence ker T has dimension at least 9+2=11, and rank Q<=304. The harmonic H identity is verified with all coefficients symbolic in `critical_rank.py`.
- At shear zero and nonzero curvature, the terminal Ray map is onto binary degree 5, leaving 5 modes. Both harmonic chi leading modes have R=0 and no z-dependent H, identically (`shear_rank.py`), so they also extend. Thus dim ker T>=7 and rank Q<=308.

The matching modular ranks therefore fix the ranks over Q at rational lifts of the sample parameters. The lifts mean: lift the unsolved Cauchy/profile parameters as integers, then solve the two defining critical/shear equations OVER Q for f2,g1. The solved residue representatives must NOT be treated as exact rational roots. The affine solve has nonzero determinant at the recorded primes, so these rational lifts exist and reduce to the displayed points. Ehat_Q is the uniquely extended generic image, defined algebraically over Q; its saturated fibre also reduces at these points (the curvature/shear chart denominators are checked nonzero). Consequently each augmented modular 472-minor is the nonzero reduction of a rational minor, and proves (4.1) at that rational real jet. Its independence persists on a nonempty relatively Zariski-open subset of the respective GS stratum. This is an algebraic certificate of non-emptiness and generic regularity, not a claim that one modular sample proves a universal identity.

The regular GS parameter strata used here are affine codimension two in the two free harmonic Hessian components, at fixed lower data. For curvature zero, the change in the two poloidal components of (B.grad)B is an invertible trace-free-Hessian action on the nonzero poloidal B. For shear zero, choose the poloidal gradient frame with B=(0,T,V), T!=0 and V!=0. A trace-free Hessian variation gives a symmetric poloidal derivative block proportional to [[-h2,h1],[h1,h2]]. In B-perp, with basis e_x and (0,V,-T)/sqrt(T^2+V^2), its traceless symmetric components are proportional to

    -(1+T^2/(T^2+V^2)) h2/2,  -T h1/sqrt(T^2+V^2),

an invertible map. Here T!=0 is C!=0 and V!=0 is grad psi!=0. The coefficient rescalings used to pass from B to its direction are nonzero and do not change this assertion. Thus on these regular parameter charts each stratum is an irreducible rational graph. The complement of the certified regular open subset is a proper algebraic subset of that codimension-two stratum, hence has codimension at least three in the parameter chart.

**Scope.** This proves generic local regularity on the two axisymmetric GS degeneracy strata, and explicitly strengthens the previous curve-wise numerical evidence. Section 6 shows that the exceptional subset for this sufficient criterion is nonempty on the critical stratum. The argument does not cover simultaneous curvature and shear zero and is not a proof of weak G1. The all-direction-field neighborhood at a certified nondegenerate critical jet supplies B2'(b) near that jet, but not near every critical jet in the theorem's scope.

## 5. Why critical-point regularity cannot be unconditional

**Lemma X6.5 (degenerate critical counterexample).** Near x=0 in Cartesian space, set

    B=(0,1+x,1), p=-((1+x)^2+1)/2, u=(0,0,-1).

Then div B=0, J=curl B=(0,0,1)=-u, J cross B=grad p, B cross u=grad p, u.B=-1, and u(|B|)=0. Thus C=-1!=0, D=0 and grad p!=0. The normalized symmetry is Killing and J.B=1, so this example is not in the excluded zero-parallel-current class.

Total pressure P=p+|B|^2/2 is identically zero. The field-line curvature vanishes. At 0 take e_x and (0,1,-1)/sqrt(2) as a transverse orthonormal basis. The off-diagonal transverse derivative of n=B/|B| is nonzero (the derivative of n in the e_x direction has a component along the second basis vector), so its traceless symmetric shear is nonzero.

Nevertheless

    zeta=(0,x,-x-x^2/2)

is an exact V(B) vector: div zeta=0 and (D zeta+D zeta^T)B=0, since (1+x) zeta_y'+zeta_z'=0. Its strain at 0 is nonzero. Hence P fails at every finite prolongation order, and this critical symmetric seed is not locally regular in the sense of the rank criterion.

All identities follow by the displayed one-variable derivatives. This example is isodynamic: |B| is constant on each pressure plane. It has no compact tori and its critical set of total pressure is degenerate with interior. It therefore does not contradict Corollary B2' with nondegenerate critical orbits, and is not an equilibrium meeting the search goal. It demonstrates why the generic regularity result in Section 4 cannot be promoted to all critical symmetric jets without an added hypothesis. It does not by itself refute E cap im O=0 under R1; here R1 already fails.

## 6. Exact rational counterexample to universal critical transversality

**Proposition X6.6.** The proposed identity `E cap im O=0 along the critical locus` is false, even at a real, non-isodynamic symmetric GS jet with C!=0, grad p!=0, a nondegenerate critical orbit of total pressure, and M11's R1. It therefore cannot complete B2'(b) by the suggested universal application of Lemma LR.

Here is an exact rational jet. Let s=R^2-1, z=Z, and solve the formal Grad–Shafranov equation

    Phi_zz=-4(1+s) Phi_ss-(1+s)(1+Phi)-(1+2 Phi)
           =-4(1+s) Phi_ss-(3+s)Phi-(2+s),

with pressure derivative p'(Phi)=1+Phi and F F'(Phi)=1+2 Phi, F(0)=2. Thus

    p=Phi+Phi^2/2, F=sqrt(4+2 Phi+2 Phi^2),
    B=(-Phi_Z/R, F/R, Phi_R/R) in the (e_R,e_phi,e_Z) frame.

At R=1,Z=0 set the Cauchy data

    Phi(s,0)=s+s^2/20+0*s^3+(41281519/5854950)*s^4
             +14 s^5+6 s^6+13 s^7+5 s^8,
    Phi_Z(s,0)=1+s/10+6 s^2+18 s^3+14 s^4+17 s^5+14 s^6+6 s^7.

Higher Cauchy coefficients can be zero; the recurrence fixes a formal symmetric equilibrium to every order. The polynomial analytic Cauchy data also admit the usual local analytic solution of the solved analytic GS equation. Only its finite jet is used here. C=F in the normalized symmetry label is nonzero, and p'(0)=1 with grad Phi!=0. The base field is (-1,2,2), of norm 3. The exact total-pressure gradient vanishes and its transverse Hessian in (R,Z) is

    [[361/5, 96], [96, -323/5]],    determinant=-347003/25 != 0.

The symmetry orbit is the circle R=1,Z=0. This is a nondegenerate critical orbit. The jet is not locally isodynamic: if B.grad |B|^2 vanished identically, then B.grad P would vanish identically; differentiating at the critical point would give Hess(P) B_pol=0, impossible since the displayed Hessian is invertible and B_pol=(-1,2)!=0.

**Exact certificate and proof.** `rational_pencil.py` performs all the following calculations over Q, using SymPy for polynomial construction and FLINT fmpq matrices for elimination. No modular rank drop is used to infer a characteristic-zero rank drop.

1. Keep f4 (the coefficient of s^4) as a variable and the other Cauchy data above fixed. Compute Phi through degree 4 by the displayed linear recurrence. Compute B's direction through degree 3, rotate by the rational orthogonal matrix

       H=(1/3)*[[2,2,-1],[2,-1,2],[-1,2,2]],

   whose third column is B0/3, and divide by the rotated B_z. The resulting normalized field has B0=e_z and a=b=0. The original top block Q depends only on its 2-jet, hence is independent of f4 and has rank 304 over Q.

2. Construct an explicit saturated image without taking any curve limit. For a reduced target (rho,eta,zeta) with zeta=F_R rho+F_H eta, put in the ORIGINAL divergence-equation rows the sources

       degree 6: -z^2 rho/2,
       degree 7: -integral_0^z integral_0^z H dz dz,
       H=H0(x,y)+z eta(x,y)+z^2 zeta(x,y).

   All E-equation rows are zero; H0 is arbitrary binary degree 5. These are 16 columns W. The frozen compatibility K maps the sources to rho and H respectively. The pseudo-lift of the degree-6 source is zero: its E components and its divergence coefficients at z^0,z^1 all vanish. Consequently undoing the triangular frozen reduction introduces no additional correction. Thus the span of Q and W is exactly Ehat_Q, of rank 310. This is also the construction in `normalized_saturation.py`, independently checked against the curve-defect calculation.

3. Use the nine frozen degree-5 modes (seven chi-monomials of degree 6 and two harmonic f-modes of degree 5). Their degree-4 equations vanish. Write A5 for their output in degrees 5,6,7. Modulo Ehat_Q, this gives a 30 x 9 rational matrix pencil

       M(f4)=M0+f4 M1.

   The rank of M1 is 4; a selected maximal minor is exactly

       (4695194360115251399010025472 / 31269715686874816875)
       * (5854950*f4-41281519).

   At the displayed rational root the ENTIRE 30 x 9 matrix has rank 8 (checked by exact rational row reduction). Its nonzero kernel vector, all nine rational coefficients, is in `runs/rational_counterexample.json`. Thus the corresponding degree-5 mode k has A5 k in Ehat_Q.

4. Compute the 36-dimensional rational left kernel of the ORIGINAL Q. Its product with A5 k is nonzero, while the product with the 30-dimensional left kernel of [Q,W] is exactly zero. Therefore A5 k is NOT in im Q. Since its equations of degree <=4 vanish, its nonzero cokernel class belongs to im O by definition. Since it belongs to Ehat_Q, that same class lies in E=Ehat_Q/im Q. This proves E cap im O!=0 over Q and hence over R.

5. R1 and the exact intersection dimension can be checked without a large rational rank computation. Reduce the full Cauchy data above modulo 19. The coefficient f4 reduces to 2, f2 to 1 and g1 to 2, giving exactly the independently checked point f3=0,g2=6 in `runs/critical_bad_check.txt`. The full A8 rank there is 466, Q rank 304 and augmented rank 471. In characteristic zero, the exact rational Q rank304 gives 23 terminal kernel vectors; the six universal Killing vectors give rank A8<=495-23-6=466. The modular 466-minor supplies the reverse inequality. Thus ker A8 consists exactly of Killing plus top-supported vectors: R1 holds. The nonzero rational intersection gives augmented rank<=471, and its modular 471-minor gives equality. Since dim E=6, the intersection has dimension exactly 1. The additional augmented vector starts at zeta-degree5, consistent with the explicit construction.

This proves the proposition. QED

The counterexample concerns a sufficient local-regularity criterion. P still holds AT this jet (R1), and no non-symmetric equilibrium near it has been constructed. Its local regularity, a possible refinement using a larger top block or higher prolongation, and B2'(b) there remain open. It is not a counterexample to Theorem B itself.

## 7. Further exact samples, failed route, and the remaining gaps

These are **CLAIMs from finite-field calculations**, not codimension proofs or real counterexamples unless already promoted by Section 6.

- `deep_scan.py` scans all 361 pairs of second-order GS Cauchy data over F19 with fixed remaining parameters. Counts: 347 generic points, 12 accidents, one curvature-zero point, one shear-zero point, and NO deep event outside those strata. This supports weak G1 but does not bound the codimension of any component over Q or R. A finite set of samples cannot supply that conclusion.
- `critical_scan.py` scans all 361 pairs (f3,g2) on a fixed curvature-zero GS stratum over F19. There are 343 transverse points, 17 points with intersection dimension 1 and nonzero transverse Hessian determinant, and one deeper critical point with intersection dimension 3 and degenerate Hessian. R1 holds at all sampled points. Section 6 gives the exact rational lift of one of the 17 nondegenerate exceptions.
- `shear_scan.py` scans all 361 pairs (f3,g2) on a fixed shear-zero GS stratum over F19. There are 359 transverse points and two nontransverse points. At (9,18), Q has rank308, A8 rank470, E has dimension2 and is entirely contained in im O; the extra augmented vectors first appear at zeta-degree5. At (15,12), Q has rank307, A8 rank469 and the intersection is one-dimensional. R1 holds at both. The first exception persists with all fourth-and-higher Cauchy data zero and is reproduced by the independent normalized saturated-source calculation. No real/rational lift is asserted here.
- A candidate explanation of the first shear exception was `directional derivative along B of the transverse shear vanishes`. `shear_derivative.py` solves that condition exactly, giving f3=-70931/8436480 and g2=-1479901/2812160 for the selected lower data. They reduce to (3,13) modulo19, which is transverse in the scan, not to (9,18). That proposed explanation is ruled out for this family.

What remains open:

1. Local regularity at the rational critical counterexample of Section 6. P holds at the point, but Lemma LR's proposed transversality hypothesis fails. A larger top block, a higher prolongation, or a different induction would be needed; the disproved universal hypothesis cannot simply be assumed.
2. A universal statement or a precise exceptional-locus description for shear-zero transversality, and the simultaneous curvature/shear-zero locus. The image-extension part itself is settled off the simultaneous locus.
3. Weak G1: codimension at least two of the deep rank-drop events in Sym away from curvature, shear and accident degeneracies. The small top-block normal form excludes only the high-degree beginnings already covered by M11; it does not control the degree<=3 vectors and their higher-jet dependence. No valid symbolic codimension argument was found here.

## 8. Reproduction

Run from the repository root, always through the helper. All scripts and outputs stay in swarm/X6; imported older code is read-only.

    swarm/sw run X6 swarm/X6/reduced_top.py 6
    SW_TIMEOUT=900 swarm/sw run X6 swarm/X6/graph_top.py aligned
    swarm/sw run X6 swarm/X6/saturate_top.py
    swarm/sw run X6 swarm/X6/shear_saturation.py
    swarm/sw run X6 swarm/X6/critical_rank.py
    swarm/sw run X6 swarm/X6/shear_rank.py
    SW_TIMEOUT=900 swarm/sw run X6 swarm/X6/rational_pencil.py
    swarm/sw run X6 swarm/X6/rational_counter_mod.py
    M8_PRIME=33554393 P1_PRIME=33554393 swarm/sw run X6 swarm/X6/rational_counter_mod.py

The first two commands regenerate the cached symbolic matrices; all caches are also committed. The rational pencil certificate takes about 10 seconds on this machine. The independent aligned symbolic inverse takes roughly 2 minutes. Redirect long-run output to a file in swarm/X6/runs as in the saved runs. The generic-stratum certificates are `certify_limits.py` (or `check_fast_limits.py`), with MODE=crit or sigma and seeds21/22 or23/24; both M8_PRIME and P1_PRIME must select the same prime. `runs/cert_*`, `runs/check_reduced_*`, `runs/rational_*`, and the three scan logs contain the completed outputs.
