Last updated 2026-11-22 14:44 by the referee of M71 (Claude Opus 5.5)

# Review of M71 (trust base of Theorem 1: M25's line system where Theorem 1 uses it; Fact E in full)

Referee: Opus 5.5, fresh context, cores 8-11, under `ulimit -v 3 GB`. Rules: `rules/REFEREE.md`, `rules/COMMON.md`.
Read in full: M71's `MISSION.md`, `PRIOR_ART.md`, `result.md`, `theorem.md`, `NOTES.md`, every script of the lane
(`m71eng.py`, `symb_L13.py`, `series_dict.py`, `factE_calls.py`, `factE_symbol.py`, `l13io.py`, `dump_L13.py`,
`regen/t13_stage6_m71.py`; `props45.py` in outline). Read against the sources: `swarm/M25/theorem.md` (all),
`swarm/M25/t13_stage6.py`, `swarm/M27/theorem.md` Sec. 0-3, `swarm/M31/qexp.py` (all), `swarm/M26/stellarator_vacuum.tex`
(Lemmas A, linefn, nf, third, Cor. uF, Prop. base, Cor. killing), `swarm/X40/REVIEW.md` v13, referee_round3 sections
M22, M24, M25, M26, M27, M31, M34, X27, facts 7a77245e, c288533e, 8da8c3b8, 881d8f5d, da8faea6, f24e9594, 6394de0d.

**Reruns.**
- `bash swarm/M71/rerun.sh` on a scratch copy made by `git archive` of HEAD 4bb228c, plus three local files that are not
  in git (M25's git-ignored `stage6_real.pkl` for the `--pkl` line; `swarm/M31/runs/i3_L10.json` and `iia_L10.json`,
  over 2 MB, for the hash comparison of `factE_calls.py`): **1 min 41 s, every line ALL OK** (the `--bad-dict` control
  prints FAILED, as it must). The regenerated `stage6_real.pkl` has sha256 d49b230d...2828 (= M25's), and
  `runs/L13_polys.txt` d01b2f37...afa87 (= the committed file). All seven qexp dumps are byte-identical to the stored
  ones (d098f96d, e33a5917, 71df1c96, bccb797f, 0a93ee55, 589e1d85; M43's point call has no stored file).
- Referee's own checks (`swarm/M71/review/`; sympy only, no code from M25, M31 or M71; logs `.txt`):
  - `ref_cart_L13.py` (log `ref_cart_L13.txt`, 2 s): (L13) against a direct Cartesian computation parametrised by the
    c-jets (not by the line jets, as M71 does): random rational c_1 (to x^6), c_3, c_5''(0), c_7(0); c_5(0), c_5'(0)
    solved from T_{1,0}(0) = [x]T_{1,0} = 0; line jets computed from their geometric definitions; stored polynomials
    read by an own parser. 20 seeds, 10 of them with a general c_1(0) != 1 and Lemma B's gauge factors: Re E1 = 0,
    Im E1 = -g0 R1, E1 free of c_5(0), T11 = -2i k^2 (a + i)^2 (1 + a^2) (Delta T)_{1,0}, D11 = k (a + i)^2 (1 + a^2)
    (Delta D)_{1,0}: ALL OK; control (factor dropped) fails.
  - `ref_lemma3b.py` (log `ref_lemma3b.txt`, 2 s): every displayed line of the hand proof of Lemma 3 (b) and of
    V00 = -2 g0 k0 (a0 + i), symbolically in (k0, h0, k1, h1, c_3(0)): ALL OK; control (-5 -> -4) fails.
  - `ref_qexp_rows.py` (log `ref_qexp_rows.txt`, 2 s): qexp's raw rows (no c-jet solved) at stages 5-11 equal the
    Taylor coefficients of degree w - 4 of the Cartesian T, D of the chi built from M31's recipe, implemented here, at
    3 random rational points per stage (all qexp variables, c-jets included; 714 coefficients, 0 mismatches); control
    (-5 -> -4 in the gamma_3 dictionary) gives 12 of 12 mismatches.

## Verdicts

1. **Lemma 1 (a)-(c) of M25** (on W != 0: E <=> Delta chi = 0, T = 0, D = 0; unique witness u = N/W; parities).
   Read M25's proof (`swarm/M25/theorem.md` l. 42-60) line by line here: complete and correct ((a) u(F) = -u(F) from
   [u, B] = 0, u.B = 1, (B.grad)B = grad F/2; N = W u by continuity; D = W u(W) = 0. (b) [u, B] = nu u with
   nu = u(F) = 0; div u = -D/W^2. (c) det D sigma = 1). Independent: M26 Prop. chionly, M64 v1 (off-shell identity).
   **ACCEPTED (proved).** File: `swarm/M71/result.md` Sec. 1.

2. **Lemma A (M25 Sec. 2.1, the sigma-odd harmonic expansion) and Lemma B (gauge reduction to c_1(x0) = 1)**
   (`theorem.md` Sec. 1-2). Read: the recursion f_{p+1,q+1} = -f_pq''/(4(p+1)(q+1)) gives a_{m,j}; c_m^(j)(x0) occurs
   only in total degree m + j (stronger than "first", used in Lemma S); the scalings mu^-2, -3, -4, -5, -6, -9, -11 of
   F, G, H, N, W, T, D and the rotation e^(-i(p-q) theta) of the w^p wbar^q components are right. The gauge factors are
   confirmed independently at 10 seeds with c_1(0) != 1 (`ref_cart_L13.py`). **ACCEPTED (proved).**

3. **Lemma 3 (a)-(c), off shell, with the new hand proof of (b); the bijection Phi** (`theorem.md` Sec. 3). (b): every
   line re-derived symbolically (`ref_lemma3b.py`). (a): u_c c_1 = u.B - i (B_z u_y - B_y u_z) and V = -i (N_y + i N_z):
   correct. (c): M26 Lemma third (d) with Lemmas nf, third (b); its proof uses u.B = 1, u(F) = u(G) = 0 near the point
   and [u, B] = 0 at the point (M71 omits u(G) = 0 from the list; it holds identically for u = N/W too), and
   [u, B] = 0 on l off shell follows from M64's W^2 [u, B] = T A' and T = 0 on l. The off-shell (E0), r, t are also exact
   symbolic identities at a general point (`runs/symb_L13.txt`). Phi (line jets -> c-jets) is stage-triangular with the
   blocks stated; with "geometric line jets o Phi = id" (symbolic) and W(0) = 2 k0 g0(c) (hand; `series_dict.py` A3 with
   gamma_3 free) it is a bijection onto {c_1(0) = 1, k0 W(0) != 0}. The c-parametrised check `ref_cart_L13.py` tests
   the other composition directly. **ACCEPTED (proved).** Wording error in the definition of t: Errors 1.

4. **M27 (1.1), U = c_1 (u_c)'' = (1 - i a) m''/m, and Sec. 2.2's V00, Om00 (realvars' images).** Exact symbolic
   identities (`series_dict.py` A1-A3, rerun); (1.1) also has M27's one-line proof. **ACCEPTED (exact).**

5. **qexp's (a, m, s) recipe** (c_1 = (1 - i a)/m, (E0) for g, (b) for gamma_3, c_3 = gamma_3 c_1^2/conj c_1): exact
   symbolic x-series identity in all 52 qexp variables to x^9 (s to x^8), and at rational points to x^10 (`series_dict.py`
   B, rerun). Judgement on x^10: a stage-L export needs c_1 to X^(L-1) and c_3 to X^(L-3) (`qexp.py` `line_series`),
   so every exact fact (L <= 10) is inside the symbolic range; for all orders the argument is the hand proof (Lemma 3,
   (1.1) hold as identities of functions on l), and the series checks only test the implementation, for which the
   points at x^10 suffice. New here: qexp's own raw rows equal the Cartesian Taylor coefficients of T, D of the recipe's
   chi at stages 5-11 (`ref_qexp_rows.py`, sample points), so qexp's code computes what Prop. N assumes.
   **ACCEPTED (exact; the x^10 points are a check, not a proof, and none is needed).**

6. **Proposition L13 (a)-(d), the input of Lemma F** (`theorem.md` Sec. 4; `symb_L13.py`, 41 checks). With all 30 jets
   of stage <= 7 at a general point as independent variables (k0..k5, h0..h5, a0..a4, g0..g4, c_5(0), c_5'(0),
   c_5''(0)/2, c_7(0); the script prints them): Re E1 = 0, Im E1 = -g0 R1, E1 free of c_5, c_7; T_{1,0}(0) = A c_5(0) + b0
   and [x]T_{1,0} = A c_5'(0) + A1 c_5(0) + b1 with A = 120 i V00, no conjugates; the stage-7 jets drop out of
   (Delta T)_{1,0}, (Delta D)_{1,0}; after the fraction-free substitution c_5(0) = N0/A, c_5'(0) = N1/A^2 (checked by hand:
   the unique solution) Re, Im of aT^3 conj(aT) i (Delta T)_{1,0} = -(240^4/2) k^2 g^4 (T11_re, T11_im) and Re, Im of
   aT^3 conj(aT) (Delta D)_{1,0} = 240^4 k^3 g^4 (D11_re, D11_im), identically; one-coefficient controls fail. Code read:
   the real/complex conversion of (c_5, conj c_5, c_5'), the elimination and the Re/Im bookkeeping (QT = (Im Psi_T,
   -Re Psi_T)) are right. Independent third check at 20 seeds (`ref_cart_L13.py`), also confirming the monomials 1, c_5,
   conj c_5, c_5', |c_5|^2. (d) is correct: on T = D = 0 the solution for c_5(0), c_5'(0) is unique (A != 0 for real a),
   and the multiplier aT^3 conj(aT) = (240 k g)^4 (a + i)^2 (1 + a^2) is non-zero for real a, k g != 0.
   - **Only powers of k, g and constants are stripped**: R1 = -Im E1/g, T11 and D11 carry k^2 g^4, k^3 g^4. This is
     exactly M27's text (Sec. 0: "only powers of k and g were removed ... no condition on a"; Theorem A's proof: "removing
     the factors g, k^2 g^4, k^3 g^4 respectively, and nothing else"). M25's `strip` would also remove monomials and
     (1 + a0^2) if present (`t13_stage6.py`); the identity shows none was.
   - **The extra factor (a + i)** (M25's `elim5` multiplies by aT^3 conj(aT), aT^2 conj(aT) would do): harmless where
     (L13) is used. Lemma F, M27's Fact 1, M34's Lemma F0 (through M34's Lemma 1, by continuity from g != 0) and X40 use
     (L13) only as real polynomials that vanish on solutions with real a; necessity needs only that the multiplier is
     non-zero at real a, and all later algebra (Lemma F's table, Fact 1) is done on the stored polynomials themselves.
     Only a complexified use (a = -i) would see a spurious zero; none exists.
   **ACCEPTED (exact symbolic identity in an independently written engine, with a written reduction to it; proved).**

7. **(L13) reproducible from git.** `regen/t13_stage6_m71.py` differs from `swarm/M25/t13_stage6.py` only in the output
   path (diffed); rerun from a `git archive` copy: pkl byte-identical (d49b230d...), dump `runs/L13_polys.txt`
   (d01b2f37..., 244 KB, in git), round trip exact. **ACCEPTED.** Facts now cite the `.txt`.

8. **Proposition N (Fact E, necessity)** (`theorem.md` Sec. 5): every raw condition of every qexp call is rational x
   unit^e x a Q[variables][1/g0]-combination of the Cartesian Taylor coefficients of T, D, and vanishes at the adapted
   data of every solution at an axis-type point (with B, F', W != 0). Read against `qexp.py` (`solve_stage`,
   `unit_inverse`, `canon`, `clear_z`, `primitive`): a solve step is f2 - (A/cf) f with cf a unit; duplicates and zero
   rows are dropped (harmless); nothing else is removed. Step (1) uses Lemma 3 (a)-(c), (1.1) and the dilation to
   k0 = 1; qexp's rows are the Taylor coefficients (verdict 5). Per-call logs rerun (`runs/factE_calls.txt`): only
   powers of the unit stripped, e in {-3, ..., 2}. The e50 sentence rests on M62 v7 / M64 v5 (not re-checked).
   **ACCEPTED (proved).**

9. **Lemmas S, R and Proposition E (Fact E in full); M25 Prop. 2 (i) for all n.** Lemma S: in a degree-(w - 4)
   coefficient a stage-w jet can enter only through a fourth derivative of chi_w with every other factor at degree 0
   (each jet lives in one degree, verdict 2), so the T-part is 2 W0 (u0.grad)(B0.grad)^3 chi_w and the D-part
   2 W0 (u0.grad)((B0 x grad F0).grad)(B0.grad)^2 chi_w (order-4 terms of H = B.grad G and of grad W): correct. Lemma R:
   pure holomorphic components x^(w-m) w^(m-4) see c_{m,w-m} with diagonal (1/2)(1 - i a0) m(m-1)(m-2)(m-3) and only
   smaller m otherwise (the antiholomorphic halves have wbar-degree >= 5): correct, for every real a0. Prop. E: at an
   axis-type point in normal form every coefficient of a top unknown is rational x g0 (rational x h0 on g0 = c h0,
   rational at numeric g0), row operations keep this, and full column rank survives in every Schur complement, so
   qexp's greedy loop solves every unknown at its stage (pending []) and the raw conditions with the solved
   expressions are equivalent to all conditions; with Lemma 3 off shell the raw variety is the set of chi-only jets in
   qexp's coordinates. Checks rerun (`runs/factE_symbol.txt`, `runs/factE_calls.txt`: every pivot candidate is
   rational x unit^1, rational at numeric g0; no non-unit met). The same lemmas give **M25 Prop. 2 (i) for all n at
   every point of l with B, k, W != 0**: the w^n component of T contains (n+4)(n+3)(n+2)(n+1) 2 W0 (1 - i a0)/2
   c_(n+4) = i V00 (n+4)...(n+1) c_(n+4) (for Th = iT: -(n+4)...(n+1) V00, M25's pivot) and no conj c_(n+4) (computed
   here; n = 1, 3 agree with `symb_L13.py`'s 120 i V00, 840 i V00; M71's table says "axis-type points" only, Errors 4).
   **ACCEPTED (proved).**

10. **Independence of `m71eng.py` (K57).** Its imports are `math`, `fractions` and python-flint; the scripts built on
    it read M25's output only as stored polynomials (hash printed). Shared with M25 and qexp: python-flint, the model
    (the Sec. 2.1 formula, re-derived as Lemma A) and the definitions of B, F, G, H, N, W, T, D; the parametrisation
    uses Lemma 3 (b) as the definition of c_3, but then recomputes the geometric line data, so it is checked, not
    assumed. The elimination is a 2 x 2 complex linear solve written independently. The library is covered by the
    referee's sympy checks (verdicts 3, 5, 6). **ACCEPTED as a second engine in the sense of K57** (independently
    written; not a second elimination of M25's whole tower, which is not used).

11. **Statement 1 of the split: "M25's line system: the part Theorem 1 uses (M71)"** [0daabb1d] (Lemma 1; Sec. 2.1-2.2
    harmonic expansion and gauge; Lemma 3 (a)-(c) off shell with (1.1) and the single strain component on solutions;
    (L13) with its exact multipliers, from `swarm/M71/runs/L13_polys.txt`). By verdicts 1-7 and 12 (the single strain
    component). **ACCEPTED (proved; every computational step an exact symbolic identity in a second engine, with a
    third check at sample points).**

12. **Theorem 1 [c288533e]: what its proof uses, and its grade.** M27 Theorem A's proof (l. 170-181) with X40 v13 uses
    from M25: Lemma 1 (a), (b) (T = D = 0, the witness u = N/W, analyticity, anti-invariance), Lemma 3 with Sec. 2.1-2.2
    and (1.1) (the line functions, a(x0) = 0 at an axis-type point, (E0), U), (L13) on I, and for the exact (AX) facts
    Fact E's necessity (Prop. N). These are M71's list. It also uses two statements on the line that M71 does not list:
    (i) "on a solution the strain on l has the single component s" (M25 Lemma 3 (c)'s parenthesis; M26 Lemma linefn (b)),
    in "Lemma F: s = 0 and U = 0 on I. So S_u = 0 on I": re-derived here (parity leaves the entries (x, m), (m, x) of
    Du on l; S_u B = 0 from grad(u.B) = 0 and [u, B] = 0 kills S(e_x, e_par)): correct;
    (ii) M22 Proposition 2 (S_u = 0 on I and u|_I affine <=> S_u = O(rho^2) on I), graded only "accepted in outline" in
    referee_round3 M22, which the earlier Theorem 1 entry did not record. Its full proof is M26 Prop. base (c)
    (`stellarator_vacuum.tex` l. 852-883); read line by line here (Du = omega x on I, omega perpendicular to l by parity,
    d_m S_xn = 0 since omega'_x = 0 and v_x is odd, (d_m S) B0 = 0 from S_v B = 0, trace zero): correct.
    Outside the line, the application to M24's setting uses "F' != 0 at x0 by X27's Lemma A", also graded only "accepted
    in outline" in round 3 (X27). Its full proof is M26 Lemma A (`stellarator_vacuum.tex` l. 482-508; grad F = 2 F0 kappa
    on the axis by a linear ODE along it, kappa != 0 on a closed curve; grad F = F' e_x on l): read here, correct.
    The rest of the chain is ACCEPTED (M22 Cor. 3; M24 Lemmas N, K / M26 Theorem A; Theorem A and Lemma F, referee_round3
    M27; X40 v13). **Theorem 1 at finite stages: ACCEPTED as an implication from (AX) at finite stages, with no "in
    outline" left in its footing.** The scope fact 6394de0d (M65's restriction to D_ell), whose grade was explicitly
    "that of Theorem 1's footing", is ACCEPTED with it.

13. **Theorems A0 [881d8f5d], A0^(2) [da8faea6], A0^(M), M = 3..5 [f24e9594].** referee_round3 M34 accepted them as
    implications "on M27 Theorem A's footing (M25's line system accepted in outline)"; Lemma F0 reads R1, T11 only and
    M34's Lemma 1 extends (E0) and (L13) across an isolated zero of g by continuity from the dense set g != 0, where
    Prop. L13 (d) applies (real a); the Killing step is Theorem A's (verdict 12 (ii)). The same footing serves them.
    **ACCEPTED as implications.** (A0^(2)'s hypothesis (AX0_2) is proved [946b76e8], so A0^(2) is now an ACCEPTED
    theorem with no open finite input; its setting hypotheses (M26's (A1), (A3), (B2), (B4)) are as in referee_round3
    M34.)

14. **qexp [8da8c3b8]: Fact E.** Necessity for every call (verdict 8), Fact E in full for every call (verdict 9),
    qexp's code read here (`chi`, `fields`, `line_series`, `solve_stage`, `unit_inverse`, `clear_z`) and its raw rows
    checked against an independent Cartesian engine (verdict 5); equal to e50 on the calls behind the exact facts (M62).
    **ACCEPTED (proved).**

15. **Statement 2 of the split: "M25's line system: the rest"** [e3024e53]. Not re-read (as M71 says): Prop. 2 (ii)
    beyond the top-stage linearity, the Count, `linesys.py`'s machinery, the umbilic remark, Theorem L: unchanged,
    ACCEPTED in outline (referee_round3 M25). Prop. 2 (i) for all n: ACCEPTED (proved), verdict 9. Props. 4 (a) (S1,
    (E1)), 4 (b), 5 (a)-(c) as identities on the certified (L13) polynomials (`props45.py`, 18 checks, rerun ALL OK;
    script read in outline): **accepted in outline (exact)**; M25's factor monomials in k differ (Errors 2), immaterial.

16. **The prior-art check's first test** (`prior/cart_L13.py` 5 seeds, `prior/symb_R1.py`, `prior/symb_probe.py`):
    consistent with verdict 6 and superseded by it.

## Errors and overstatements

1. `theorem.md` Sec. 3, Lemma 3 (c), and `result.md` Sec. 2: "t := d_x (u.e_perp') at x0 (e_perp' := e_par x e_x,
   M26's frame)". With the frame turning along l, d_x(u.e_perp') = (d_x u).e_perp' - h at x0; M25, M26 and the script
   (`t = -d_x u_z` at c_1(0) = 1) use the frame frozen at x0: t = (d_x u)(x0).e_perp'(x0). Wording only; (E0) is
   unaffected (s is defined pointwise).
2. `result.md` Sec. 5.2 and `NOTES.md` 14:11: "M25's normalisation carries one more power of k in the factors of (a) and
   (c)". In (a) one more (k^4 against k^3), in (c) two more (k^4 against k^2, `runs/props45.txt`). Correct form: "up to
   monomials in k". Immaterial for k != 0.
3. `result.md` Sec. 0 and Sec. 5 ("every step of M25 that Theorem 1 uses is now proved"; "M22 Prop. 2 / Cor. 3 and M24
   Lemmas N, K are as before"): the list omits the single strain component on l (M25 Lemma 3 (c), used in Theorem A's
   "So S_u = 0 on I"), and does not say that M22 Prop. 2 and X27's Lemma A were graded only in outline in round 3. All
   three are proved (verdict 12), so the conclusion stands.
4. `result.md` table, row "Prop. 2 (i) pivots, all n (axis-type points)": understated; Lemmas S, R hold at every point
   with B, k, W != 0 (`theorem.md` states Lemma R for every real a0), with M25's pivot (verdict 9).
5. `factE_calls.py` l. 97-104: when the stored file is missing it prints "(no stored file)" and counts the call as
   identical. `i3_L10.json` and `iia_L10.json` are over 2 MB and not in git, so in a git-only checkout two of the seven
   hash comparisons are skipped silently. It should compare the fresh hash with the recorded prefix instead. Here the
   two files were copied in and all seven matched.
6. `regen/t13_stage6_m71.txt` ends with `swarm/sw`'s reminder line and "exit 0" (cosmetic).

## Graph changes

Made in `knowledge/graph/`; `swarm/sw facts check`: 0 errors, 1 warning (the known one of 0e3b3ff8).
- New **0daabb1d "M25's line system: the part Theorem 1 uses (M71)"** (tool, Exporters and engines, proved): statement
  1 of the split (the user, 22 Nov); evidence proved, ACCEPTED (verdicts 11, 6, 12), depends on python-flint, checked
  by sympy (the referee's checks) and by M64's identity [d3987f71] (not depends_on: d3987f71 rests on qexp, which rests
  on 0daabb1d, a cycle; the off-shell statements are exact symbolic identities in M71's engine anyway); supersedes
  7a77245e.
- New **e3024e53 "M25's line system: the rest"** (tool, proved): statement 2; whole evidence: the round-3 verdict
  (accepted in outline); covers-entries: Prop. 2 (i) for all n, ACCEPTED (verdict 9); Props. 4, 5 on (L13), accepted in
  outline (verdict 15); supersedes 7a77245e.
- **7a77245e "M25's line system"**: status superseded (by the two above); evidence kept; note.
- **c288533e "Theorem 1"**: evidence now ACCEPTED as an implication (verdict 12, X40 v13, referee_round3 M27); depends
  on 0daabb1d. **6394de0d** (scope D_ell): grade ACCEPTED (verdict 12).
- **881d8f5d, da8faea6, f24e9594** (Theorems A0, A0^(2), A0^(M)): evidence ACCEPTED as implications (verdict 13);
  depend on c288533e and 0daabb1d.
- **8da8c3b8 "qexp"**: the "Fact E in outline" entry replaced by Fact E (necessity and in full) ACCEPTED, proved
  (verdict 14), without covers: status partial -> proved; depends on 0daabb1d; checked by e50 and sympy.
- Edges 7a77245e -> 0daabb1d in 1af6196b, 4031ca90, 73a41666, 73f54d5f (both entries), 80cae07b, 8906f171, c4a63570,
  dc3f3ff7, ec334c80, fc3ae9bc; -> 0daabb1d and e3024e53 in c708dfbd (M27's engine uses `linesys.py`), e6dbe69f (X40's
  continuation uses Prop. 2's elimination at all stages), 992e4afc (M35's Prop. 1 compares with the structure of
  Prop. 2). Their own grades are unchanged.
- `layout.toml`: the two new facts after 7a77245e.
- Not changed: the historical evidence text of 80cae07b (superseded; only its edge), e50 [4031ca90] beyond its edge
  (Prop. N covers e50's rows too, through M62 v7 / M64 v5, which this review did not re-check).

## Knowledge changes

- K38 (`knowledge/methods.md`, index line) rewritten: the Cartesian second engine can be made symbolic by
  parametrising it by the line functions (dictionary as definition, geometric data recomputed), so the stored
  polynomials are read in its own variables (M71: (L13) in 0.2 s); an exporter's raw rows can be checked against such
  an engine at its own recipe by substituting numbers into its generators (this review, stages 5-11 in 2 s); pitfall:
  per-variable fraction-free multipliers add spurious complex factors (M25's (a + i)).
- K6 (`knowledge/mathematics.md`): Evidence rewritten ("proved in outline" -> proved for vacuum: Theorem 1 and Theorems
  A0, A0^(2), A0^(M) ACCEPTED as implications, verdicts 11-13; with pressure still in outline).
- `knowledge/attempts.md`, "Trust base of the exact (AX) and (AX0) results": rewritten (M71 line: what is now ACCEPTED,
  where it stopped: statement 2 and the (AX0) exporter link; pointers).
- `knowledge/review_log.md`: section "Review of M71 (22 Nov)", one row per entry.

## Ideas and unexplained observations

Added to `rounds/R10/IDEAS.md` (new numbers): I35 (M71's I-a: the symbolic Cartesian identity for M35's pressure line
system [992e4afc]), I36 (I-b: the Count of Prop. 2 from M64's syzygy, all stages), I37 (I-c: `m71eng.py` or the
referee's engine as a second engine for M27's engine [c708dfbd] at level 5), I38 (I-d: Fact E in full for exporters at
general points: the pivot block is 2 W0 times (1 - i a0)-triangular, so a real exporter meets the guard 1 + a0^2 unless
it pivots on complex combinations). Not added: the irreducibility of T11_re, T11_im, D11_re, D11_im over Q (expected
for generic polynomials; nothing depends on it) and the (a + i) factor (explained by `elim5`'s degree bound, verdict 6).
No idea of `IDEAS.md` was tried by M71.

## Open ends

- Statement 2 [e3024e53] stays in outline: Prop. 2 (ii) and the Count (I36), `linesys.py`'s machinery (only M27's
  CLAIM-level engine rests on it), Theorem L. Nothing that Theorem 1, Theorems A0 or the exact (AX) facts use.
- The (AX0) exporter link (X29's exporter with M34's driver, I14) and M35's pressure system (I35) are not covered.
- `factE_calls.py`: compare with the recorded hash prefixes when the stored files are absent (Errors 5).
- No cluster requests.
