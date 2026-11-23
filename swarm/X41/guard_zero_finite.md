Last updated 2026-11-22 21:35 by X41 (Codex), structural assistant

# All-parameter zero-offset exclusion on the four original guard lines

Evidence: exact rational necessary resultants, exact finite-algebra arithmetic at p=65521, and the finite-model proof below. Independent Singular replay has passed all four complete certificates, including source resultants, p-integrality, every cover/unit/Euclidean witness and the final original-source unit identity; see `guard_zero_finite_audit.md`. Formal referee grading remains separate. Their isolated modular output is labelled modular; the characteristic-zero conclusion uses every finiteness and unit hypothesis below.

For each r=-16,-8,2,8, no FULL original normalized stage-11 solution with all line-specific offsets zero exists at any h!=0,g=r*h. This does not exclude nonzero-offset solutions. The offsets are those of `guard_offsets.py`, and the ORIGINAL constant source rows and their exact necessary resultants are in `guard_zero_offsets_<line>.json.gz`. No generic-chart candidate coverage is substituted for these original rows.

## 1. The finite parameter and A covers

By the explicit zero-offset resultant, every possible parameter z=h^-2 annihilates the rational polynomial W recorded by `guard_explicit_container.py --stage zero`. Remove powers of z, take the monic squarefree part, and still call it W. The degrees are116,116,111,116 on r=-16,-8,2,8. Let O=Z_(65521). All coefficients of this monic W have denominators prime to65521, so

    S=O[z]/(W)

is finite free over O. The certificate also gives a unit witness for z on S/pS. That witness lifts to a unit in S: multiplication by z has finite O-cokernel with zero reduction, so Nakayama kills the cokernel. Thus the retained parameter cover is compatible with z!=0.

Let R0(A,z),R1(A,z) be the two necessary plane polynomials from the original B-resultants. All their rational coefficient denominators are p-units. The leading A-coefficient of R0 has an explicit inverse modulo W,p. It therefore lifts to a unit of S by the same finite-module argument. Consequently

    C_A=S[A]/(R0,R1)

is finite over O: one can make R0 monic over S before taking the quotient. The recorded Euclidean divisions, all with explicit unit inverses, prove

    C_A/p C_A = (F_p[z]/(W mod p))[A]/(A-A0)
                = F_p[z]/(W mod p).

This identity is over the entire finite parameter algebra. W need not be irreducible, and no residue-field factor is sampled or omitted.

## 2. The finite B cover and final quotient

Use the first nonzero ORIGINAL zero-offset row f0(A,B,z) as a B-cover polynomial. Its B-degree before reduction equals the degree after substitution A=A0 modulo p. Its leading B-coefficient evaluates to an explicitly invertible element of F_p[z]/W. Hence that coefficient lifts to a unit of C_A: its multiplication cokernel is a finite O-module with zero reduction. It follows that

    C_B=C_A[B]/(f0)

is finite over O.

The next original source row gives, by recorded unit Euclidean divisions, a monic linear B-gcd B-B0 over the entire finite parameter algebra. Substituting A0,B0 into every remaining source row gives polynomials e_i(z). The final trace repeatedly computes extended gcds

    W_(i+1)=s_i*W_i+t_i*e_i,

beginning with W_0=W mod p and ending at W_N=1. No nonunit residue is divided: when a source row reduces the surviving parameter algebra, the gcd is retained as a relation. On the three lines r=-16,-8,8 the surviving degree drops116 to56 to0; on r=2 it drops111 to54 to0. Thus the quotient of C_B by all the original zero-offset equations has zero reduction modulo p.

That quotient is finite over the local ring O. Nakayama therefore makes it zero over O, hence zero over Q. Every original characteristic-zero zero-offset solution was included by the exact W and necessary original equations, so there are none. No projective compactification is needed in this case because all background coordinates A,B have been made integral over the finite parameter algebra.

## 3. Replay and limits

Run `swarm/sw run X41 swarm/X41/guard_zero_finite.py --line <line> --prime 65521`. Files `runs/guard_zero_finite_<line>_p65521.json.gz` retain W over Q and mod p, every coefficient-unit Bezout witness, all Euclidean divisions with remainder normalizations, A0,B0, and every final parameter-gcd Bezout identity. Logs are the matching `.txt` files. Each run takes about0.1 seconds and36MB.

The first m16 diagnostic stopped correctly at a nonunit constant remainder of degree56. This was a required quotient of the parameter algebra, not a failed theorem. The completed driver retains that relation and intersects the remaining source residues instead of dividing the nonunit.
