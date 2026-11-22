Last updated 2026-11-22 17:16 by X41 (Codex)

# Motion and monodromy of the conditional nine-sheet family

Evidence: exact arithmetic and the written argument below, awaiting referee
review. This concerns the constructed cubic/quartic family F=G=0. It does not
prove that this family exhausts full Sigma10 on every background or parameter.
The exact nonic P and the graph identity are in quadratic_elimination.json and
graph_stage11.json under runs/. All original reconstruction guards remain.

## 1. Exact arithmetic inputs

nonic_motion.py specializes the stored nonic, checks degree9, squarefreeness and
gcd(P,U)=1, and computes real-root counts by rational Sturm sequences. At (1,6),
P is irreducible over Q. Its squarefree reductions have factor degrees

    p=65521: 1,1,1,1,2,3;
    p=65519: 2,2,5.

The modular factors are multiplied back to the original polynomial. A second
implementation (SymPy with Python ground arithmetic) independently checks these
factor degrees, irreducibility over Q and the selected Sturm counts below. All
calculations are degree9 univariate arithmetic, not another parameter Groebner
run. The first independent invocation exposed a SymPy/FLINT ordering bug; the
script now explicitly selects the independent Python backend before importing
SymPy, and the completed log is the evidence file.

| h | g | real constructed resonances | g(g-4h)>0 |
|---|---|---|---|
| 1 | 5 | 3 | yes |
| 1 | 6 | 1 | yes |
| 1 | 3 | 7 | no |
| 2 | 3 | 5 | no |

The remaining fourteen exact counts are in runs/nonic_motion.json. At every
listed pair the graph guard is nonzero, so real nonic roots correspond exactly
to real points of the conditional family: Y=-V/U and all other coordinates are
rational functions with real coefficients. These counts do not include any
possible additional components of full Sigma10 outside the candidate formulas.

## 2. The fixed (1,6) Galois group is S9

Irreducibility makes its Galois group G transitive on nine roots. The two good,
squarefree reductions give elements of cycle types (2)(3) and (5)(2)(2), by the
factorization/Frobenius theorem. The cube of the former is a transposition; the
square of the latter is a 5-cycle.

If G were imprimitive, a nontrivial block system on nine letters would have
three blocks of size three. The block action embeds G in S3 wr S3, a group of
order 6^4, which is not divisible by 5. This contradicts the 5-cycle. Hence G
is primitive.

A primitive permutation group containing a transposition is the full symmetric
group. Here is the short proof needed in this case. Form a graph on the nine
letters whose edges are the transpositions conjugate in G to the given one.
G permutes the connected components, so they form a block system. There is an
edge, and primitivity makes the graph connected. Edge transpositions of a
connected graph generate S9, and all are in G. Thus G=S9.

## 3. Generic arithmetic and geometric monodromy are S9

Normalize P to be monic on 2h-g!=0 and invert its nonzero discriminant. At (1,6)
the leading coefficient and discriminant are nonzero. The splitting algebra on
this open parameter base is finite etale. The decomposition group at this
specialization realizes the specialized Galois action inside the generic action
(equivalently, use the unramified specialization theorem). Since the former is
already S9 and the latter acts on nine letters, the generic arithmetic Galois
group over Q(h,g) is S9. In particular P is irreducible over Q(h,g).

It is important to distinguish this from geometric monodromy. We establish the
latter separately, rather than inferring it from the arithmetic specialization.
For a real degree9 squarefree polynomial the sign of its discriminant is
(-1)^((9-r)/2), where r is the number of real roots. Consequently the exact
counts at (1,5) and (1,6) give opposite discriminant signs, negative and positive.
The independent arithmetic checker verifies these signs directly as well.

The discriminant therefore cannot be a square in C(h,g). Indeed, if a real
rational function D were q^2 with q in C(h,g), complex conjugation would give
conjugate(q)=q or -q. Thus q would be real or purely imaginary as a rational
function. Its square would have a fixed sign at every real point where D is
nonzero and defined. At such a point q is also regular and nonzero, because
q^2 is a unit in the normal local ring. This contradicts the opposite signs.

The geometric Galois group over C(h,g) is a normal subgroup of the arithmetic
S9. The nonsquare discriminant says it contains an odd permutation. The only
normal subgroup of S9 with an odd element is S9 itself (use simplicity of A9,
or the standard normal-subgroup classification for Sn, n>=5). Thus geometric
monodromy is S9 as well. The nine constructed backgrounds belong to a connected
cover, and every permutation of the nine sheets occurs by analytic continuation
on the complex parameter complement of its branch and chart loci.

## 4. Consequences and limits

Off the nonic discriminant and graph guard, the nine roots and all reconstructed
background coordinates vary locally analytically with h,g. Their global
permutation group is S9, so there is no rational global labeling into smaller
families. The counts 3 at (1,5) and 1 at (1,6) show real collisions occur somewhere
along that parameter interval. The conditional family is finite flat there by
parameter_structure.md, so the change cannot be attributed to escape to infinity
in (a2,a3). This does not locate the collision or prove it is the only one.

E41 is a primitive-coordinate chart factor; it is not asserted to be the true
branch divisor. The nonic discriminant is an explicit resultant expression
Disc_X(P), whose full two-parameter expansion has not been computed here.
No assertion about finiteness or location of Gamma11 follows from monodromy
alone. Full Sigma10 completeness and the original guard lines remain separate.
