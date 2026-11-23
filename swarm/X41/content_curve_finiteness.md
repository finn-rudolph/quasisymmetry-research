Last updated 2026-11-22 22:16 by X41 (Codex)

# Full normalized stage-11 projection on the two module-content curves

Evidence: exact monic-cover and unit certificates, independently replayed;
`content_curve_audit.md` records all source/minor, normalization, degree27,
whole finite-algebra unit and closed-fibre ideal checks. The full T-branch
theorem used below is independently checked in `T_finiteness_audit.md`.

On the original parameter guard, the FULL normalized Gamma11 projection is
finite on each of the curves r=3 and 7r+z-24=0. Here r=g/h,z=h^-2. No actual
point list or emptiness on these curves is asserted. The conclusion concerns
all original solutions, including rank-one offset charts.

## 1. A necessary finite background algebra

Write M for the fourteen-by-three matrix of exact linear consequences of the
original shifted stage-11 equations. Its maximal minors vanish at every
nonzero-offset solution. The original parameter units and every row operation
are audited in `scaled_cubic_module_audit.md`. All zero-offset solutions lie in
the already finite constructed four-core family.

For r=3 set t=z,t0=1. For 7r+z-24=0 set t=r,z=24-7t,t0=6. Put

    O=Z[t]_(65521,t-t0),  k=F_65521,  Q(O)=Q(t).

All original guards are units at these closed points. Let I be the ideal of
ALL maximal minors in O[A,B], and D=O[A,B]/I. The short determinant K and
selected reduced minors f_j in `exceptional_rank_curve_<curve>.json.gz` belong
to I: they are original minors minus polynomial multiples of K, divided only
by recorded original parameter units. `curve_cover_leading.py` audits that
every such normalization is a unit over O, including the short K normalization.
This last audit is essential; a rational scalar divisible by65521 could not
silently be inverted in this argument.

Let R(A,t)=Res_B(K,f_0), retained implicitly as its six-by-six Sylvester
determinant. It belongs to I, because the resultant is an exact polynomial
combination of its two sources. No full expansion of R is needed. Integer
assignment weights bound its A-degree by27. The exact closed-fibre resultant
has degree27 at both chosen closed points. Thus its degree is27 over O and
its A-leading coefficient is a unit of O. The stored leading-matrix determinant
also verifies that coefficient directly. Therefore

    C_A=O[A]/(R made monic)

is finite free of rank27.

Let L_j(A,t) be the TRUE leading B-coefficient of each selected source polynomial,
with its B-degree taken before specialization. Exact extended-gcd identities
show that the images of the L_j generate the unit ideal in C_A/m C_A. On r=3,
K alone suffices. On the second curve K alone has a degree-one common factor
with the closed R; the joint leading-coefficient certificate removes it.
No point of that factor is discarded.

The quotient C_A/(L_j) is finite over the local ring O and has zero closed
fibre, so Nakayama makes it zero. Choose coefficients b_j in C_A with
sum b_j L_j=1. If d=max deg_B(f_j), then

    sum_j b_j B^(d-deg_B(f_j)) f_j

is monic of degree d in B and belongs to the induced ideal I. It follows that
D is finite over O. This is an integrality statement established BEFORE any
closed-fibre dimension inference. It prevents backgrounds from escaping to
infinity under the specialization.

## 2. The full closed fibre and the cubic quotient

The all-minor closed inputs have144 nonzero rows at(r,z)=(3,1), and260 at
(6,-18), with all364 triples retained or identified as zero. The returned
closed ideals have a monic linear A graph and a cubic B equation, with length3
at65521 and65519. Files `scaled_offset_rank_probe_r3z1.*` and
`scaled_offset_rank_probe_r6z-18.*` are the discovery records. For the proof,
the length3 at65521 requires exact source reduction, reverse membership of
the two graph equations, and the Buchberger check. All those certificates
passed at BOTH primes on BOTH curves, with the two inclusion matrices saved
and replayed: `runs/check_content_closed_<curve>_p<prime>.json`. Merely trusting
the solver output would not suffice.

The exact T-branch construction provides

    A=-C_T/(16q),  B=beta/q^2,  P(beta,r,z)=0,

with q=2r-3z+6 and cubic P. Its leading coefficient, q and16q are units at
both closed points. Therefore the restricted monic cubic defines a finite
free O-algebra C of rank3. The exact identities M*pi=P*Q specialize to both
curves. `curve_T_quotient.json` gives extended-gcd witnesses that the three
coordinates of pi generate the unit ideal on the ENTIRE closed cubic algebra.
Nakayama lifts this unit-ideal statement to C. For every three-row submatrix
N of M, adj(N)N*pi=det(N)*pi=0. Since the coordinates of pi generate1,
det(N)=0 in C. Thus the source maps give a surjection D -> C; it is surjective
because beta=q^2 B and q is a unit.

Since D is finite over O and its closed fibre has dimension3, Nakayama gives
a surjection O^3 -> D. Composing with D -> C gives a surjection between free
rank3 modules, hence an isomorphism over the local ring O. The first map and
D -> C must therefore also be isomorphisms. In particular, over Q(t), the
FULL maximal-minor algebra is exactly the rank3 T-cubic algebra. This argument
does not assume irreducibility or reducedness of P.

## 3. Consequence for the original incidence

Every generic full nonzero-offset incidence on either parameter curve must
therefore lie on T. The full T-branch has finite parameter projection by
`scaled_offset_T_finiteness.md`, so its generic fibre over either curve is
empty. The zero-offset four-core projection is also already finite. Hence
the entire original normalized incidence has empty geometric generic fibre
over each curve.

The incidence is of finite type. Clearing the denominators in a generic-fibre
unit certificate, or equivalently constructibility of the projection, shows
that its remaining image is contained in a proper closed subset of the
parameter curve. Such a subset is finite. The original guard intersections
are separate finite parameter subsets (and are excluded by the independent
original-line analyses); z=0 has no finite nonzero h lift. Each retained
(r,z) has only two lifts h=+/-1/sqrt(z),g=r*h. Thus the original(h,g) projection
on each content curve is finite, as claimed.

## Evidence files and remaining gates

`exceptional_rank_curves.py` prepares the exact source matrix/minor identities.
`curve_cover_leading.py` verifies the implicit determinant degree and leading
coefficient, all normalization units, and the full finite-algebra leading-unit
Bezout traces. Each completed leading certificate takes less than0.2s/38MB.
`curve_T_quotient.py` verifies the cubic and direction-unit closed controls.
The source hash chains are in their JSON artifacts. The earlier full-resultant
allocation interruption is preserved in its log and is not a mathematical
result; this leading-only argument supplies the needed finiteness certificate.

Independent source/degree/unit replay, exact closed-fibre reverse membership,
and the full T-boundary audit have all passed. The actual short-K minor
membership was explicitly checked: the ratio to the rows0,1,5 minor is an
O-unit, with closed values -7986/73 and -14112/73. Actual exceptional parameter
locations on these two curves remain open.
