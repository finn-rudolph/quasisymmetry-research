Last updated 2026-11-22 21:40 by X41 (Codex), moving-family assistant

# The Qc boundary has no generic actual offset incidence

Evidence: exact rational graph/norm identities, a complete modular finite
algebra replay, and the finite/proper argument below. Independent replay
of these new files is pending. This does not assert that every rank-drop
point lies on T or settle the other parameter boundaries.

Use the notation of `scaled_offset_T_pencil_proof.md`. In particular Qc
is the320-term parameter factor, not the scalar coefficient Q. The old
polynomial kernel direction is pi and the alternative direction is pi'.
Their U components are u,u'. On the original parameter chart with
q*Lambda!=0, A=R[beta]/(P) is finite free of rank3 over the parameter ring.

## Exact geometry of the chart curve

`scaled_offset_T_Qcurve.py` certifies that Qc is primitive as a polynomial
in z over Q[r], and its r=6 specialization is irreducible of the full
z-degree19. Degree attainment and Gauss's lemma therefore prove Qc
irreducible over Q[r,z]. It is coprime to the original parameter guards,
q,Lambda, and Rc. The last facts are also checked in the pencil certificate.

Let V be u with only its recorded parameter-unit factors removed. It is
quadratic in beta. Two exact pseudo-division steps with the cubic P give

    common*(C*beta+D) = v2²*P - (p3*v2*beta+w2)*V.

C has198 terms and D326. All terms, multipliers and hashes are in
`runs/scaled_offset_T_Qcurve.json.gz`. Both substitutions beta=-D/C into
P and V have numerators that are exact multiples of Qc. C and v2 are
coprime to Qc, and the finite-fibre audit below also makes common a unit.
Consequently, generically on Qc, the distinguished u=0 part of the
cubic cover has the graph beta=-D/C. It is finite of rank19 over Q(r).

The alternative cross product is a recorded polynomial common factor
times pi'. The resultant of that common factor with P is coprime to Qc,
as is Norm(u'). Thus pi' supplies a nonzero kernel direction and an
actual rank-two minor generically on Qc. The rank-one case is not being
inferred away from a formal primitive cross product: the common factor
and the original two-row minor are audited as units below.

## Why old-u-unit sheets cannot carry a generic incidence

Let R=Q[r,z]_(Qc), a discrete valuation ring, and complete it if necessary
to lift idempotents. Lambda and all parameter chart factors are units.
The finite free cubic algebra splits into the factors on which u is a
unit modulo the maximal ideal and those on which u is nilpotent modulo
it. This decomposition does not require P to be separable.

The exact norm identities show val_Qc Norm(u)=1 and Norm(u') is a unit.
Set a=u/u'. The proportionality identities imply pi=a*pi' in A. On the
u-nilpotent block, Norm(a) has valuation1; its norm on the other block
is a unit. For either scalar eliminant S_i=Q³G_i(-L/Q), homogeneity in
the offset direction gives S_i(pi)=a^6*S_i(pi'). Hence the norm from
the u-nilpotent block of S_i has valuation at least6.

Suppose a generic actual solution over Qc lies on the u-unit block and
is represented by the old direction. It makes S_i vanish at a geometric
point of that block's residue algebra, for i=4,7. Multiplication by S_i
is then noninvertible on the residue algebra, so the determinant of that
block's multiplication matrix has valuation at least1. Combining the
blocks gives val_Qc Res(P,S_i)>=7 for both i.

This contradicts the exact global valuation information. The preceding
pencil proof gives Qc^6 as a global divisor of both determinants. If
Qc^7 divided both globally, its r=6 specialization would divide both
exact pencil determinants. Their gcd has Qc(r=6,z) to exactly the sixth
power, with all other factors coprime to it. Thus the minimum of the two
global Qc valuations is exactly6. This is a certified global lower bound
and a specialization upper bound, not a guess from numerical valuations.

Therefore a generic actual incidence on Qc cannot occur on the old-u-unit
part of this chart. On generic Qc the original linear matrix has rank2
by the alternative minor, so every nonzero offset is represented by pi'
and, when u is a unit, also by pi. The only remaining generic case is
the distinguished u=0 graph treated next. Nongeneric rank-one points
on Qc belong to a finite parameter subset and remain to be located.

## A finite model for the distinguished graph

Take p=65521 and the two-dimensional local ring

    O = Z[r]_(p,r-6).

All rational input denominators are p-units, with an explicit audit count
in `runs/scaled_offset_T_Qcurve_fibre_r6_p65521.json.gz`. The z-leading
coefficient of Qc specializes to a nonzero element at(p,r)=(65521,6),
so it is a unit in O. Normalize Qc to be monic and form

    C0 = O[z]/(Qc_monic).

This is finite free of rank19 over O. The entire closed fibre is the
algebra K=F_p[z]/(Qc(6,z)_monic); no irreducibility or rational-root
assumption is used in the modular arithmetic.

Stored polynomial Bezout identities in K certify units for every
original parameter guard, q, Lambda, C, v2, and common. Each is therefore
a unit in C0: its multiplication cokernel is finite over the local ring
O, and its closed fibre is zero, so Nakayama applies. Set beta=-D/C,
A=-C_T/(16q), and B=beta/q² inside C0. Here C_T is the constant term of
T=16q*A+C_T, distinct from the graph coefficient C. The exact rational
identities above ensure P=V=0 in this model and cover every generic
distinguished-graph point.

The alternative direction and all fourteen linear matrix rows are
evaluated in K directly from their rational sources. Every pairing is
zero. The determinant of the V,W columns of rows row_2,row_23 is a unit
and equals the recorded cross-product common factor times pi'_U.
Separate unit witnesses are retained for all three quantities. They
lift to C0, so the original two linear equations force the kernel to be
the line delta*pi'. All the other linear equations annihilate this line
by the exact P-multiple identities. No generic rank-one possibility is
lost in this finite model.

## Original scalar equations and properness

The replay substitutes A,B and delta*pi' into the ORIGINAL shifted rows
0,4,7 of `runs/scaled_offsets_full.json.gz`. Their source hashes, labels,
degrees and resulting coefficient arrays are retained. Row0 has a zero
constant term; nonzero offsets therefore satisfy row0/delta. This
polynomial is linear in delta and its leading coefficient is a unit in
K, with a Bezout witness. Rows4 and7 have degree3.

Exact Euclidean arithmetic over K shows that row0/delta and row4 have
gcd1. Row7 is also evaluated and retained. Every leading-coefficient
inverse, quotient, and remainder normalization has a stored witness;
the calculation treats all19 roots, including possible nonreduced or
extension-field components. Thus the affine closed fibre is empty.

Individually homogenize row0/delta to degree1 and rows4,7 to degree3 in
P^1_delta over C0. The unit linear-leading coefficient excludes the point
at infinity. Hence the resulting closed projective scheme has an empty
entire closed fibre. It is proper over O because C0 is finite over O.
The image of a proper map is closed, and every nonempty closed subset
of the spectrum of a local ring contains its closed point. Its image is
therefore empty. In particular there is no generic Q(r) point over the
irreducible Qc graph in characteristic zero.

This is a finite/proper specialization proof, not inference from an
arbitrary fixed-parameter modular unit ideal. It uses a finite model
defined before specialization, verifies all its required units, and
excludes the projective scalar boundary.

## Consequence and remaining work

Both the old-u-unit sheets and the distinguished graph have no generic
actual incidence over Qc. Since Qc is irreducible and the incidence has
finite type, its remaining parameter image on Qc is a finite subset.
The excluded graph-denominator, chart, and rank-one intersections are
also finite because their defining polynomials are coprime to Qc.
This proves finiteness on the Qc boundary of the T branch; it does not
yet locate that finite subset or assert it is empty.

Together with the pencil proof and its root-specific treatment of Rc,
the T-family parameter projection is finite away from Lambda=0 and the
original parameter guards, provided the nonzero offsets are on the
rank-two T-kernel branch. The q=T=0 case is already confined to three
scaled parameter pairs by the exact cubic recorded earlier. The full
rank-drop implication T=0, rank-one loci off this curve, Lambda=0, and
the original guard lines remain separate tasks.

Reproduction: `scaled_offset_T_Qcurve.py` and
`scaled_offset_T_Qcurve_fibre.py`, both through `swarm/sw run X41`.
The exact graph calculation used0.42s/38MB and the complete finite-fibre
calculation0.53s/43MB. Neither computation used a Groebner basis or a
timeout-derived mathematical conclusion.
