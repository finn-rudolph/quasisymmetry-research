Last updated 2026-11-22 15:58 by X41 (Codex)

# Nine exact resonances and local rigidity at (h0,g0)=(1,6)

Evidence: exact arithmetic and the written arguments below, unrefereed. The quadratic calculation uses two independently implemented exporters at two primes. This file does not assert a referee-accepted result. Statements concern finite-stage line jets, with the parameters h0=1 and g0=6 fixed throughout.

## 1. Definitions and exact input

Let F10(a,x) be the cumulative stage-10 condition vector in M31's adapted coordinates, after fixing (h0,g0)=(1,6), with

    a=(a2,...,a7),
    x=(s0,s1,...,s6,nr2,...,nr7,ni2,...,ni7).

Thus x has 19 coordinates, F10 has 55 raw exported conditions, and F10(a,0)=0 identically. Put

    J10(a)=D_x F10(a,0),
    F10(a,x)=J10(a)x+Q_a(x,x)+terms of normal degree at least three.

Q denotes the homogeneous quadratic term, with no additional factor of two. Normalized resonance means J10(a)v=0 with v_s0=1.

The exact monic degree-nine polynomial P(T) and polynomial coordinate maps A2(T),...,A5(T), A6(T)=T and v(T) are specified by `runs/shape_1_6.json`, with SHA256

    fe828e988ced1b31a0e103dcab53b5a0bb56b6dd917fba1fd603918fce67df10.

The JSON key `polynomial` lists the coefficients of P in ascending powers; `variables` supplies the background and low normal maps, and `normal` supplies the reconstructed normal maps. All are rational polynomials reduced modulo P. The entries for stage-11 top normal coordinates are ignored when forming the 19-column stage-10 vector. This specification avoids rounding any algebraic coefficient.

The checker `shape_check.py` establishes, by direct arithmetic in Q[T]/(P), that:

- P is squarefree and irreducible over Q, of degree nine;
- the proposed normalized vector has v_s0=1;
- all 55 rows of the ORIGINAL saved J10 vanish on v(T) modulo P, with a7=0;
- exact Sturm counting gives precisely one real root of P.

The real T=a6 root lies in the exact interval

    5458216592/987 < T < 6824153267/1234,

approximately (5530107.995947315, 5530107.995948136). Its large coordinate does not affect exactness or constitute a numerical search.

These are nine CONSTRUCTED resonant backgrounds. Neither the solver's shape output nor this construction is used to claim that they exhaust every resonance over (1,6).

## 2. Exact free a7-coordinate

The full raw column identity of M64's dictionary at stage L, with n=L-3, is

    n s0 partial_(s_(n-1)) F
      = 2 h0 partial_(a_n) F + s0 partial_(ni_n) F.

The newest coordinates occur linearly with parameter-only coefficients. Earlier stages omit them. Consequently, on h0!=0, the change

    Z_s=s_(n-1)+n s0 a_n/(2h0),
    Z_i=ni_n-s0 a_n/(2h0)

gives the polynomial identity

    F(other,a_n,s_(n-1),ni_n)=F(other,0,Z_s,Z_i).

This is an isomorphism of the full finite-stage schemes, fixing lower coordinates and s0, and exhibiting a product with the free a_n-line. See `structural_analysis.md` Section 7 for the coefficient proof and source scope. It uses the full polynomial identity, not its specialization on the symmetric family.

At stage 10, n=7 and h0=1. Thus each constructed point (A2(T),...,A6(T)) yields a full resonant line with arbitrary a7. In the normalized vector, transport from a7=0 is

    v_s6(a7)=v_s6(0)-7 a7/2,
    v_ni7(a7)=v_ni7(0)+a7/2,

and every other normal component is unchanged. The signs follow by keeping Z_s and Z_i fixed. Intrinsic obstruction loci are transported by this same isomorphism, so they cannot acquire isolated exceptional a7 values.

## 3. Exact ranks at all nine algebraic backgrounds

At a7=0 form the matrices over A_Q=Q[T]/(P)

    M0=J10,
    M1=[J10 | (D_a2 J10)v | ... | (D_a7 J10)v],
    M2=[M1 | Q(v,v)].

The computation `algebra_quadratic.py` evaluates these matrices in EVERY residue-field factor of P at each of two primes. It builds the conditions both with qexp and with M50's independent Cartesian exporter e50. The latter uses its line variable t for s0; the normal and background columns are aligned explicitly by name.

| prime | degrees of every factor of P modulo p | ranks (M0,M1,M2), both exporters |
|---|---|---|
| 65521 | 1,1,1,1,2,3 | 18,23,24 on every factor |
| 65519 | 5,2,2 | 18,23,24 on every factor |

The union of the two exporters' M2 row spaces has rank 24 on every factor. The calculation checks that P stays degree nine and squarefree, and that every rational denominator in P, all coordinate maps, all normal maps and the qexp coefficients used in these matrices is a p-unit. The output JSON files record the factors and selected nonzero minors, not just reported ranks:

- `runs/algebra_quadratic_p65521.json`, with corresponding `.txt` log;
- `runs/algebra_quadratic_p65519.json`, with corresponding `.txt` log.

### Why these modular ranks imply characteristic-zero ranks

For either good prime let R=Z_(p), and A=R[T]/(P). Since P is monic, A is a finite free R-module. Let I be the ideal in A of the r-minors of one of the matrices. Rank at least r on EVERY residue-field factor means I+pA=A. Thus N=A/I is a finite R-module with N=pN. Nakayama's lemma gives N=0. The minors therefore generate the unit ideal already in A and remain so at every characteristic-zero root of P.

This proves the modular LOWER bounds over Q. The upper bounds are exact structural ones: J10 has the nonzero normalized kernel vector v, so its rank is at most 18. Differentiating the exact a7 product transport gives

    (D_a7 J10)v=-J10 D_a7 v,

so this derivative column lies in im J10. The other five derivative columns add at most five, giving rank M1<=23. The last single column adds at most one, giving rank M2<=24. Hence at every one of the nine algebraic roots,

    rank J10=18,   rank M1=23,   rank M2=24.                         (R)

In particular the kernel is exactly the normalized line and

    Q(v,v) not in im J10 + span{(D_ai J10)v : i=2,...,7}.           (Q)

This argument covers all roots of the known finite algebra; it is not random sampling. Monicity and p-unit denominators prevent a characteristic-zero root from escaping the modular model. For comparison, pT-1 has a characteristic-zero root but reduces to a unit ideal; that nonfinite situation is excluded here. A full statement and certificate discussion are in `structural_analysis.md` Section 8.

## 4. Local theorem at stage 10

**Theorem.** Fix (h0,g0)=(1,6). Let T be any root of the exact P above, let (a2,...,a6)=(A2(T),...,A6(T)), and let a7 be any complex number. Near the corresponding symmetric point x=0, the SET of solutions of the cumulative stage-10 equations is precisely x=0. There is no analytic, algebraic/Puiseux, or formal nonsymmetric branch through this point. The corresponding statement holds over R on the one real resonant line. The local scheme may be nonreduced.

### Proof of local resonance smoothness without a global completeness claim

It is enough first to work at a7=0. By (R), J10 has rank 18 and its kernel is generated by v with v_s0=1. Therefore the restriction of J10 to s0=0 is injective. Select an invertible 18-by-18 block on the other normal coordinates. In the equations J10(a)xi=0 with xi_s0=1, solve the corresponding 18 rows for the remaining components of xi as analytic functions of a. Let R(a) be the remaining compatibility vector.

Its derivative has rank

    rank[J10 | D_a J10 v]-rank J10=23-18=5.

The a7 derivative contributes no new rank, so five components can be chosen with an invertible derivative in (a2,...,a6). Their common zero scheme is a smooth one-dimensional graph over a7. The exact product construction supplies, for every nearby a7, a solution with the same fixed values (A2(T),...,A6(T)). Uniqueness in the implicit function theorem identifies that graph with this line. Every other component of R vanishes identically on the line. Therefore the FULL local resonance scheme is this smooth reduced line, of codimension five. This uses the constructed line and the rank calculation only; it does not assume that the nine lines exhaust resonances elsewhere.

### Proof that the quadratic class excludes every branch

Write t=s0 and denote the other normal variables by z. The same invertible block, now in the nonlinear F10 equations, solves 18 equations as

    z=t eta(a,t).

Every nearby solution must have this form. If t=0, this already gives z=0. To exclude a solution or integral formal arc with t nonzero, divide the remaining equations by t to obtain an analytic compatibility system G(a,t), with G(a,0)=R(a). The divided equations are only necessary on this putative nonsymmetric branch; symmetric points off the resonance locus need not satisfy them. Solve five independent components for (a2,...,a6), leaving a7 and t free. The remaining residual H(a7,t) vanishes identically for t=0 because the resonance scheme is exactly the line just established. Hence H=t K.

At the base point, the class of K(a7,0) is Q(v,v) modulo im J10 and the five background derivative directions. It is nonzero by (Q), so at least one component of K is a unit in the local analytic or formal ring. Therefore H=0 forces t=0, and the first implicit solution then gives z=0.

This rules out tangential motion on scales such as sqrt(t) as well: the whole resonance line has been eliminated before division, so a nonzero component of K cannot be cancelled by such motion. Section 1 of `structural_analysis.md` gives the full general argument, including a counterexample showing why smoothness of the resonance SUPPORT alone would not suffice. Finally the exact free-coordinate isomorphism transports the conclusion to arbitrary a7. QED, unrefereed.

## 5. Stage 11: the new level-seven rows remove all these resonances at first order

On the same nine constructed lower backgrounds, the exact guarded elimination stored in `runs/reduced_L11.json.gz` reduces normalized stage-11 compatibility to equations affine in a7. Every elimination pivot/removed parameter factor is checked nonzero at (1,6). The top a8 coordinate is absent from the residual system, consistently with the stage-11 product factor.

Among the reduced rows, the ones descending from the newly available level-seven labels T[0,0,7] and D[0,0,7] have the form

    A(T) a7+B(T)=0,
    C(T) a7+D(T)=0.

Their exact coefficient polynomials are recorded as `stage11_affine_rows[0]` and `[12]` in `runs/shape_1_6.json`. The checker establishes

    gcd(P, A D-C B)=1

over Q. Thus these two reduced conditions are incompatible at every root of P, for EVERY a7. This includes the prior high-normal elimination equations; it is not a claim that two isolated raw rows without those equations suffice. The new stage-11 high-normal pivots include D[2,1,4], D[4,0,3], and D[2,0,5].

Consequently there is no normalized stage-11 kernel with v_s0=1 over any constructed lower background, for any a7 or a8. A kernel vector with v_s0=0 restricts to zero at stage 10 by rank 18 and the normalized kernel there; the three nonzero new high-normal pivots then force its remaining entries to zero. Therefore J11 has full column rank 22 at every such extended symmetric background. This gives first-order local rigidity there, in addition to the second-order stage-10 theorem.

The stage-11 argument is exact relative to the recorded guarded reduction and qexp rows. The two-exporter quadratic cross-check does not independently certify these stage-11 residual formulas.

## 6. Scope and reproducibility

The exact construction and local theorem apply to the nine specified lower backgrounds and their free tails at the fixed parameter pair (1,6). They establish neither completeness of that list nor injectivity at every other symmetric background. They do not treat moving h0,g0, the h0=0 tail, the projection Gamma11 over the parameter plane, nonsymmetric limiting jets away from L, or escape of unbounded lower backgrounds. No uniform Euclidean neighborhood width as |a7| tends to infinity is asserted.

There is exactly one real constructed lower background. At the fixed parameters, g0(g0-4h0)=12>0, so this real line lies on the elliptic side relevant to the boundary discussion. The conclusion is still a local statement about finite jets near L, not a solution of the global (AX)(i) problem or an equilibrium construction.

Principal artifacts, all under `swarm/X41/`:

| artifact | role |
|---|---|
| `shape_check.py`, `runs/shape_check.txt`, `runs/shape_1_6.json` | exact construction, original J10 substitution, irreducibility/Sturm result, all-a7 stage-11 minor |
| `prior/runs/J_L10.json.gz`, `prior/runs/J_L11.json.gz` | original exact linearization inputs; hashes printed by shape checker |
| `reduce.py`, `runs/reduced_L11.json.gz` | guarded high-normal elimination and affine stage-11 residuals |
| `runs/small_L10_p0_h1_g6.lex.txt` | proposed shape input; construction is checked independently of its solver status |
| `algebra_quadratic.py`, `runs/algebra_quadratic_p65521.{txt,json}`, `runs/algebra_quadratic_p65519.{txt,json}` | all-factor two-exporter ranks and selected-minor records |
| `independent_check.py`, `runs/independent65521.{txt,json}` | earlier independent extraction/rank checks at four rational residue points, with fault control |
| `structural_analysis.md`, Sections 1,7,8 | local obstruction lemma, exact free-coordinate factor, finite-algebra rank lift |

Reproduce from the repository root, sequentially, using the lane wrapper:

    SW_TIMEOUT=180 swarm/sw run X41 swarm/X41/shape_check.py
    SW_TIMEOUT=180 swarm/sw run X41 swarm/X41/algebra_quadratic.py 65521
    SW_TIMEOUT=180 swarm/sw run X41 swarm/X41/algebra_quadratic.py 65519

These commands use existing exact inputs and install nothing. Logs cited here record the runs already completed. Source attribution and independent checking remain part of any referee review; the evidence label here is exact with an unrefereed written proof.
