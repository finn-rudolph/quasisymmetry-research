# M134: audit of M35 Proposition 1 (the pressure line system): necessity of the conditions at every level

Scope: `swarm/M35/theorem.md` Sec. 1 (Prop. 1 (a), (b)) and `swarm/M35/pline.py` (539 lines; the parts that matter
are `JetBase.D`/`red`, the `Ser` operations, `LineSystem.eqs`, `solve_odd`, `solve_even`). M35 REVIEW verdict 2 left
Prop. 1 "in outline": "Missing for ACCEPTED: the Cartesian identity with all jets symbolic (not only at sample points)".

**Claim (Prop. 1, necessity).** Let (B, psi; P, l) be a smooth stellarator-symmetric solution of (S) near a segment I
of l with B != 0, K != 0 and P != 0 on I. Then for every even n >= 4 the line functions satisfy, on I, the n - 3
real conditions E_n produced by `pline.py` (E4 = Re Qn_(2,1); E6_re32, E6_re41, E6_im41; ...).

The hypothesis **P != 0** is new in the statement: it is used for Qn = 0 (Sec. 1). M35 states Prop. 1 with K != 0
only. In A_p, P = C(p) != 0, so nothing changes there. (Prop. 1 (c), the vacuum limit, is about the polynomials, not
about vacuum solutions of (S); for vacuum solutions Qn = 0 comes from div u = 0, which is part of the vacuum system E.)

## 1. The equations used, and why each holds on solutions

pline uses five residuals: T = B.grad psi, D = div B, X = i (F curl B + P F u + l F B)_x,
C = (F curl B + P F u + l F B)_y + i (...)_z, and Qn = (F u).grad F with F u := B + grad psi x B. The first four are
(S) multiplied by F or i. Qn = F u(F) = 0 on solutions with P != 0 (`line_formulas.md` Sec. 1: div curl B = -P div u
gives div u = 0, then [u, B] = 0, S_u B = -(l/2) grad psi, u(F) = 2 S_u(B, B) = 0).

## 2. The encoding

(a) **Complex transcription.** Each of the five residuals is written in `eqs()` through beta, bx, psi, d_w, d_wb,
d_x and complex conjugation. `c1_transcription.py` (sympy) proves all of these formulas as identities for ARBITRARY
smooth real fields B, psi, P, l (not only for the engine's fields), including the polynomial forms of X, C and Qn
and the forms of (F u)_x, (F u)_c used in the code; a sign-flipped control fails. ALL OK.

(b) **Gauge.** For a quantity of B-degree d and charge e, write its w^p wb^q coefficient as
c_pq = c_1^A cbar_1^B f_pq with A + B = d, A - B = p - q - e. This is a definition of f_pq (c_1 != 0 since B != 0
on l), not a symmetry assumption; A, B are integers because of parity (beta: p + q even, A - B odd; bx: p + q odd;
psi: p - q even). Then d/dx c_pq = c_1^A cbar_1^B (f_pq' + (A lambda + B lambdabar) f_pq) and
A lambda + B lambdabar = d k + i (p - q - e) h: this is `Ser.dx`. Labels add under products and change by -1/+1 under
d_w/d_wb (A - B = (p-1) - q - (e-1)), and conjugation sends (p, q, e) to (q, p, -e): `Ser.mul`, `dw`, `dwb`, `conj`.
Every residual component has one label pair (asserted at run time in `Ser.__add__`), so dividing by c_1^A cbar_1^B
gives an equation between invariants at every x; "c_1 = 1 at the point" is this division. The labels of the base
quantities: beta_00 = conj(c_1) (A = 0, B = 1, f = 1), P^(j)(psi_0) = |c_1|^2 P~_j (d = 2), l (d = 0), psi (d = 0).

(c) **Jet ring.** `JetBase.D` is the derivation of the line functions: k_j' = k_(j+1), h, a, q likewise,
d/dx P~_j = -a P~_(j+1) - 2k P~_j (from P~_j = P^(j)(psi_0)/b^2, (b^2)' = 2k b^2, psi_0' = -a),
d/dx l_j = -a l_(j+1), psi_0' = -a, Q' = -2 a a' Q^2 (Q = 1/(1 + a^2)), K' = k' - a' P~_0 - a P~_0',
KI' = -K' KI^2. It respects the relations Q(1 + a^2) = 1, K KI = 1 (D of each relation lies in the ideal).
`red` reduces modulo these two relations; their leading monomials a0^2 Q and K0 KI are coprime, so they form a Groebner
basis (Buchberger's first criterion) and `iszero` decides membership in the ideal exactly.

(d) **Profiles.** `prof` expands f(psi) = sum_k f^(k)(psi_0) delta^k / k!, delta = psi - psi_0 = O(rho^2), to
k <= N/2, with f^(k)(psi_0) = |c_1|^2 P~_k (labels (2, 0)) or l_k.

(e) **Truncation.** At normal degree n - 1, a first-order residual involves coefficients of degree <= n (through
d_w, d_wb) and x-derivatives of degree <= n - 1. `eqs(N, ...)` truncates each product at N and only uses inputs known to
the needed degree (F to N + 1 for F_w; psi to N - 1 under d_x in T); I checked each line of `eqs`.

## 3. The level step: unknowns, equations, pivots (parity fixes which degrees occur)

Parity (sigma = rotation by pi about l; psi, F even; B, u, v anti-invariant): T, D, X, Qn are odd in w, C is even.
So at level n even the equations at degree n - 1 are T, D, X, Qn; at level n odd, C.

- **n odd** (`solve_odd`): unknowns b_pq, p + q = n. In C at degree n - 1 = 2m, b_(p,q+1) enters only through
  F J_c = F i(beta_x - 2 bx_wb), with coefficient -2i(q + 1) (F_00 = 1); products with bx_n have degree >= n + 1.
  The slots p <= q (m + 1 of them) give b_(p,q+1), and B_x real gives b_(q+1,p) = conj(b_(p,q+1)). This determines all
  n + 1 coefficients. The slots p > q are not used (they give further necessary conditions, which the engine does not
  list; harmless for necessity).
- **n even** (`solve_even`), m = n/2:
  1. T at degree n - 1, slot (p, q), p >= m: (p + 1) psi_(p+1,q) + (q + 1) psi_(p,q+1) = -R_pq. Starting from
     psi_(m,m) =: q_n (a temporary variable t0; for n = 2, the free q), this gives psi_(m+1,m-1), ..., psi_(n,0);
     T real gives the conjugate slots.
  2. D + X at slot (p, q): top part 2 (p + 1) beta_(p+1,q) (D: d_w beta; X: F d_w beta with F_00 = 1). D real and X
     imaginary give D_pq - X_pq = conj(D_qp + X_qp), so the n slots of D + X are equivalent to all of D and X at
     degree n - 1. They give beta_(p+1,q), p = 0..n-1, affine in t0.
  3. Qn at slot (n - 1, 0): beta_(0,n) enters only through F_(n,0) = conj(beta_(0,n)) + ..., F_w, with coefficient
     n (F u)_c,00 = n (1 - ia) = n kappa; so beta_(0,n) = -conj(R) kappa Q / n. It enters Qn at degree n - 1 in no
     other slot (only F_(0,n), F_(n,0) contain it, and only through d_w, d_wb at the slots (n-1, 0), (0, n-1)), so
     the later slots may be read before beta_(0,n) is inserted, as the code does.
  4. n >= 4: Im Qn_(m,m-1) is affine in t0 with coefficient c K, c a non-zero rational (asserted by the code at each
     run: 8 for n = 4, 12 for n = 6), real part 0 (asserted). This gives q_n (pivot K != 0).
  5. The remaining slots: Re Qn_(m,m-1) and Qn_(p,q) for m < p < n - 1: n - 3 real conditions E_n.
  With `verify=True` the code recomputes T, D, X, Qn at degree n - 1 with all unknowns inserted and asserts that the
  solved slots vanish identically.

## 4. The necessity argument

For a solution S on I, let s_pq(x) be its coefficients (invariants). Induction on n: if the coefficients of degree < n
of S agree with the engine's (as functions on I, the engine's being differential polynomials in the line functions of
S), then at degree n - 1 the solved slots are, for S as for the engine, the same affine equations in the degree-n
unknowns with the same constant or unit pivots (Sec. 3), and S satisfies them (Sec. 1). So the degree-n coefficients
agree, including q_n. The remaining slots of Qn vanish for S, i.e. E_n(line functions of S) = 0 on I.

Pivots used: rational constants, kappa = 1 - ia (|kappa|^2 = 1 + a^2 > 0) and K. Nothing divides by W, g, h or a.

## 5. Machine confirmation, symbolic (new)

`c4_cart_symbolic.py <L>` takes the engine's coefficients (beta, psi to degree L, B_x to L - 1) at a GENERAL point x0
(every jet of k, h, a, q, P~_j, l_j an indeterminate; relations Q(1 + a^2) = 1, K KI = 1), builds the real Cartesian
fields and their first x-derivatives itself (Sec. 2 (b) for the gauge term, the derivation D for f_pq'), computes
R1 = F curl B + P(psi)(B + grad psi x B) + l(psi) F B, div B, B.grad psi and (B + grad psi x B).grad F in real
coordinates with its own polynomial code, and converts to (w, wb) only at the end. Results:
- L = 6 (`c4_L6.txt`, 11 s): div B, B.grad psi, R1_x vanish through normal degree 5; R1_y + i R1_z vanishes at
  degrees 0, 2 and in the solved slots at degree 4 (the unsolved slot (3,1) at degree 4 has 424 terms, the size of
  E4); Qn = 0 at degree 1, its w^2 wb coefficient IS E4_re21 (424 terms), its w^3 wb^2 coefficient IS E6_re32, its
  w^4 wb coefficient IS E6_re41 + i E6_im41, the slots (3,0), (5,0) vanish; a perturbed control fails. ALL OK.
- L = 8: killed on the workstation above 6 GB in the symbolic engine run (`c4_L8_local_killed.txt`); sent to the
  cluster as CART8 (`cluster/README.md`); the cluster output will be `c4_L8.txt`.
Since x0 is a general point, these are identities of functions on l. This is the "Cartesian identity with all jets
symbolic" that M35 REVIEW verdict 2 asked for, at levels 4 and 6.

What c4 shares with the engine: the engine's coefficients (that is what is tested) and the derivation table D (the
definition of the jet variables, Sec. 2 (c)). Independent of it: the gauge derivative, the real Cartesian operators,
all products, the profile expansion, and the residuals.

## 6. Verdict

Prop. 1 (a), (b), necessity, is sound at every level, with the added hypothesis P != 0 for the use of Qn (A_p has it).
The proof is Sec. 1-4: hand arguments plus the transcription identities proved for arbitrary fields (c1), the
pivots asserted by the code at each run, and the level-independent loop read line by line. At levels 4 and 6
the closed forms are confirmed as symbolic Cartesian identities (c4). Not proved and not needed: sufficiency, and
that the unsolved slots of C are multiples of lower conditions.

Residual trust: python-flint's fmpq_mpoly arithmetic; the pickled E4/E6 used by Lemma F_p's scripts are the output of
the same `pline.py` run (regenerated by `lemmaFp_check.sh` step 1).
