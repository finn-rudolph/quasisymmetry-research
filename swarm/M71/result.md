Last updated 2026-11-22 14:15 by M71 (Claude Opus 5.5)

# M71 result: the trust base of Theorem 1 (M25's line system where Theorem 1 uses it)

Target lane (verification), Opus max, cores 8-11, no cluster. Brief: `MISSION.md` (scope as changed by the user on
22 Nov: Fact E in full in scope; 7a77245e to be split; M35's pressure case out of scope). Statements and proofs:
`theorem.md`. Second engine: `m71eng.py` (M71's own code; shares no code with `swarm/M25/` or `swarm/M31/qexp.py`).
All logs are `.txt` in `runs/` (in git); every script prints the sha256 of the stored files it reads.

## 0. Summary

- **Every step of M25 that Theorem 1 uses is now proved, with every computational step an exact symbolic identity in
  an independent engine.** No gap, no wrong coefficient, convention or factor was found.
- **(L13), the input of Lemma F, is an exact symbolic identity** (item 3): with all 30 jets of stage <= 7 at a general
  point as independent variables, after the fraction-free elimination of c_5(0), c_5'(0),
  Re, Im of aT^3 conj(aT) i (Delta T)_{1,0} = -(240^4/2) k^2 g^4 (T11_re, T11_im),
  Re, Im of aT^3 conj(aT) (Delta D)_{1,0} = 240^4 k^3 g^4 (D11_re, D11_im), Im E1 = -g R1, Re E1 = 0, identically.
  Only powers of k, g and constants were stripped (M27's statement holds). New detail: M25's `elim5` multiplies by
  aT^3 conj(aT) where aT^2 conj(aT) suffices, so T11, D11 carry an extra factor (a + i): harmless for real a.
- **(L13) is reproducible from git**: `regen/t13_stage6_m71.py` regenerates `stage6_real.pkl` byte-identically
  (sha256 d49b230d...2828); the five polynomials are dumped to `runs/L13_polys.txt` (sha256 d01b2f37...afa87).
- **Lemma 3 (a)-(c)**: (b), the gamma_3 dictionary, now has a hand proof from the 3-jet (`theorem.md` Sec. 3); (a), (b),
  (c) hold off shell (u = N/W, via M64) and are exact symbolic identities at a general point; qexp's (a, m, s) recipe is
  an exact symbolic x-series identity in all 52 qexp variables to x^9 (every jet of a stage-10 export).
- **Fact E** (item 4): necessity proved for every exporter call (Prop. N); **Fact E in full proved for every L** (Prop. E)
  by the principal symbol of T (4 g0 d_y^4 at an axis-type point; the holomorphic components are triangular in m
  with pivots (1/2) m(m-1)(m-2)(m-3) x 2 g0, which is M25 Prop. 2 (i) for all n). Rerun of the seven qexp calls behind
  the exact facts: dumps byte-identical to the certified files, pending [] everywhere, every pivot candidate exactly
  rational x g0, only powers of g0 stripped.

## 1. Item 1: Lemma 1 and Sec. 2.1

**Lemma 1 (a), (b), (c): proved.** M25's own proof (`swarm/M25/theorem.md` l. 47-62) is complete; I re-read it line by
line: (a) u(F) = -u(F) from [u, B] = 0, u.B = 1 and (B.grad)B = grad F/2; then u(G) = u(H) = 0, so the three gradients
are orthogonal to u: T = 0; grad F x grad G = W u (continuity on the closure of {W != 0}), div(W u) = 0 gives u(W) = 0 and
D = W u(W) = 0. (b) u := N/W: u.B = 1, u(F) = u(G) = 0, u(H) = T/W = 0, so [u, B] = nu u with nu = u(F) = 0;
div u = -D/W^2 = 0; uniqueness from u(F) = u(G) = 0, u.B = 1. (c) parities, det(D sigma) = 1. Independent sources:
M26 Prop. chionly (a) (`swarm/M26/stellarator_vacuum.tex` l. 1123-1160, full proof; referee_round3 M26: "proved in the
document. ACCEPTED" for the stage formulations); M64's off-shell identity W^2 [u, B] = T A', W^2 div u = -D
(`swarm/M64/REVIEW.md` v1, ACCEPTED, proved), which gives (b) directly. Evidence: proved (three written proofs).

**Sec. 2.1 (the harmonic expansion): proved** (`theorem.md` Lemma A). The expansion is the general sigma-odd harmonic
formal series near l: (Delta f)_{pq} = f_pq'' + 4(p+1)(q+1) f_{p+1,q+1} gives the recursion
f_{p+1,q+1} = -f_pq''/(4(p+1)(q+1)) and f_{m+j,j} = a_{m,j} f_{m,0}^(2j); sigma-odd = odd total normal degree; c_1 = 2 f_{1,0}
= B_y - i B_z on l; c_m^(j)(x0) has stage m + j. This is the model shared by qexp, e50 and M71's engine. Checks: M71's
chi from 30 symbolic jets is exactly harmonic and B_y - i B_z = c_1 to x^6 (`runs/symb_L13.txt`).

**Sec. 2.2 (gauge, invariants, i-free formulas): what Theorem 1 needs is proved** (`theorem.md` Lemma B: rotation about
l, scaling, translation; k, h, a, g, s, lambda, gamma_m invariant; T, D, W covariant; reduction to c_1(x0) = 1 at a
general point). The explicit V00, Om00 formulas of Sec. 2.2 are exact identities (`series_dict.py` A1: with gamma_3 from
Lemma 3 (b) they give -2gk(a + i), 2ikg; A3: with gamma_3 free they equal the Cartesian F_x (G_y + i G_z)(0), i W(0)). The
covariant derivative and the series machinery of `linesys.py` are not re-derived: they are implementation details of
the first engine, superseded for Theorem 1 by the Cartesian identity of item 3 (which does not use them).

## 2. Item 2: Lemma 3 to proof level

`theorem.md` Sec. 3. Verdicts:
- **(b), the gamma_3 dictionary: proved (new hand proof).** At c_1(x0) = 1 the 3-jet gives grad F(0) = 2 k0 e_x,
  G_y(0) = (5/2)k0^2 + (3/2)h0^2 - (3/2)k1 + 12 Re c_3, G_z(0) = -3k0h0 + h1/2 - 12 Im c_3, W(0) = -2k0 G_z,
  a0 = G_y/G_z, g0 = -G_z; this is (b).
- **(a): proved** (definitions; V = -i(N_y + i N_z); the same 3-jet computation). **(c): proved** (M26 Lemma third (d) with
  Lemmas nf, third (b); hand proofs, referee_round3 M26 spot-checked).
- **Off shell: proved.** M26's proofs use u.B = 1, u(F) = 0 and [u, B] = 0 at the point; for u = N/W the first two are
  identities and the third holds on l by M64's W^2 [u, B] = T A' and T = 0 on l (parity). So (a)-(c) hold for every odd
  harmonic chi with B, k, W != 0, and qexp's parametrisation is onto {W != 0} (needed by the existence-type facts, not
  by Theorem 1).
- **Symbolic checks (exact):** `symb_L13.py` (general point, 30 jets symbolic): the engine is parametrised by the line
  jets through (b) and recomputes k, h, g, a from the geometric definitions (W = 2kg b^6, aW = B_z N_y - B_y N_z, ...),
  u_c c_1 = 1 - ia as series, V00 = -2g0k0(a0 + i), W(0) = 2k0g0, r and t at 0, (E0) as series to x^3; negative control
  (-5 -> -4 in (b)) fails every a-dependent identity. Since the base point is general, the pointwise identities hold at
  every point, hence as identities of functions on l (all orders).
- **realvars.py's images** (lambda = k + ih, u_c c_1 = 1 - ia, Om00 = 2ikg, V00 = -2gk(a + i), 24 gamma_3 = ...): exact, as
  above and `series_dict.py` A1, A3.
- **qexp's parametrisation** (c_1 = (1 - ia)/m, (E0) for g, c_3 = gamma_3 c_1^2/conj c_1; M31 Sec. 1.1), implemented
  independently in `series_dict.py` B: chi built from it has geometric line data B_y - iB_z = c_1, a, u_c = m,
  W = 2kg b^6 (x^0..x^9) and strain s (x^0..x^8) **with all 52 qexp variables symbolic** (h0, g0, s0, a_2..a_13,
  s_1..s_13, nr/ni_2..13), and to x^10 / x^9 at exact random rationals (axis-type and general point, 3 seeds);
  negative controls ((E0) -4ks -> -3ks; (b) -5 -> -4) fail. `runs/series_dict_sym13.txt`. Stage 10 uses a_n, n_n with
  n <= 9 and s_j with j <= 7: covered symbolically; stage 11 (x^10 for a, m) only at rational points (x^10 symbolic
  ran out of 3 GB), but the pointwise proof covers all orders.
- **U = (1 - ia) m''/m (M27 (1.1))**: exact symbolic series identities: c_1 (u_c)'' = -ia'' + 2i lambda a' +
  (lambda^2 - lambda')(1 - ia), U m = (1 - ia) m'', m'/m = -ia'/(1 - ia) - lambda for m = u_c (`series_dict.py` A2).

## 3. Item 3: (L13), symbolic (the main item)

`theorem.md` Sec. 4 (Proposition L13), `symb_L13.py`, log `runs/symb_L13.txt` (41 checks, ALL OK, 0.2 s; also ALL OK
reading M25's original pkl). Done symbolically (not the fallback):
- Parametrisation by the line jets themselves, so the stored polynomials are read in the engine's variables without
  composition; the Cartesian T, D to total degree 3 have 3334 and 4142 terms.
- Pivots: T_{1,0}(0) = A c_5(0) + b0 with A = 120 i V00 = -i aT, no conj c_5 (M25 Prop. 2 (i), n = 1, pivot -120 V00 for
  Th = iT); [x]T_{1,0} = A c_5'(0) + A1 c_5(0) + b1 (block triangular); [w^3] T(0) = 840 i V00 c_7(0) + ... (n = 3).
- R1: Re E1 = 0, Im E1 = -g0 R1, E1 free of c_5, c_7 (R1's sign is that of the stored file; t13's `strip` drops the
  constant content, sign included).
- (Delta T)_{1,0}, (Delta D)_{1,0}: free of the stage-7 jets k5, h5, a4, g4, c_5''(0), c_7(0); monomials in
  (c_5, conj c_5, c_5') are 1, c_5, conj c_5, c_5', c_5 conj c_5 (per-variable degrees (1, 1, 1, 0) as in M25).
- The identities of the summary, for T11_re, T11_im, D11_re, D11_im; negative controls (one coefficient + 1 in each
  stored polynomial) detected. After the substitution D11 involves k4 but not h4, T11 neither (M25 Prop. 5 (a)).
- Equivalent form on T_{1,0}(0) = [x]T_{1,0} = 0: T11 = -2i k^2 (a + i)^2 (1 + a^2) (Delta T)_{1,0},
  D11 = k (a + i)^2 (1 + a^2) (Delta D)_{1,0} (T11 = T11_re + i T11_im). This confirms the prior check's factors exactly.
- Gauge reduction: `theorem.md` Lemma B (rotation about l and scaling of chi put c_1(x0) = 1; k, h, a, g invariant; T, D
  covariant; the base point stays general, a0 free).
- Reproducibility: `regen/t13_stage6_m71.py` (a copy of `swarm/M25/t13_stage6.py` whose only change is the output path,
  `swarm/M71/runs/stage6_real.pkl`; log `regen/t13_stage6_m71.txt`) gives a byte-identical pkl (sha256
  d49b230d6ac3eaa654414075da7bddd9ab287b4112da5fc56f07cab2cd6a2828); `dump_L13.py` writes `runs/L13_polys.txt`
  (sha256 d01b2f37ca44c992bc3e4bbe8fdcea33604523e55a1705539ed34b46901afa87, 244 KB, reader `l13io.py`; round trip exact,
  `runs/dump_L13.txt`). Facts can cite the .txt; the pkl stays git-ignored.
- R1 has a second symbolic check in other coordinates: `prior/symb_R1.py` (c-jets as variables, the stored R1 composed
  with the geometric line jets computed with 1/k0, 1/g0; `prior/symb_R1.txt`, ALL OK).
- Finding (not an error): the minimal fraction-free multiplier is A^2 conj(A); M25's `elim5` uses the per-variable bound
  aT^3 conj(aT), so the stored T11, D11 are Re, Im of (a + i) times the minimal numerator (up to real factors). For real a
  nothing changes; a complex-parameter statement built on (L13) would see a spurious a = -i.

## 4. Item 4: Fact E

`theorem.md` Sec. 5.
- **Necessity (Prop. N): proved.** Every raw condition of every qexp call is rational x g0^e x (a Q[variables][1/g0]-
  combination of the Cartesian Taylor coefficients of T, D), and vanishes on the adapted data of every solution
  (qexp's chi = the solution's Taylor polynomial by Lemma A, Lemma 3, (1.1)). Only the unit property of the pivots is
  used. The same for e50 (its D[1,1,0] partner is a unit times D[0,0,1], M62 v7 / M64 v5). This closes Fact E for
  Theorem 1 and every unit-ideal (nonexistence) fact.
- **Stripped contents, per call (exact):** `factE_calls.py`, `runs/factE_calls.txt` (31 s): qexp (sha256 8c026667,
  unchanged since before every certificate) rerun for CORE10 (10, sym, sym, sym), (10, 1, -2, 3/2), (9, sym, sym, 0, n2z),
  (9, 0, sym, 0, n2z), (9, sym, *-16, 0, n2z), (10, sym, *-16, 0, n2z), (10, sym, sym, 0): fresh dumps byte-identical to
  i3_L10 (d098f96d), iib_L9 (e33a5917), iib_h0_L9 (71df1c96), iib_A_L9 (bccb797f), iib_A_L10 (0a93ee55), iia_L10
  (589e1d85); every condition = rational x unit^e x row, e in {-3, ..., 2}; nothing else stripped.
- **Fact E in full (Prop. E): proved, for every L.** Lemma S: at stage w the top unknowns enter [T]_{w-4}, [D]_{w-4}
  only through the principal symbols 2W0 (u0.grad)(B0.grad)^3 and 2W0 (u0.grad)((B0 x grad F0).grad)(B0.grad)^2
  (4 g0 d_y^4 and -8 g0 d_y^3 d_z at an axis-type point). Lemma R: (u0.grad)(B0.grad)^3 is injective on the top
  unknowns (holomorphic components triangular in m, diagonal (1/2)(1 - i a0) m(m-1)(m-2)(m-3)). So each stage block is
  g0 x (rational matrix of full column rank); qexp's greedy elimination solves every unknown at its stage with
  pivots rational x g0, and the raw conditions with the solved formulas are equivalent to all conditions (g0 != 0).
  Checks: `factE_symbol.py`, `runs/factE_symbol.txt`: Lemma S symbolically at a general point for stages 5, 6, 7
  (T and D); full column rank at stages 5..15 for a0 = 0, 3/7, -5/2; and in `runs/factE_calls.txt` every pivot
  candidate qexp examined in the seven calls is exactly rational x g0^1 (x h0 on the line; rational at numeric g0),
  never a non-unit, pending [] at every stage: the prediction of Lemma S.
- With Lemma 3 off shell: the raw-condition variety (g0 != 0) is exactly the set of chi-only stage-L jets at axis-type
  points in normal form, in qexp's coordinates. That is what the existence-type facts (stage-9 covers, E_T points,
  "fails at stage 9" CLAIMs, X40's closure) need. Not claimed: that such a jet extends to a solution.

## 5. Item 5: verdict table and graph proposal

Users: T1 = Theorem 1 [c288533e] (through M27 Theorem A, Lemma F); A0 = M34's Lemma F0 / Theorem A0 [881d8f5d] (reads
(L13) only); X = exact (AX) facts through qexp/e50 (Fact E necessity, the model); E = existence-type facts (Fact E in
full); P = M35's pressure system [992e4afc] (reads R1 for its vacuum limit); C = X40's e6dbe69f (the harmonic
elimination of Prop. 2, per-stage c-jet pivots); G = M27's engine [c708dfbd] (linesys at stages <= 10, CLAIM facts);
L = Theorem L / (P_G), (U), (S) (superseded for Theorem 1 by Theorem A; inputs of Theorem B [0aaac2d6]).

| M25 step | Used by | Verdict | Evidence, files |
|---|---|---|---|
| Lemma 1 (a) T = D = 0 on solutions | T1, A0, X, P | proved | M25's proof (re-read), M26 Prop. chionly (a), M64 v1 |
| Lemma 1 (b) u = N/W, uniqueness | T1 (analyticity, anti-invariance), E | proved | same; M64's identity gives it off shell |
| Lemma 1 (c) parities | T1, all | proved | M25 l. 61-62 (det D sigma = 1) |
| Sec. 2.1 harmonic expansion | T1, X, E, C, G | proved | `theorem.md` Lemma A; `runs/symb_L13.txt` (harmonic, c_1 = B_y - iB_z) |
| Sec. 2.2 gauge reduction | T1 | proved | `theorem.md` Lemma B |
| Sec. 2.2 V00, Om00 formulas | (L13)'s derivation in linesys | exact | `runs/series_dict_sym13.txt` A1, A3 |
| Sec. 2.2 covariant d/dx, Lam, J, V machinery | linesys only (G, M25's own runs) | not re-derived (superseded for T1 by item 3) | t2_validate (degree <= 1, round 3) |
| Prop. 2 "T = D = 0 => all components vanish" | T1 | trivial | - |
| Prop. 2 (i) pivot, n = 1 | T1 (gamma_5 elimination in (L13)) | exact (symbolic) | A = 120 i V00, `runs/symb_L13.txt` |
| Prop. 2 (i) pivots, all n (axis-type points) | E, C | proved (new: Lemmas S, R) | `theorem.md` Sec. 5; n = 1, 3 symbolic; rank to stage 15, `runs/factE_symbol.txt` |
| Prop. 2 (ii): the "iff" (differential ideal), stage and linearity claims for all generators | G, L | top-stage linearity proved (Lemma S); the rest not re-read | M25 tower.py assertions (stage <= 9, not rerun) |
| Prop. 2 Count | L (M64 for strata) | not re-read; level 1 automatic part = Re E1 = 0 (exact) | M64 Sec. 4, v5 |
| Lemma 3 (a) | T1, X, E | proved | hand (`theorem.md` Sec. 3) + symbolic |
| Lemma 3 (b) gamma_3 dictionary | T1 (real form of (L13); qexp's c_3), X, E | proved (new hand proof) | `theorem.md` Sec. 3 + symbolic, `runs/symb_L13.txt` |
| Lemma 3 (c), (E0), strain | T1 (Lemma F, (AX) meaning), X, E | proved | M26 Lemma third + off shell via M64; symbolic + series to x^9 |
| M27 (1.1), U = (1 - ia) m''/m | T1 (Lemma F's variables) | exact (symbolic) | `runs/series_dict_sym13.txt` A2 |
| Prop. 4 (a): E1 = -i g R1, Re E1 = 0, R1 free of stage 5 except a'' | T1, A0, P | proved (exact symbolic identity) | `theorem.md` Prop. L13 (a) |
| Prop. 4 (a): the displayed S1 (48 terms), (E1) 2k^2 g s' = S1 | L, (U), (S) analyses | not used by T1; exact (R1 = -2(2k^2 g s' - S1) identically) | Sec. 5.2, `runs/props45.txt` |
| Prop. 4 (b) zero-strain identity | L ((S) branch) | not used by T1; exact | Sec. 5.2, `runs/props45.txt` |
| T11/D11 construction (gamma_5, gamma_5' elimination, factors stripped) | T1, A0 | proved (exact symbolic identity) | `theorem.md` Prop. L13 (c); `runs/symb_L13.txt`; `runs/L13_polys.txt` |
| Prop. 5 (a)-(c): g''', k'''' pivots, CA, no second condition, 12-dim phase space | L, (P_G) analysis | not used by T1; exact up to M25's normalising monomials in k | Sec. 5.2, `runs/props45.txt` |
| Umbilic remark (rank 3 at h = 0) | L ((U)) | not used by T1; not re-read | M25 t31, t35 |
| Sec. 6 Theorem L | Theorem B [0aaac2d6] (via M26) | not used by T1; not re-read | referee_round3 M25, M26 |

### 5.1 Graph proposal

**Split of [7a77245e] (the user's decision, 22 Nov), two statements:**
1. *M25's line system, the part Theorem 1 uses (M71).* For a sigma-odd harmonic chi near the symmetry line l:
   (Lemma 1) on {W != 0} the witness system E is equivalent to Delta chi = 0, T = 0, D = 0, with the unique witness
   u = N/W, anti-invariant; (Sec. 2.1) chi has the harmonic expansion in c_1, c_3, ...; (Lemma 3) at every point of l
   with B, k, W != 0 the line functions satisfy (a) u_c c_1 = 1 - ia, V00 = -2gk(a + i), Om00 = 2ikg, (b) the gamma_3
   dictionary, (c) the r, t formulas and (E0), for u = N/W whether or not chi solves E; (M27 (1.1)) U = (1 - ia) m''/m;
   (Prop. L13) at every such point the level-1 coefficient E1 = D_{1,0} + 2k i T_{1,0} satisfies Re E1 = 0,
   Im E1 = -g R1, and after the elimination of c_5, c_5' from T_{1,0} = T_{1,0}' = 0 the level-3 coefficients satisfy
   Re, Im of aT^3 conj(aT) i (Delta T)_{1,0} = -(240^4/2) k^2 g^4 T11 and aT^3 conj(aT) (Delta D)_{1,0} = 240^4 k^3 g^4 D11
   (aT = 240 kg(a + i)), with R1, T11, D11 the polynomials of `swarm/M71/runs/L13_polys.txt`; hence (L13) holds on every
   segment of l where a solution has B, F', W != 0. Evidence: proved (hand proofs; every computational step an exact
   symbolic identity in a second engine, `swarm/M71/theorem.md` Sec. 1-4, `runs/symb_L13.txt`,
   `runs/series_dict_sym13.txt`). The referee could grade it ACCEPTED.
2. *M25's line system, the rest.* Prop. 2 (ii) beyond the top-stage linearity (the formal "iff" for the differential
   ideal, the stage assertions of all generators, the Count), the umbilic remark, Sec. 6 (Theorem L), and the series
   machinery of Sec. 2.2 (covariant derivative, Lam, J, V) as implemented in `linesys.py`. Status unchanged: accepted
   in outline (referee_round3 M25). Users: Theorem L / Theorem B's inputs, M27's engine (pjet2), M25's slices.
   Prop. 4 (a)'s S1 form and (E1), Prop. 4 (b) and Prop. 5 (a)-(c) are now exact identities on the certified (L13)
   (Sec. 5.2); the referee may attach them to statement 1 (as consequences) or keep them here with an exact grade.
   Prop. 2 (i) for all n (the pivots) is proved by M71 Lemmas S, R; it belongs with Fact E (below) or as a third small
   fact "pivots of the line system at axis-type points (all stages)".

**[c288533e] Theorem 1.** Its footing "M25's line ODEs, accepted in outline" becomes statement 1 above (proved). With
Theorem A (ACCEPTED as an implication, referee_round3 M27) and X40 v13 (ACCEPTED), the referee could upgrade Theorem 1 to
"proved as an implication from (AX) at finite stages" with grade ACCEPTED (no "in outline" left in its footing from M25;
M22 Prop. 2 / Cor. 3 and M24 Lemmas N, K are as before). The same footing serves Theorem A0 [881d8f5d] (Lemma F0 reads
(L13) only) and Theorems A0^(2), A0^(M).

**[8da8c3b8] qexp, Fact E.** "Fact E in outline" can become: necessity proved for every call (Prop. N); Fact E in full
proved for every L (Prop. E, Lemmas S, R), with the per-call logs as checks. The remaining trust in an exact (AX) fact
is then qexp's code (read in Prop. N/E; equal to e50 polynomial by polynomial, M62) and the reductions after the export.

### 5.2 Props. 4 and 5 (not used by Theorem 1), exact on the certified (L13)

`props45.py` (own code; Laurent variables 1/k, 1/g; reads `runs/L13_polys.txt`), log `runs/props45.txt`, ALL OK
(18 checks, 0.6 s). Exact algebra, so these hold exactly once (L13) does (Sec. 3):
- Prop. 4 (a): R1 has no stage-5 jet but a'', linearly, coefficient -2k^2 g (stored sign); with s from (E0),
  R1 = -2 (2k^2 g s' - S1) identically, S1 exactly the displayed 48-term polynomial; control (k'' term dropped) detected.
- Prop. 4 (b): S1|_(s=0) = 2k^2 (8kh + g) U_im - 4k^2 (5k^2 + 4h^2 + ga - 4k') U_re with a', a'' from (E0) at s = 0,
  identically; control (4k' -> 3k') detected.
- Prop. 5, after a'' from R1 = 0, a''' = (a'')', a' from (E0): (a) T11 contains of the stage-6 jets only g''',
  dT11_im/dg''' = -a dT11_re/dg''', dT11_re/dg''' = const s g a (1 + a^2) k^3; D11 contains k'''' and g''' but not h'''',
  2a dD11_im/dk'''' = (1 - a^2) dD11_re/dk'''', dD11_re/dk'''' = const g (1 + a^2) h a^2 k^3; (b) a T11_re + T11_im =
  const k^(-1) g (1 + a^2) x CA with CA irreducible of 911 terms, linear in (k''', h''', g''), dCA/dh''' = const
  (1 + a^2) h a^2 k^5, dCA/dk''' = const a (1 + a^2) k^3 (9k^3 a + 8kh^2 a + 2kga^2 + 8k^2 h - 8kk'a + 3hga),
  dCA/dg'' = k^2 x (48 terms); (c) (a^2 - 1) D11_re + 2a D11_im is k''''-free and its fraction-free elimination of g'''
  with T11_re is const s a^2 (1 + a^2)^2 g^2 k^2 x CA: no second condition. All as M25 states, except that M25's
  normalisation carries one more power of k in the factors of (a) and (c) (M25's t14-t16 multiply by powers of k;
  immaterial for k != 0).

## 6. What failed, open ends

- Nothing failed. The symbolic route was not walled (T, D to degree 3 with 30 symbolic jets: 0.2 s), so the fallback
  (samples + code read) was not needed.
- The x-series check of qexp's recipe with all variables symbolic stops at x^9 (x^10 ran out of 3 GB); x^10 is covered at
  exact rational points and, for all orders, by the pointwise proof.
- Not re-read (not used by Theorem 1): Prop. 2 (ii) beyond the pivots and the top-stage linearity, the Count, the
  umbilic remark, Theorem L. Props. 4 (b) and 5 were checked (Sec. 5.2).
- No cluster requests.

## 7. What this says about the structure (graded)

- (exact) The level-1 and level-3 content of the line system that Lemma F uses is kinematic plus the principal symbol:
  Lemma 3 holds off shell, and the only non-kinematic input is "T = D = 0". Nothing in (L13) depends on M25's series
  machinery; an engine that knows only the Cartesian definitions reproduces it.
- (proved) At an axis-type point the principal symbol of T is 4 g0 d_y^4 (u0 parallel to B0), so the c-jet elimination
  is the same universal triangular system at every stage, with pivots 2 g0 m(m-1)(m-2)(m-3) and constant coefficients
  (every coefficient qexp ever meets is rational x g0). This is why qexp needs only the unit g0, and part of why
  CORE10's pivots are monomial (K42, M64's "single 2-jet leading entries").
- (heuristic) The extra (a + i) in T11, D11 suggests that M25's real forms were never meant for complex a; any future
  complexified use of (L13) should first divide by (a + i).

## 8. Ideas and observations for `rounds/R10/IDEAS.md`

- I-a (suggested, out of scope here): the same symbolic Cartesian identity for M35's line system with pressure
  [992e4afc] (Theorem A_p's footing); `m71eng.py` needs B = grad chi replaced by the pressure fields of M35's (S); the
  line-jet parametrisation trick (parametrise by the line functions, not the c-jets) should keep it small.
- I-b: the Count of Prop. 2 from M64's syzygy: one D-condition per level, the others automatic, as an all-stage
  statement (the degree-0 part is Re E1 = 0, exact here).
- I-c: `m71eng.py` as a second engine for M27's engine (pjet2, [c708dfbd]): at a general point with all jets symbolic it
  computes T, D to degree 3 in 0.2 s; degree 5 (level 5, nominal stage 9) may be feasible symbolically or at exact
  rational points, which would put M27's CLAIM-level facts on a second engine.
- I-d: Lemma S at a general (non-axis) point gives the pivot structure for all stages there too (diagonal
  (1/2)(1 - i a0) m(m-1)(m-2)(m-3) x 2W0); an exporter at general points (P_G-type statements) inherits Fact E in full.
- Observation (unexplained, minor): T11_re, T11_im, D11_re, D11_im are each irreducible over Q (t13's factorisation,
  `regen/t13_stage6_m71.txt`); nothing uses it.

## 9. Files (all in `swarm/M71/`; rerun everything with `bash swarm/M71/rerun.sh`, about 2 minutes, < 3 GB)

- `theorem.md`: Lemma A (Sec. 2.1), Lemma B (gauge), Lemma 3 with proofs (new hand proof of (b)), Proposition L13,
  Fact E (Prop. N, Lemmas S, R, Prop. E).
- Engine: `m71eng.py` (graded truncated polynomials in x, y, z over Q[jets]; harmonic chi from c_m series; Cartesian
  B, F, G, H, N, W, T, D; series helpers). Shares no code with M25 or M31.
- Item 3: `symb_L13.py` -> `runs/symb_L13.txt`; `--bad-dict` -> `runs/symb_L13_baddict.txt`; `regen/t13_stage6_m71.py`
  -> `regen/t13_stage6_m71.txt` (and the git-ignored `runs/stage6_real.pkl`); `dump_L13.py`, `l13io.py` ->
  `runs/L13_polys.txt`, `runs/dump_L13.txt`.
- Item 2: `series_dict.py` -> `runs/series_dict_sym13.txt`.
- Item 4: `factE_calls.py` -> `runs/factE_calls.txt`; `factE_symbol.py` -> `runs/factE_symbol.txt`.
- Sec. 5.2: `props45.py` -> `runs/props45.txt`.
- Prior-art check (first test): `PRIOR_ART.md`, `prior/` (cart_L13 at 5 seeds, symb_R1, symb_probe, degrees).
