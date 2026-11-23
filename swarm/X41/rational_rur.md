Last updated 2026-11-22 23:45 by X41 (Codex)

# A reconstructed rational description of the806 sign orbits

Status: ALL FOUR exact Q source identities PASS,1528.7s/4.674GB. The field
irreducibility, sign extension,37-adic identification, and Galois/product
argument passed independent arithmetic and written-proof audits in
`rur_irreducibility_audit.md` and `rur_galois_audit.md`. The large four-row
integer computation was reviewed but not independently rerun in full; its
inputs also have independent-prime and original37-seed checks. This is an
exact explicit construction of1612 points. The separate completed proof in
`constructed_norm_completeness.md` establishes that these are ALL constructed
parameter pairs. Full normalized Gamma11 may still have additional finite
nonzero-offset components.

## Exact polynomial and coordinate data

Let P be the primitive integer polynomial of degree806 whose coefficients,
in ascending order, are in `runs/rur_candidate_P.json.gz`. Its leading
coefficient L has6053 bits and its largest coefficient has6681 bits. Its
constant term is nonzero and gcd(P,P')=1 over Q. Put p=P/L.

Let NX,NY,NH be the rational polynomials of degree at most805 whose complete
coefficient lists are retained in the corresponding
`runs/rur_smooth_NX_k1024.json.gz`, `...NY...` and `...NH...` bundles. Their
common rational denominator sizes are7604,12193,7691 bits. Define

    t=g²,
    X(t)=NX(t)/p'(t),  Y(t)=NY(t)/p'(t),  H(t)=NH(t)/p'(t),
    h=H(t)*g,         a2=X(t)*g,          a3=Y(t)*g.

Every coefficient of P matches the independent806-orbit lift at65521^128
and the higher-precision65519^1024 lift. Every coefficient of NX,NY,NH
matches the independent65521^128 derivative-coordinate residue. These are
checks on specific rational candidates, not a substitute for Q identities.

`rur_exact_source.py` performs the latter verification with integer arithmetic.
For each coordinate, write its numerator polynomial as N_i/d_i, with integer
N_i. Then X_i=L*N_i/(d_i*P'). After canceling gcd(L,d_i), choose a common
constant denominator C and write all three coordinates as n_i/D with
D=C*P'. The program verifies gcd(P,D)=1.

The original four-core source has definite total parity under
(a2,a3,h,g)->(-a2,-a3,-h,-g). Substitution and division by the harmless
parity power of g give four exact polynomials f(t,X,Y,H). For source
coordinate degree d, the program evaluates the INTEGER polynomial

    V(t)=D(t)^d*f(t,nX(t)/D(t),nY(t)/D(t),nH(t)/D(t)).

It clears the source's rational constant denominator first. Homogeneous
Horner evaluation avoids fractions. Exact integer division then returns
V=P*Q with zero remainder, and a separate multiplication verifies P*Q=V.
Since P is primitive, Gauss's lemma justifies integral quotients whenever
the rational divisibility is true. This avoids enormous rational remainder
coefficients. All source/input hashes, degrees, coefficient heights and
integer-polynomial digests are retained in `rur_exact_source_row*.json.gz`.
The implementation has planted-fault tests and was independently reviewed.

Since all four source identities pass, every root t of P and either root g of
g²=t gives an actual constructed normalized stage11 point under the g-only
regular reconstruction. All1612 g values are distinct. This describes a
specific component and does not establish an upper bound for the full locus.

The complete real-root and interval sign audit is `rur_real_count_audit.md`:
P has34 positive and38 negative real roots, hence exactly68 real parameter
pairs. Of these,38 satisfy g(g-4h)>0 and30 satisfy g(g-4h)<0; none is on the
elliptic boundary. The34 positive-g representatives and exact-certificate
references are in `real_constructed_points.md`.

## Irreducibility and the sign extension

`rur_P_irreducibility.py` factors the explicit P modulo four good primes,
checks every factor's irreducibility and their product, and intersects the
possible degrees of a rational factor. The modular degree partitions are

    101: 1,3,3,4,6,15,24,35,42,47,626
    103: 1,9,85,711
    107: 1,2,19,94,123,279,288
    109: 2,2,3,12,17,54,106,282,328.

Each preserves P's degree and is squarefree. A proper Q factor would have a
degree equal to a subset sum of each partition. The intersection of these
four subset-sum sets is exactly{0,806}. Thus P is irreducible over Q.
All factor coefficients and products are in `runs/rur_P_irreducibility.json.gz`.

In the degree626 residue factor at101, the norm of t is27, and
27^50=-1 modulo101. Thus t is nonsquare in that residue field. Because the
whole P algebra over Z_(101) is finite etale, it is normal. If t had a
square root in Q(t), that root would be integral over this normal algebra
and belong to it; its reduction would make t square in every residue factor,
a contradiction. Hence[Q(t,sqrt(t)):Q(t)]=2 and P(g²) is irreducible of
degree1612. The exact witness is `runs/rur_P_sign_extension.json.gz`.

The1612 located parameter pairs
therefore form one Galois orbit, with g a primitive coordinate. This does not
exclude another Galois orbit elsewhere in the finite full failure set.

## Identification with the checked37-adic nonlinear obstruction

`rur_prime37_identify.py` checks P(28)=0 and P'(28)=2 modulo37. Its three
coordinate rational functions have unit denominators there and values
(X,Y,H)=(26,29,2). With g=19 these give
(h,a2,a3)=(1,13,33), precisely the independently checked original seed.

The four Q source identities, the simple root of P and the unit
source Jacobian identify this with the UNIQUE37-adic source lift used in
`quadratic37_control.md`. Irreducibility then transports every nonzero
rational rank minor from that algebraic point to all its conjugates.
In particular, at the chosen section a8=0, the rank21/29/30 quadratic
obstruction and smooth-resonance germ hold at all1612 reconstructed
backgrounds, allowing h,g and background coordinates to move and excluding
ramified nonsymmetric arcs there. The exact same Galois argument applies to
the original K and high-normal chart units.

There is in fact an exact transport to EVERY finite a8, using the previously
recorded full-polynomial product identity rather than merely a normal-linear
identity. M64's `result.md` Sections1.2–1.4 and `runs/dict_L11.txt` verify, for
the cumulative raw stage11 equations,

    8*s0*partial_s7 F = 2*h*partial_a8 F + s0*partial_ni8 F,

and the newest coordinates enter linearly. Thus on h!=0 the invertible change

    Z_s7=s7+4*s0*a8/h,    Z_ni8=ni8-s0*a8/(2*h)

gives F(other,a8,s7,ni8)=F(other,0,Z_s7,Z_ni8), an exact product with the a8
line. See `structural_analysis.md` Section7 and `theorem.md` Section2 for the
coefficient proof and equivalence of raw generators. It fixes h,g,s0 and
the lower backgrounds, preserves the symmetric and nonsymmetric loci, and
is regular when h varies near any nonzero conjugate value. Hence the local
rigidity conclusion at a8=0 transports to every finite a8, including arcs
with ramified motion in that coordinate. No uniform neighborhood width as
|a8| tends to infinity is asserted.

All stated source gates and the independent irreducibility/Galois/product
audit have passed. Thus every reconstructed background, with every finite
a8, is locally rigid for the FULL nonlinear stage11 equations even when
parameters and backgrounds move, including ramified arcs. This concerns the
identified component and its germs; it does not exclude a different
background over the same parameter pair outside the constructed component.
