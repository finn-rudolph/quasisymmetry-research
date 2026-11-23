Last updated 2026-11-22 20:27 by X41 (Codex), structural assistant

# Characteristic-zero exclusion of the remaining h=0 factor

Evidence: exact rational identities, exact modular certificates, and the properness proof below, independently replayed by the lane's independent assistant. `check_hzero_fibre47.py` and its saved outputs verify the finite cover, all 28 unit witnesses, nine Euclidean traces, all six minors, the offset direction, original rows 0 through 4, and the projective infinity check. The conclusion is not inferred from an arbitrary affine unit ideal modulo a prime.

## 1. Statement and exact inputs

The full normalized ORIGINAL stage-11 h=0,g!=0 incidence is empty over an algebraic closure of Q. The certificate chain described below has passed independent arithmetic replay and a check of the properness argument; a formal referee grade remains separate.

`hzero_full_container.md` and `hzero_coverage.md` reduce any possible original point to the rank-drop locus of four linear offset equations. Its parameter projection satisfies W69(z)=W22(z)*W47(z)=0, where z=g^-2. The entire W22 branch is excluded by the rational finite-algebra certificate in Section 6 of `hzero_full_container.md`. This document excludes W47.

On that branch every point satisfies the exact necessary equations

    W47(z)=0, P(z,A)=R(z,A)=0, d_0=...=d_5=0,

where A=a2/g^3, B=a3/g^5. The polynomials P,R are the factors with 173 and85 terms in `runs/hzero_rank_container.json.gz`; R has A degree12. The d_i are the primitive maximal minors in `runs/hzero_rank_elim.json.gz`. Their order is (01,02,03,12,13,23) for the four-row matrix L. The first is d_0=d_01.

## 2. A finite integral model

Take p=65521 and O=Z_(p). Every rational coefficient used in the following model has denominator prime to p, as checked in the saved modular replay and finite-cover audit. W47 is monic of degree47 and its constant term is a p-unit. Therefore

    C0=O[z]/(W47)

is finite free of rank47, and z is a unit in C0.

The exact leading A coefficient of R is

    26388279066624*(4-z).

Its reduction is a unit in C0/pC0: the saved polynomial Bezout identity against W47 proves this. Since C0 is a finite O-module, Nakayama applied to the cokernel of multiplication by this coefficient proves it is already a unit in C0. Normalize R by that unit. Then

    C1=C0[A]/(R_monic)

is finite free of rank12 over C0.

The exact leading B coefficient of d_0 is

    (3456/97)*z^3,

and its B degree is3. This coefficient is a unit in C1 because 3456 and97 are p-units and z is a unit. The independent norm calculation `Res_A(R,lc_B(d_0))`, with its modular Bezout witness, confirms the same unit statement. Thus

    C2=C1[B]/((d_0)_monic)

is finite free of rank1692 over O. Finally let C be its quotient by P and all the other d_i. This quotient remains finite over O and carries every characteristic-zero point of the necessary W47 rank-drop equations. No A- or B-leading-coefficient locus has been discarded.

All six primitive minor normalizations are replayed exactly as

    det(L_i,L_j)=q_ij*z^k_ij*d_ij,

with q_ij nonzero rational p-units. Thus all actual minors of L vanish in C. Their normalization factors and denominator checks are retained in `runs/hzero_rank_finite_cover.json.gz`.

## 3. The complete special fibre and the offset line

Put K=F_p[z]/(W47 mod p). The modular replay treats the entire degree47 algebra at once. It never assumes that W47 is irreducible modulo p. Every coefficient inverse has a Bezout witness against W47. Exact Euclidean traces show

    (P,R)=(A-A0) in K[A],
    (d_0(A0,B),...,d_5(A0,B))=(B-B0) in K[B].

These are equalities of ideals, because each Euclidean division has a unit leading coefficient and the stored trace includes every remainder normalization. Consequently C/pC is exactly K, with coordinates A=A0,B=B0. The arithmetic covers every geometric special-fibre point, including all factors of W47 modulo p.

The matrix entry L_00 evaluated at A0,B0 is a unit in K, with a stored Bezout witness. Its class in C is therefore a unit: C/(L_00) is finite over the local ring O and has zero reduction, so Nakayama makes this quotient zero. Because all maximal minors vanish, the kernel of L over C is the free line

    (U,V)=delta*(-L_01/L_00,1).

Here u=g^2*U and v=g^2*V are the original two offsets. The unit entry excludes the rank-zero case on the entire model. Every characteristic-zero original solution over this branch must take this form, with no restriction on delta.

## 4. Proper compactification of the original scalar equations

Substitute this offset direction into the ORIGINAL shifted rows, using the exact weight relation

    row_original = g^weight * row_weighted(z,A,B,U,V).

All retained original coefficients are p-integral. Their zero-based source indices are0,1,2,3,4 in `runs/hzero_offsets.json.gz`. Their original offset degrees are respectively2,2,1,2,3. Individually homogenize each resulting polynomial in delta to that degree, with a new projective coordinate. This defines a closed subscheme Z of Spec(C) times P^1_O. Any characteristic-zero affine solution of these original rows gives a point of Z, so excluding Z suffices.

The modular replay checks the affine chart of Z: the specialized original rows0,1,3,4 have gcd one in K[delta]. Row2 is identically zero and is retained without inference. All Euclidean coefficient inverses and remainder scalings are stored. Hence the affine chart has no geometric point, even over extension fields of F_p.

The other projective point is also excluded. Row0 retains its full degree2 after specialization, and its delta^2 coefficient is a unit in K. A separate saved Bezout identity verifies this unit. Its individual degree-two homogenization therefore cannot vanish at [delta:projective_coordinate]=[1:0]. This check is essential: affine modular emptiness alone would not suffice.

Thus the entire geometric special fibre of Z is empty. The scheme Spec(C) is finite, hence proper, over O; its product with P^1 and the closed subscheme Z are proper over O. The image of Z in Spec(O) is closed. If a characteristic-zero point existed, this image would contain the generic point and therefore also the closed point, contradicting the empty special fibre. Hence Z is empty and there is no characteristic-zero original normalized solution on W47.

Combining this with the W22 exclusion and the offset-zero coverage theorem proves the stated full h=0,g!=0 emptiness. It does not address g=0, h!=0, or arbitrary homogeneous kernels with s0=0. The normalization s0=1 is part of the statement.

## 5. Reproduction and audit boundaries

Run through `swarm/sw run X41`:

    swarm/X41/hzero_rank_fibres.py --branch 47 --monic --prime 65521
    swarm/X41/hzero_rank_finite_cover.py

The first produces `runs/hzero_rank_fibre47_monic_p65521.json.gz` in about0.26 seconds and37 MB. It remains labelled MODULAR ONLY in isolation; its characteristic-zero force comes from the finite model and properness argument above. The second produces `runs/hzero_rank_finite_cover.json.gz` in about0.04 seconds. It checks the leading coefficients, norm, rational minor-normalization units, denominator conditions, and projective infinity coefficient.

The special-fibre traces store ascending z coefficient arrays. For each Euclidean step, reconstruct the unscaled remainder as dividend minus quotient times divisor, then multiply by the stored `remainder_scales` entry. All these scalars are units with saved Bezout identities. The final scale makes the gcd monic. Every input-to-special-fibre substitution must be replayed against the rational source files, rather than trusting a stored empty status.

The earlier nonmonic rational W47 Euclidean run was a separate, much slower calculation and is not an input to this proof. After this properness chain passed independent replay, the structural assistant explicitly interrupted its own redundant run (session 85658, exit130) at 2026-11-22 20:27. It had reached A-Euclid degrees9/8 after558.6 seconds and116 MB. The stop reason was mathematical redundancy after a verified proof, not a resource-limit conclusion. No rational A-gcd result is claimed from that interrupted run.
