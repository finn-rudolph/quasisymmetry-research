Last updated 2026-11-21 15:40 by M64 (Claude Fable 5.2)

# M64 result: where the monomial pivots come from (U3), and why stage 10 decides (U2)

Exploration lane. Evidence words as in `rules/COMMON.md`; "hand derivation" = written here, unrefereed. Nothing here
has been read by a referee, and nothing here decides (AX)(i). Frames: M31's line model has the symmetry line on the
x-axis and B0 = e_y; M40/M63's jet model has the symmetry line on the x-axis and the axis along e_z; M31's (x, y, z) is
M40's (x, z, -y). (h, g, s) = (h0, g0, s0). zeta = x + i y (M40 frame), Delta_2 = d_xx + d_yy.

## 0. Summary

- **The line model is the jet model in the gauge u := N / W** (N = grad F x grad G, W = N.B). For every harmonic chi:
  W^2 [u, B] = T (B x grad F), W^2 div u = -D, and the two equations satisfy one first-order syzygy
  (B x grad F).grad(T/W^2) = B.grad(D/W^2) (exact; Sec. 1.1). New.
- **The dictionary is a constant change of basis** (Sec. 1.2-1.4; exact at stages 5-11, no fitted constant): with M63's
  directions of level n+1 (stage w = n+3),
  d/da_n = -G/(n+1), d/dni_n = (2 SB - SH - G)/(n+1), d/ds_(n-1) = -2(SH - SB)/(n(n+1)), d/dnr_n = -K + streams;
  the rows are T = W0 d_z E, D = 2 W0 d_y E with Delta E = d_z(jet-side column), W0 = 2 g0. This turns M63's
  second-generation columns (8 s f_xxy, 8 (2h+s) psi_xxx, -g d_x Delta_2 psi, -8 h k_xxy) and third-generation pivot
  ((8/3) h s f_xxxy) into every coefficient of the per-stage line blocks, including the forms 8m(h0+s0) + g0 and
  8m(2h0+s0) + g0 (m = (l+1)/2 for a row of transverse level l) and the dependent column of the prior-art check.
  M63's third-generation pivot is thereby exact over Q in a second engine at stages 7-11 (it was CLAIM).
- **CORE10's 18 pivots follow exactly** (Sec. 2): each exponent vector is (block entry or 2x2 block minor) + sum of
  (degree x earlier pivot) - (stripped guard content); all 18 reproduced. The block entries are s0 g0^k (a),
  g0^k (ni, as a minor against a), h0 g0^k (nr), h0 g0^k (s_(w-5) or ni_(w-4) on a third-generation row).
- **U6 is the syzygy** (Sec. 4): D[1,1,0] = h0 D[0,0,1] and D[0,3,0] = -(8h0 - g0)/12 D[0,0,1] are its degree-1 and
  degree-2 parts (hand derivation, both checked exactly). The same identity makes 0, 1, 4, 4, 9, 9 of the 1, 2, 8,
  8, 18, 18 raw rows of stages 5..10 redundant modulo lower stages; the remaining 1, 1, 4, 4, 9, 9 are the z-type rows
  of Phi. This is also M51's "7 of 14 in I_9, rank 5".
- **Predictions tested** (Sec. 3): on s0 = 0 the first obstruction function appears at stage 8, not 9 (predicted
  from the block, then found: Krull dimensions 7, 7, 7, 6, 0); the linear forms 8h0 + g0, 16h0 + g0 are forced only
  at stages 5-6 (single row), later ones (16h0 + g0 on a level-3 row, 24h0 + g0 on a level-5 row) are choices of
  pivot row, so 24h0 + g0 = 0 is not special; M52's N17 has the s1-coefficient that Omega_0 gets from the
  dictionary; M48's coefficient 2h + s is SH's pivot.
- **U2 is an expected-dimension statement with a structural reason** (Sec. 6): transverse levels 1 and 3 of the line
  system are a determined system for the four line functions (a, Re m, Im m, s); each level l >= 5 adds l
  independent equations; stage L sees level l to X-order L - 4 - l. So stages 5-8 impose nothing on the low jets,
  stage 9 gives the 5 values of the level-5 equations on the 5 free low unknowns (a finite cover), stage 10 their 5
  first derivatives along the symmetry line. The count, with the unit pivots recomputed on each stratum, reproduces
  the observed stage-9 sets on h0 = 0 (a curve), on s0 = 0 (finite cover) and on h0 = s0 = 0 (finitely many g0). No
  observed set is larger than counted. What the count does not give is the emptiness at stage 10 (K63, K71).
- **No symmetry, no parameter reduction** (Sec. 5): the dependent direction is not the top part of a symmetry (it is
  caught one stage later with pivot h s); it is the remnant, for s != 0, of the free function a(X) of the symmetric
  family.

## 1. The dictionary

### 1.1 The gauge u = N / W and the syzygy (exact)

For harmonic chi put B = grad chi, F = |B|^2, G = B.grad F, H = B.grad G, N = grad F x grad G, W = N.B, T = N.grad H,
D = N.grad W (M31's equations), A' = B x grad F, and u := N / W. Then, as identities in chi:

    u.B = 1,  u.grad F = u.grad G = 0,      W^2 [u, B] = T A',      W^2 div u = -D,                     (1)
    A'.grad(T / W^2) = B.grad(D / W^2).                                                                  (2)

Proof: [u,B].grad F = u.grad G - B.grad(u.grad F) = 0 and B.[u,B] = u.grad F - B.grad(u.B) = 0 (M18 Lemma 1 (a)), so
[u,B] is a multiple of A'; [u,B].grad G = u.grad H = T / W gives the factor; div N = 0 gives the divergence; (2) is
M18's syzygy div [u,B] = -B.grad(div u) with div A' = 0. Check: `syz.py`, `runs/syz_d4.txt` (random harmonic chi of
degree 4 without symmetry, polynomial identities of degree 43; negative control). So M31's T and D are the two
residuals of the witness system E of M18 for the field u slaved to chi, and they are not independent.

### 1.2 Unknowns (hand derivation from M27 Sec. 1; exact check in 1.4)

M27: m = u_c on the line, c_1 = conj(B_c) on the line, s = the strain defined by (E0). In the M40 frame, to top
order at the axis-type point:

    nr_n = [x^n] u_z,   ni_n = -[x^n] u_y,   a_n + ni_n = -[x^n y] chi,
    s_(n-1) = p_2 - n(n+1) p_0 / 2   on a stream psi = sum_b p_b x^(n+1-b) y^b   (u = (psi_y, -psi_x, 0)).

Applied to M63's kernel basis of level n+1 (G = g(Im zeta^(n+1)), SH = s(Re zeta^(n+1)), SB = s(x^(n+1)),
K = kk(Re zeta^n) + s(-(h+s)(x^2+y^2) Re zeta^(n-1))):

    G  = -(n+1) d/da_n
    SH = (n+1)(d/dni_n - d/da_n) - n(n+1) d/ds_(n-1)
    SB = (n+1)(d/dni_n - d/da_n) - (n(n+1)/2) d/ds_(n-1)
    K  = -d/dnr_n - (n+1)(h+s)(d/dni_n - d/da_n) + (h+s) sig_n d/ds_(n-1),   sig_n = C(n-1,2) - 1 + n(n+1)/2,

equivalently d/da_n = -G/(n+1), d/dni_n = (2 SB - SH - G)/(n+1), d/ds_(n-1) = -2(SH - SB)/(n(n+1)). The change of
basis between (a, ni, s) and (G, SH, SB) does not depend on the parameters. M63's invisible direction is

    F := (2h+s) G - s SH = (n+1) [ n s d/ds_(n-1) - 2h d/da_n - s d/dni_n ],

which is the dependent column of `PRIOR_ART.md` ((w-3) s0 [s_(w-4)] = 2 h0 [a_(w-3)] + s0 [ni_(w-3)]). One stage later
it is M63's X0 = (w-3)[(w-4) s d/ds_(w-5) - 2h d/da_(w-4) - s d/dni_(w-4)] + streams of level w-2.

### 1.3 Rows (hand derivation; exact check in 1.4)

Take a jet of the witness model in Z_(w-1) and extend it by level-w unknowns so that [u,B] and div u vanish to the
order of stage w and u.B = 1 + eps + ..., eps of degree w-1 (possible exactly when Delta d_z eps = Phi_(w-4); M18
Lemma 1). From N (u.B) = W u - (u.grad F) (grad G x B) - (u.grad G) A' one gets, for E := d_z^2 eps,

    T_(w-4) = W0 d_z E,     D_(w-4) = 2 W0 d_y E,     Delta E = d_z Phi_(w-4),      W0 = W(0) = 2 g0             (3)

(M40 frame), and the slaved field differs from the witness field by -(2/W0) E e_y at degree w-3. E is defined up to
harmonic polynomials (2 d_z^3 chi_w); M31's eliminated c-jets realise all of this freedom but one dimension, and the
last one is fixed by E = 0 on the symmetry line, because the dictionary of 1.2 identifies u on the line. So for a
fibre direction with jet-side column Phi' (a polynomial of degree w-4):

    Delta E = d_z Phi',   E = 0 at the labels of the c-jet pivot rows,   E(x, 0, 0) = 0;
    T[i,j,k] = (-1)^k (j+1) W0 [x^i y^k z^(j+1)] E,     D[i,j,k] = (-1)^k 2 W0 (k+1) [x^i y^(k+1) z^j] E          (4)

in M31's labels. Consequences: T-rows of axis exponent j correspond to Phi-rows of z-exponent j+2, D-rows to z-exponent
j+1 (the shift seen in the prior check); the system for E is square at every stage (#harmonic polynomials of degree
w-3 with the parity = #c-jets + 1: 3, 3, 5, 5, 7, 7 at w = 5..10). What is derived and what is checked: (3) is a
hand derivation; the normalisation E(x,0,0) = 0 is an argument in words; (4) is then verified exactly below.

### 1.4 The per-stage block for every stage (exact at w = 5..11)

Put n = w-3, N = w-5, kap = (w-2)(w-3)(w-4). For a row D[i,0,l], l = 2m-1, let
beta = (-1)^(m-1) C(N+1, l)/(N+1). Then, on M31's un-normalised raw rows (Taylor coefficients of T, D with the solved
c-jets substituted):

| unknown | occurs in | coefficient | jet-side source |
|---|---|---|---|
| a_n | D[i,0,l] only | (32 kap/(w-2)) m s0 g0 beta | G: 8 s f_xxy |
| ni_n | D[i,0,l] only | (8 kap/(w-2)) (g0 + 8m(h0+s0)) g0 beta | 2 SB - SH - G: SB = -g d_x Delta_2 psi, SH = 8(2h+s) psi_xxx |
| s_(n-1) | D[i,0,l] only | (8 kap/((w-2)(w-3))) (g0 + 8m(2h0+s0)) g0 beta | -2(SH - SB)/(n(n+1)) |
| nr_n | T[i,0,k], D[i,1,k] (const h0 g0); D[i,0,l] (affine in nr2) | from E_1, Delta_2 E_1 = -16 h (w-3)(w-4)(w-5) Im zeta^(w-6) | -K: -8 h k_xxy z^2 + z^1 part |
| s_(n-2), ni_(n-1) | T[i,1,k] (const h0 g0), D[i,2,k]; lower rows jet-dependent | X0 = (w-3)[(w-4) s d/ds - 2h d/da - s d/dni] has E_2 from (8/3) h s f_xxxy | X0 |

The factor m is exact for all N and l: the Dirichlet solutions are E(Re zeta^N) = y Im zeta^(N+1)/(2(N+1)) and
E(x^N) = (x^(N+2) - Re zeta^(N+2))/((N+1)(N+2)), and [y^l] d_y E(Re zeta^N) = ((l+1)/2) [y^l] d_y E(x^N). So the
linear forms of the prior check are (stream x^n: g) + m x (harmonic pair: 8(h+s) for ni, 8(2h+s) for s), and every
2 x 2 minor of (a, ni) is const s0 g0^3 (m - m'), every 2 x 2 minor of (ni, s) at s0 = 0 is const h0 g0^3 (m' - m).

Evidence.
- `dict.py`, `runs/dict_L10.txt`: at every stage 5..10 the three columns a, ni, s occur only in the rows D[i,0,l] and
  equal (4) applied to the jet-side columns, as polynomials in (h0, g0, s0); W0 is read from the engine; 12 rows x 3
  columns; the dependent column holds. **Exact.**
- `dict2.py`, `runs/dict2_L10.txt`: (K) at w = 10 the nr7 column on all 18 raw rows equals (4) applied to M63's full K
  column ((-1344 q + alpha) Re zeta^5 - 2688 h(h+2s) x^5 + 13440 h(h+2s) x y^4 at z^1, 1680 h Im zeta^4 at z^2,
  q = 2 nr2) plus the stream terms of 1.2; at w = 7, 8, 9 the rows T[.,0,.], D[.,1,.] agree with the z^2 pivot. (X)
  at w = 7, 8, 9, 10 the combination X0 of the s_(w-5), a_(w-4), ni_(w-4) columns on the rows T[.,1,.], D[.,2,.]
  equals (4) applied to (8/3) h s f_xxxy z^3 (e.g. T[5,1,0]: 2688 h g s; s5: 128 h g, ni6: 384 h g, a6: 0). **Exact.**
  So M63's third-generation pivot (CLAIM at two primes, exact at 6 rational points) is exact over Q with the
  parameters symbolic in an engine that shares no code with M40's.
- For all stages: the statement follows from (4), M63's hand-proved second-generation formulas (G, SH, SB, all n)
  and X39's canonical image (CF) for K and X0 (exact at L = 9..19, `swarm/X39/structure.md` Sec. 2). Not proved
  here: (3)-(4) by a referee-grade argument, and K, X0 for all n.
- Stage 11 (run after the formulas were fixed): all of the above hold as well (Sec. 3, item 7). **Exact.**

### 1.5 Where the monomials come from (answer to U3)

At each stage the unknowns that enter for the first time do so linearly, with coefficients that depend on the 2-jet
only, and the block is triangular for the axis exponent. Each leading entry is ONE entry of the 2-jet times a fixed
polynomial, because the generation transfers are constant-coefficient operators on plane-harmonic data and each
parity class contains one harmonic polynomial per degree: the strain s for the tangent G of the symmetric family, g
= W(0)/2 for the non-harmonic stream SB, h for the k-type direction K, and h s for X0 (M63). The line model sees
these through a parameter-free change of basis (1.2) and a parameter-free row map (4) times W0 = 2 g0; the powers of
g0 come from W0 and from the c-jet pivots (rational x g0). A pivot order that takes a_n before ni_n meets only
monomials (ni_n then has the minor s0 g0^3 (m - m') divided by the a-pivot); an order that takes ni_n or s_(n-1)
first on a row of level l meets g0 + 8m(h0+s0) or g0 + 8m(2h0+s0). So U3 is a statement about the order: the block
has a monomial triangular basis, and the linear forms are the other entries of the same block. CORE10's candidate
order (a, ni, nr, s by name) is the monomial one.

## 2. CORE10's 18 pivots, predicted (exact)

`piv18.py` replays M43's elimination (`swarm/M43/cluster/core10_sym.py`: same candidate order, same choice rule, same
stripping) with labels and histories (`runs/piv18_L10.txt`, `runs/piv18_L10.json`; 168 s, the 18 pivots equal those of
`rounds/R8/cluster_out/M43_CORE10/core10.log`). `piv18_table.py` (`runs/piv18_table.txt`) then recomputes every
pivot's exponent vector (h0, g0, s0) as

    (block entry of the raw pivot row, or 2 x 2 block minor)  +  sum over earlier eliminations e of the row
    (degree of the row in e) x (exponents of pivot_e)  -  (guard factors stripped from the row),

and all 18 agree. Exponents in the order (h0, g0, s0); rows are M31's normalised raw rows.

| unknown | pivot row | block entry | + multipliers | - stripped | = pivot (core10.log) |
|---|---|---|---|---|---|
| a6v, a5v, a4v, a3v | D[0,0,5], D[1,0,3], D[0,0,3], D[1,0,1] | (0,1,1) | 0 | 0 | const g0 s0 |
| a2v | D[0,0,1] | (0,0,1) | 0 | 0 | 8 s0 |
| ni6 | D[2,0,3] | minor with D[0,0,5]: (0,4,1) | 0 | (0,1,1) | 2880 g0^3 |
| ni5, ni4 | D[3,0,1], D[2,0,1] | minor: (0,3,1) | 0 | (0,1,1) | const g0^2 |
| nr6, nr5, nr4 | T[0,0,5], T[1,0,3], T[0,0,3] | (1,1,0) | 0 | 0 | const h0 g0 |
| ni3 | T[2,1,0] (a third-generation row) | (1,0,0) | 0 | 0 | 48 h0 |
| s3v | T[3,1,0] | (1,1,0) | (2,4,1) | (0,2,0) | 1536 h0^3 g0^3 s0 |
| s4v | T[2,1,2] | (1,2,0) | (2,7,1) | (0,5,0) | -12288 h0^3 g0^4 s0 |
| a7v | D[1,0,5] | (0,2,1) | (16,30,16) | (10,29,11) | 7927234560 h0^6 g0^3 s0^6 |
| ni7 | D[3,0,3] | minor with D[1,0,5] and its multiplier: (6,6,6) | (16,30,16) | (16,32,17) | 330301440 h0^6 g0^4 s0^5 |
| nr7 | T[1,0,5] | (1,2,0) | (12,23,12) | (6,22,7) | 1321205760 h0^7 g0^3 s0^5 |
| s5v | T[3,1,2] | (1,2,0) | (12,22,11) | (6,21,7) | 15728640 h0^7 g0^3 s0^4 |

Reading. (a) Every block entry is one of the monomials of Sec. 1.4 (after M31's row normalisation, which strips g0):
s0 g0^k for a_n on a D[.,0,.] row, the (a, ni) minor s0 g0^k, h0 g0^k for nr_n on a T[.,0,.] row, h0 g0^k for
s_(w-5) (or ni_(w-4), at stage 7) on a T[.,1,.] row. (b) The large stage-10 exponents are not intrinsic: they are the
degrees of the stage-10 rows in the 14 unknowns eliminated before (e.g. the row of a7v has degree 6 in a2v, 3 in a3v
and ni3, 2 in a4v, ni4, nr4, s3v), times the earlier pivots, minus what the guard stripping could divide out. (c) A
pivot can be non-monomial only if a block entry is; with the order a, ni, nr, s none is. The integer constants were
not tracked. Evidence: exact (replay of an exact elimination; the factorisation is checked exponent by exponent).
The count of pivots per stage (1, 1, 4, 4, 4, 4) is the jet-side count min(z-type rows, 4) of M63.

## 3. Predictions and tests

1. **The dependent column** n s0 [s_(n-1)] = 2 h0 [a_n] + s0 [ni_n] is F = (2h+s) G - s SH under the dictionary.
   Tested: exact at stages 5-10 (`dict.py`, (C3)).
2. **The third-generation pivot** in line coordinates: s_(w-5) and ni_(w-4) carry const h0 g0 on the rows T[.,1,.];
   M63's h s is the normalisation X0 = (w-3)(w-4) s d/ds_(w-5) + ... (the brief's lead). Tested: exact, stages 7-10.
3. **s0 = 0.** The a-columns vanish (G is tangent to the symmetric family, whose free function is a(X)); the pair
   (ni_n, s_(n-1)) has entries g0 (g0 + 8m h0) c, g0 (g0 + 16m h0) c' on a row of level 2m-1 and monomial 2 x 2 minors
   on two levels. Only stages 5 and 6 have a single such row, so only 8h0 + g0 (coefficient of ni2, ni3) and
   16h0 + g0 (coefficient of s1, s2) are forced; this is M52's guard 8h0 + g0 (it is CORE10's stage-5 pivot row with
   a2v unavailable) and the exceptional line of (ii-b) (with s0 = n2 = 0 the stage-5 condition is (16h0 + g0) s1 = 0).
   Tested: `strata.py 9 sym sym 0` (`runs/strata_s0_L9.txt`): M43's rule on s0 = 0 pivots ni2, ni3 with 8h0 + g0 and
   ni4, ni5, ni6 on the LEVEL-3 rows D[.,0,3] with 16h0 + g0: the linear form follows the row chosen.
4. **24h0 + g0** is the coefficient of ni_n on a level-5 row (D[0,0,5], D[1,0,5]) at s0 = 0. Predicted: not special
   for (ii-a) or (ii-b), because ni6, ni7 can be taken on a level-1 or level-3 row or together with s5, s6 with a
   monomial minor. Consistent with the record: M52's guards are h0, g0, 8h0 + g0 only; the 338 stage-9 jets exist on
   8h0 + g0 = 0 as elsewhere (that line is a pivot artefact, not a stratum); (ii-b) is proved for all (h0, g0) with
   16h0 + g0 = 0 the only special line. Not tested by a new run on 24h0 + g0 = 0 (none was needed for the argument;
   a stage-9/10 census point on that line would be the direct test).
5. **First obstruction at stage 8 on s0 = 0.** At s0 = 0 the two c = 1 rows of stage 7 pivot (ni4, s3), so the
   third-generation row T[3,1,0] of stage 8, whose carriers are s3 and ni4, has no fresh unknown. Predicted before the
   run: one function at stage 8. Found (`runs/strata_s0_L9.txt`): unit pivots per stage 1, 1, 4, 3, 3; one polynomial
   left at stage 8 (from T[3,1,0], in a2, a3, nr2, nr3, s1); Krull dimensions of the left system with nr2 != 0 in
   (a2..a5, nr2, nr3, s1) at a random (h0, g0) mod 32003: 7, 7, 7, 6, 0 (CLAIM, one point, one prime). With M52's two
   nr2-pivots (a4v: 6144 nr2 g0^2 h0^3 (8h0+g0)^3, a5v) this is M52's "5 equations in 5 unknowns".
6. **M52's N17 and L.** At s0 = 0 the a_(w-4) direction is X0 / (-2h(w-3)); its z^2 part is -q times K's pivot (M63:
   X0 + q K has only z^1 entries), which is why M52's a4v, a5v pivots are units times nr2, and after nr is
   eliminated its z^1 coefficient is Omega_0. In line coordinates Omega_0 = -6720 h (2[x^2]u_y + 3[xy]u_x - 20 h q)
   is affine in (s1, ni2, nr2) with s1 : ni2 = 6 : 4; eliminating ni2 by the stage-5 condition gives the
   s1-coefficient 4 (4h0 + g0)/(8h0 + g0), M52's "-(4h0 + g0) s1v" in N17 (heuristic: top-order dictionary for
   [xy]u_x, one coefficient compared; M63 has nr2 N17 = const Omega_0 on the 338 jets). **L is not explained**: at
   stages 7 and 8 the third-generation column of the a-direction lies in the image of the second-generation columns
   (r^2 Re zeta^m is in span(Re zeta^(m+2), x^(m+2)) for m = 0, 1), so the top-level structure gives a3v no pivot
   there; L belongs to a higher generation.
7. **Stage 11** (out of sample for the formulas of Sec. 1.4): the level-7 row D[0,0,7] must carry
   ni8 with g0 (g0 + 32(h0+s0)) and s7 with g0 (g0 + 32(2h0+s0)) (m = 4), the export must have 32 raw rows, and
   X0's pivot must be (8/3) h s f_xxxy = 4480 h s Re zeta^4. Tested (`runs/dict_L11.txt`, `runs/dict2_L11.txt`, 165 s
   each, 1.4 GB): 32 raw rows; all of (C1)-(C3) hold at stage 11 (D[0,0,7]: ni8: -64 g (32h + g + 32s),
   s7: -8 g (64h + g + 32s)); the nr8 column on the 7 rows T[.,0,.], D[.,1,.] agrees with the z^2 pivot; X0 agrees on
   the 6 rows T[.,1,.], D[.,2,.] (T[6,1,0]: 5376 h g s). **Exact; the formulas of Sec. 1.4 were fixed before this run.**
8. **(AX0), M48's k8v1.** With g = 0 the stream SB is invisible and the two harmonic directions G (pivot s) and SH
   (pivot 2h + s) remain on one harmonic row: "k8v1 always with coefficient const (2h + s), in fixed proportion to
   k8v0" is F again, and "2h + s is never a pivot" because it is the coefficient of the relation. M48's pivots s, h,
   s g1, h s g1 are M63's s, h, h s with g replaced by its derivative g1 along the line at the next order (reading,
   heuristic: M48's exporter was not run here).
9. **Raw row counts.** Raw rows = 2 #P_(w-4)^odd - #c-jets = 1, 2, 8, 8, 18, 18, 32 at w = 5..11; non-trivial syzygy
   relations #P_(w-5)^even (minus one trivial at w = 5) = 0, 1, 4, 4, 9, 9, 16; difference 1, 1, 4, 4, 9, 9, 16 =
   floor((w-3)/2)^2 = the z-type rows of Phi_(w-4). Tested at w = 5..10 (`u6.py`).

## 4. U6, the redundant rows, U7, and the dependent direction

**U6 (hand derivation, checked exactly).** In M31's frame B(0) = e_y, A'(0) = -2 e_z, chi_2 = x y - h0 x z, W(0) = 2 g0.
The degree-(w-5) part of the syzygy (2) contains the stage-w coefficients only as W0 (-2 d_z T_(w-4) - d_y D_(w-4));
all other terms contain a coefficient of T or D of a lower stage. Degree 1 (T_1 = T_2 = 0 after the c-jets,
D_1 = D[0,0,1] z): -d_y D_2 - B_1.grad D_1 = 0 with B_1 = grad chi_2, whose x-coefficient is

    D[1,1,0] = h0 D[0,0,1]             (the h0 is the turning rate of B along the symmetry line).

Degree 2, coefficient of y^2: -3 D[0,3,0] - h0 D[0,0,1] - [y^2 z]chi_3 D[0,0,1] = 0 with [y^2 z] chi_3 = h0 - g0/4, so

    D[0,3,0] = -(8 h0 - g0)/12 D[0,0,1].

`u6.py` (`runs/u6_L10.txt`): both hold exactly on the un-normalised rows with the parameters symbolic (M62's fact
383be15b has the normalised rows, hence the factor 1 instead of -1/12).

**All redundant rows.** For every monomial x^i y^j z^k of degree w-5 with j + k even,

    R[i,j,k] := 2 (k+1) T[i,j,k+1] + (j+1) D[i,j+1,k]   lies in the ideal of the rows of the stages < w

(rows used as c-jet pivots count as 0). `u6.py`: every R[i,j,k] is free of the unknowns first appearing at stage w, at
every stage 5..10 (exact); at (h0, g0, s0) = (3, 5, 7) the relations of stages 6 and 7 reduce to 0 modulo the lower
stages (Singular over Q; stages 8, 9 timed out at 240 s each: `runs/u6_L10_deep.txt`). So every raw row of a low
stage "without a top unknown" that is redundant is redundant by (2); it is not always a multiple of D[0,0,1] (at
stage 7 the three other relations pair T[0,0,3] with D[0,1,2], T[2,1,0] with D[2,1,0], and D[0,2,1] with T[0,1,2] = 0).
Because each relation pairs one T-row with one D-row, CORE10's duplicate removal leaves exactly 18 - 4 - 9 = 5
polynomials at stage 9, and at stage 10 the 14 remaining polynomials satisfy 9 relations modulo I_9 (M51: 7 in I_9,
the rest of rank 5).

**U7.** Not derived. X39's canonical image (`swarm/X39/structure.md` (CF)) encodes the factors as H = h + 2s:
C_m = z^2 Im zeta^(m+1) - 2H z r^2 Re zeta^m and D_m = z^3 Re zeta^m - 6H z^2 y Re zeta^m + ..., so 2(h+2s) and
12(h+2s) are one coupling H between consecutive z-levels; the constant 8/3 is now exact in two engines (Sec. 1.4) but
has no hand proof.

**The dependent direction.** F = (2h+s) G - s SH is, in line coordinates, the variation
(delta a, delta Im m, delta s) = (-2 h0 phi, -s0 phi, s0 phi'), phi = X^n. In jet terms G and SH are the two
z-independent gradient perturbations of the pair (B, u) (SH = s(Re zeta^n) is delta u = -grad Im zeta^n), and the
second generation sees (delta B, delta u) = (alpha grad f, beta grad f) only through alpha s - beta (2h+s). It is
NOT the top part of an infinitesimal symmetry: a symmetry direction would be invisible at every generation, and F is
caught one stage later with pivot (8/3) h s f_xxxy (exact, stages 7-10). At s = 0 it is 2h G, the tangent to the
symmetric family along its free function a(X) (M27 Fact 1), which is invisible at the second and third generation
and is caught on non-symmetric jets only through q K's pivot and Omega_0. Reading (heuristic): F is the remnant for
s != 0 of the free function of the symmetric family, and the pivot h s measures how the strain removes that freedom
one stage late. It is not a reparametrisation of the line (that moves Re m) and not the dilation.

## 5. The symmetry question (item 5 of the brief)

Asked: is there a group action behind the monomial pivots that removes a parameter (so that (AX)(i) becomes a
two-parameter statement in the format of K67)?
- Excluded before this lane: diagonal weightings of CORE10, of M48's and M52's cores and of the raw export with the
  parameters weighted (rank 27 of 27); linear actions on (h0, g0, s0) other than uniform scalings (four drop planes in
  general position); uniform scalings by the Frobenius pattern of the stage-9 fibre (one prime, CLAIM); the
  continuous Euclidean and scaling symmetries are used up by the normal form (`PRIOR_ART.md`).
- Added here: the monomials have a source that is not a group action (Sec. 1.5): a triangular per-stage linear
  problem whose leading entries are single 2-jet entries. The same blocks contain the inhomogeneous entries
  g0 + 8m(h0+s0), g0 + 8m(2h0+s0) and (in the nr column) 768 h^2 g - 384 h g^2 - ... - 96 g, so no weighting of
  (h0, g0, s0) with k0 = 1 fixed makes even the linear top-level problem homogeneous; restoring the curvature k0
  restores the dilation weights (k0, h0, s0: 1; g0: 2), which is the scaling already used. The planes on which a
  top-level direction degenerates (s = 0, g = 0, h = 0, 2h + s = 0) are preserved only by (h, s, g) -> (lam h, lam s,
  mu g); X39's plane g - 4h + 4s = 0 (= 2 a'(0)) forces mu = lam.
- The dependent direction is not a symmetry (Sec. 4).
- Not excluded, and no candidate: nonlinear actions on the parameter space; symmetries of the stage-10 ideal that do
  not respect the stage filtration; lifts over extension fields. No reduced statement can be offered.
