Last updated 2026-11-21 15:10 by X39 (Codex)

# A finite presentation and degree bound for the canonical frozen model

Evidence: **hand proof, unrefereed**, about the explicitly defined canonical
model (CF) of `structure.md`. Its identification with all-stage frozen sliding
fibres is supplied separately by `allstage_work.md`, not assumed in this proof.
The model has arbitrary frozen scalar alpha and characteristic-zero field k.
Assume hgs(h-s)!=0 until Section 6. Write v=g-4h+4s and

    q=g xi^2+v eta^2,  r=(xi^2+eta^2)^2,  w=zeta^2,
    S=k[q,r,w],  deg(q,r,w)=(2,4,2).

The dual variables are normalized so constant-coefficient derivative lift is
ordinary multiplication. The ambient degree-d space V_d consists of monomials
xi^a eta^b zeta^c with c>=1, b+c odd, a+b+c=d. The image I_d is the four-column
space (CF), with m=d-3 and d>=5. Set

    V'=direct sum_(d>=5) V_d,
    K_d=I_d^perp,  K=direct sum_(d>=5) K_d,  N=V'/K.

Thus d=L-4: generator degree 10 means stage 14; relation degree 12 means
stage 16. Projection away from z-free terms is understood in the image maps.

## 1. Result

For this canonical model:

1. K is generated over S in degrees at most **10** (stages at most **14**).
2. K admits a finite homogeneous S-presentation with generators in degrees
   at most 10 and defining relations in degrees at most **12** (stages at
   most **16**).
3. The same degree-10 generator bound holds after adjoining the lift eta zeta
   (the yz operator). No degree-12 relation bound over that larger ring is
   asserted here.
4. Consequently the exact sample computation in `runs/model_generators.txt`
   at (h,g,s,alpha)=(2,3,5,7) already certifies, for **all degrees of this
   frozen model**, the reported 14 minimal generators over S, or 12 over
   S[eta zeta], all at stages 9--12. It is sufficient that the check found
   no new generators at stages 13 and 14; stages 15--30 are additional
   checks, not the reason the all-stage conclusion follows.

Items 1--3 hold for every allowed frozen alpha, not only the sample. The
exact minimal counts 14 and 12 have only the stated sample evidence. To apply
these results to the actual PDE tower requires (CF) at all stages and the
separate assertion that these columns exhaust the relevant fibre.

## 2. The ambient module has a small free basis

Put b=xi^2+eta^2. Then

    b^2=r,  xi^2=(q-vb)/(g-v),  eta^2=(gb-q)/(g-v),
    g-v=4(h-s)!=0.

The ring k[xi,eta^2,w] is free of rank four over S with basis
`1,b,xi,xi b`. Indeed it is the iterated monic extension

    S[b]/(b^2-r), followed by
    adjoining xi with xi^2=(q-vb)/(g-v).

Conversely eliminating q and r identifies this presentation with
k[xi,eta^2,w], so it adds no spurious relation. In particular q,r,w are
algebraically independent.

Parity and c>=1 give

    V=zeta k[xi,eta^2,w] + eta zeta^2 k[xi,eta^2,w]

as a direct sum. Therefore V is free of rank eight over S, with basis

    zeta, xi zeta, b zeta, xi b zeta,
    eta zeta^2, xi eta zeta^2, b eta zeta^2, xi b eta zeta^2

of degrees `1,2,3,4,3,4,5,6` respectively.

Truncating at degree 5 gives a particularly simple finite presentation of V'.
For an ambient basis element of degree delta, its coefficient ideal is

| delta | coefficient ideal in S |
|---|---|
| 1 or 2 | (q^2,qw,w^2,r) |
| 3 or 4 | (q,w,r) |
| 5 or 6 | S |

Hence V' has homogeneous generators in degrees 5--8. The degree-7/8
generators r times degree-3/4 basis elements cannot be omitted merely
because q,w have degree 2. Pairwise least-common-multiple syzygies generate
the relations of each displayed monomial ideal. Their degrees, after adding
delta, are at most 10: the first ideal has pairwise lcm degree at most 8,
and the second at most 6. Thus a free presentation

    F_1 -> F_0 -> V' -> 0

can be chosen with F_0 generator degrees <=8 and F_1 degrees <=10.

## 3. The image quotient is free over k[q]

The operator Q=g d_xx+v d_yy preserves the canonical image. For m>=4 its
map I_m -> I_(m-2), in the ordered basis A,B,C,D, is triangular in the
z-exponent filtration. Its diagonal coefficients are

    (g-v)(m+2)(m+1),
    g(m+2)(m+1),
    (g-v)m(m+1),
    (g-v)m(m-1).

The first two follow directly from Q applied to R_(m+2) and x^(m+2).
The last two are the coefficients of the highest z^2 and z^3 terms of
C and D. All lower terms lie in the target image by the mixed-operator
identity in `structure.md:177`--182. The diagonal entries are nonzero
under g(g-v)!=0, so this map is an isomorphism.

Dualizing gives an isomorphism

    q:N_(d-2) -> N_d       for every d>=7.

Each N_d has dimension four for d>=5; there are no degrees below 5 in N.
It follows that q is injective on N and

    N is free over k[q], rank eight,

with four generators of degree 5 and four of degree 6. In particular
N/qN is supported exactly in degrees 5 and 6.

## 4. Generator bound

Because q is injective on N, K intersects qV' in qK. Reduction modulo q
therefore gives an exact sequence

    0 -> K/qK -> U:=V'/qV' -> N/qN -> 0.

Work over S/(q)=k[r,w]. The module U is generated in degrees 5--8 by
Section 2. Every generator of degrees 7 or 8 belongs to K/qK, since
N/qN has no such degree. For generators of degrees 5 or 6, their r and
w multiples belong to K/qK and have degrees at most 10. Add a basis of
the kernel in degrees 5 and 6. This generates all of K/qK: any remaining
expression consists of these degree-7/8 generators, positive-degree
multiples of the degree-5/6 generators, and a constant-coefficient kernel
in degree 5 or 6. Therefore K/qK is generated in degrees <=10.

Lift these generators to K. Homogeneous induction on degree proves they
generate K over S: after subtracting their lifts, a homogeneous element
lies in qK and can be divided by q, lowering its degree by 2. This proves
the degree-10 bound, without a numerical extrapolation.

## 5. A finite presentation recipe and relation bound

For e=5,6 choose a basis of the four-dimensional space N_e. By Section 3
the actions of w and r can be written, using the q identifications, as

    w=q A_e,  r=q^2 B_e

for constant 4 by 4 matrices A_e,B_e over k. Explicitly A_e is obtained
from w:N_e->N_(e+2) followed by the inverse q map, and B_e similarly from
r:N_e->N_(e+4) and the inverse q^2 map. These matrices are determined by
the canonical columns at degrees e,e+2,e+4, so degrees through 10 suffice.
They commute because w,r commute and q is injective.

Thus N has the concrete finite presentation, one block for e=5 and one
for e=6,

    (w I-q A_e) u_e=0,   (r I-q^2 B_e) u_e=0.                    (P)

There are no further relations after reduction to k[q]u_e: the generators
are k[q]-independent. The two commuting monic operators in (P) have the
usual exact two-step Koszul complex. For completeness, wI-qA_e is
injective by comparing the highest w power; its quotient is
k[q,r]^4, where rI-q^2B_e is injective by highest r power. These two facts
and commutativity prove exactness. Hence the relations of N have degrees
e+2 and e+4 (<=10), and their syzygies have degree e+6 (<=12).

To obtain a presentation of K, take the presentation F_1->F_0->V' of
Section 2 and the free cover G_0->N with the eight generators just chosen.
The surjection V'->N has a homogeneous lift F_0->G_0. Its degree-5/6
part is onto: it is simply a surjection V_5,V_6 onto N_5,N_6. Choose
eight corresponding degree-5/6 generators of F_0, and subtract their
homogeneous combinations from the remaining columns. Thus

    F_0=G_0 plus F'_0,

with the map to G_0 the projection. If L=ker(G_0->N), the inverse image
of K in F_0 is F'_0 plus L. The latter is generated by F'_0 (degrees
<=8) and the relations (P) (degrees <=10). Its defining relations have
degree <=12, by the Koszul description of L. Finally quotient by the
image of F_1 (degrees <=10) to pass to K. Homogeneous lifts of those
additional relations have the same degrees. This gives a presentation
of K with generator degrees <=10 and relation degrees <=12.

This is an explicit finite presentation **recipe** with proven bounds;
the numerical entries of A_e,B_e and the resulting minimal relation
matrices have not been printed here. No Python run was performed for
this argument.

Adding eta zeta only enlarges the operator ring, so the same degree-10
generator bound remains valid. The exact counts in the existing model
log measure K/(qK+rK+wK), or K/(qK+rK+wK+eta zeta K), respectively.
By the bound there can be no further generators beyond degree 10,
which supplies the missing all-stage justification for that sample.

## 6. On h=s the smaller mixed ring genuinely fails

On the PDE stratum assume h=s!=0 and g!=0. Then v=g,

    q=g(xi^2+eta^2),  r=q^2/g^2,

so the ring generated by q,r,w is only k[q,w]. Both independent
generators have degree 2. Every finitely generated graded module over
this ring has homogeneous dimensions growing at most linearly in d.
But the canonical K_d has dimension

    floor((d+1)/2)^2 - 4       for d>=5,

which grows quadratically. Consequently **K is not finitely generated
over k[q,r,w] on h=s**. This is a genuine failure of that operator ring,
not merely failure to invert a denominator in Section 2.

**Adjoining yz does not repair this failure.** Let pi_1 project a dual
polynomial onto its zeta^1 layer. Since every monomial of V has zeta
exponent at least one, multiplication by w=zeta^2 or eta zeta has zero
zeta^1 projection. On h=s, q and r act there as multiples of b and b^2,
where b=xi^2+eta^2. If K were finitely generated over
k[q,r,w,eta zeta], pi_1(K) would therefore be a finitely generated graded
k[b]-module. Its homogeneous dimensions would be bounded by the number
of generators.

But already K_d intersect {zeta times polynomials in xi,eta with eta
even} has dimension at least

    floor((d-1)/2)+1-4.

Indeed that ambient zeta^1 space has floor((d-1)/2)+1 monomials, and
annihilation of the four image columns imposes at most four linear
conditions. This subspace maps identically into pi_1(K_d), whose
dimension is consequently unbounded. Contradiction. Thus K is not
finitely generated over the larger mixed ring either.

Neither failure rules out other operators, a moving connection, or
finite nonlinear closure. Geometrically h=s makes the transverse flux
Hessian scalar, as shown in `plane_audit.md`; the mixed quadratic
operator becomes a multiple of the ordinary transverse Laplacian.

The subsequent final section of `allstage_work.md` strengthens this to failure
over the FULL preserving constant-coefficient operator algebra on h=s,hg!=0.
That argument closes the alternative-constant-operator question left by this
particular finite-ring proof; moving and degree-dependent closure remain open.
