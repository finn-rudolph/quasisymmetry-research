Last updated 2026-11-19 05:32 by the referee of M49 (Claude Opus 5.5)

# M49 review (round 8): the certificate OCERT for condition (O) at O*, and the (c) check

I read MISSION.md, result.md, NOTES.md, `cluster/README.md`, `cluster/ocert.py`, `verify_exact.py` (line by line),
`m46lib.py`, the chart part of `m49lib.py`, `interp_crt.py` (supports), `ccheck.py`, the header of `core_line.py`, the
cluster outputs in `rounds/R8/cluster_out/M49_OCERT/`, M46 `theorem.md` and `REVIEW.md`, and M43 `REVIEW.md`.
- Runs were made on a scratch copy (`.../scratchpad/ref_M49/`), cores 8-11. Each run took at most 2 min and 0.31 GB,
  and all my processes have ended. My scripts are not in git: `mine/indep_check.py` and `mine/faults.py`.
- **sha256.** The decompressed `cert_full.json.gz` has sha256 55cf2145...19b32f5, as in SHA256.txt. The core cache that
  I rebuilt from the cluster file `coresym_L10.json.gz` has the same sha256 as the lane's cache (f1b3a245...).

## Verdicts

1. **OCERT: dim D_7(I(p)) >= 38 over Q(h0, g0, s0).** I(p) is the ideal of the 19 chart polynomials Phi_j of CORE10
   at O*(p) = (S1, S2, N3, I2) = (-32/g0, 0, 0, 32/g0) in the chart nr2 = 1. The bound holds at every complex p with
   g0 (16 h0 + g0) != 0. **ACCEPTED (exact; two independently written verifiers; faults injected).**
   - **Rerun.** `verify_exact.py cert --control` took 9 s: 6 s to rebuild the core cache, 2 s for the identities. It
     printed the cluster's output word for word.
   - **Logic of `verify_exact.py`, read line by line; it is right.**
     - (n) is the 38 x 38 identity on FREE, so the functionals are independent over Q(p).
     - (b) checks Lam_s(Phi_j) = 0 over the per-column common denominator g0^A (16h0+g0)^B.
     - (a) checks x_i . Lam_s = sum_{s'} Lam_s(x_i s') Lam_{s'} on every monomial where either side can be non-zero.
       A monomial x_i m of degree 8 counts as 0, which is correct on Q[x]/m^8.
     - Then D is closed under every x^beta, and Lam(x^beta Phi_j) = (x^beta . Lam)(Phi_j) = 0. So D kills
       I + m^8. Modulo m^8, local-ring cofactors are polynomials, so D kills I O + m^8 as well.
     - The identities are polynomial identities after the denominators are cleared, so they hold at every p with
       g0 (16h0+g0) != 0. The scale g0^{N_j} of Phi_j is a unit there.
   - **Phi_j.** `build_phi` is the chart formula of M46 (sigma^{d_j} f_j, then the shift to O*). It is the same
     formula and the same loader (`m46lib.load_core`) as the modular engine, so "independent of m49lib" holds only in
     the narrow sense.
     - My own construction agrees on all 19 rows, exactly up to the scale g0^k. It uses my own JSON loader, a flint
       composition f(S1 u^2, S2 u^4, u, N3 u^3, I2 u^2), reversal in u and the shift by composition.
     - Every Phi_j vanishes at O*(p) identically. The orders are 1 or 2.
   - **Second verifier (referee).** `indep_check.py` checks D ⊂ (I + m^8)^perp directly, without the closedness
     argument. It checks Lam_s(x^beta Phi_j) = 0 for all s, j and |beta| <= 7 over Q(h0, g0, s0): 28493 non-trivial
     identities, 314030 products, 0 violations, 45 s. (n) gives 0 violations.
   - **Faults** (`faults.py`; none of them is the lane's control entry). All were detected:
     - F1: one coefficient + 1/7 in a degree-4 entry;
     - F2: a degree-6 entry deleted (seen by (a) only);
     - F3: a denominator exponent b raised by 1;
     - F4: a spurious degree-7 entry (seen by (a) only);
     - F5: a numerator negated;
     - F6: two FREE labels swapped;
     - F7: Phi built at S1 = -33/g0 (722 of 722 (b) identities fail);
     - F8: one coefficient of Phi_17 changed.
     - Sanity check: with Phi_5 removed the certificate still passes, as it must.
     - My own verifier finds 161 violations for a coefficient changed by 1e-6, and all identities fail with Phi at
       S1 = -31/g0.
   - **Why 2 s.** 7029 = 722 + 6307 identities. The certificate is small: 2.1 MB, 57543 rational coefficients, 24 terms
     per entry on average (at most 159), at most 184 bits. The Phi coefficients have 65 terms on average. That
     makes 17715 products for (b) and 23164 for (a), all of small sparse polynomials in flint, so the time is
     consistent.
   - The 3d certificate restricted to p0 + t (2,3,5) equals the lane's line certificate in all 2429 entries. The two
     come from separate interpolation runs (cluster and workstation).
2. **L(O*(p0)) = 17 over Q** (result row 7; removes Error 1 of `swarm/M46/REVIEW.md`). **ACCEPTED.**
   - **Lower bounds (exact).** At p0 both certificates have 1, 4, 9, 16, 23, 29, 35, 38 independent functionals of
     order <= e: the lane's report and my own fmpq_mat ranks.
   - **Upper bounds.** My own 5-variable Macaulay matrices (no pivot reduction; 15048 x 792 at e = 7) give u_e = the
     same numbers mod 2^31-1 and mod 10^9+7. They agree with M46 `reduce3` (two primes) and `m49lib`, so three codes.
   - **Conclusion.** H_I = 1,3,5,7,7,6,6,3 for d <= 7. Since H_I(7) = 3, Macaulay's bound gives H_I(d) <= 3 for
     d >= 7, and H_I >= H_c = 3. So L(p0) = 38 - 21 = 17. Lemma E needs only L(p0) <= 17, which uses u_7 = 38 and
     dim D_6 >= 35.
3. **(O) in the form required by M46 REVIEW Error 1: L(O*(p)) >= L(O*(p0)) for p near p0.** **ACCEPTED (proved).**
   - **Subtraction of 21.** Let c(p) be the ideal of the reduced boundary germ. Since I ⊂ c,
     dim O/(I+m^8) = dim O/(c+m^8) + dim c/(I + c n m^8) <= 21 + L(p).
     This needs dim O/(c+m^8) = 21: the germ is a plane curve of multiplicity 3, H_c = 1,2,3,3,... It holds near
     p0: three distinct smooth branches C5, C6, C2 on the smooth surface where rank J = 2 (M46 Sec. 6, Prop. 4; the
     minor is non-zero at p0).
   - **Hypothesis of Lemma E.** For all p in a neighbourhood N of p0 that avoids g0 (16h0+g0) = 0 (at p0: -2 and 14),
     L(p) >= 17 = L0, so D = N.
4. **(b10), and generic validity of (AX)(i) at stage 10** (M46 Theorem 2 with (O) discharged). **ACCEPTED, given
   (c).** The links are M46 Theorem 1, Lemma E at O*, and M42 Lemma 1 / M43 Lemma 2 with (a). The precise statement
   is under STATUS changes.
5. **Line certificate** (row 6). **ACCEPTED (exact).** Rerun in 3 s with identical output. It is superseded by 1.
6. **Degree measurements** (rows 2-4: D = 16 for the 3-variable basis in 'lex', 29 for K5; pivot pattern constant on
   799 points). **CLAIM (mod p, lines).** They planned the interpolation only. For K5 the exact certificate now confirms
   numerator degree <= 29 and denominators g0^a (16h0+g0)^b with a, b <= 10.
   - Rows 1, 5 and 8 (engine agreement mod p at p0, mod-p checks, the degree-8 test) are ACCEPTED as stated and
     superseded.
7. **(c) check** (row 9): G_sym restricted to two lines equals `core_line`'s line elimination: 18/18 pivots and 24/24
   polynomials proportional. **ACCEPTED as stated; it is not a second engine.**
   - `core_line.py` imports M31 `qexp` (`QEng(L, 'sym', 'sym', 'sym')`) and repeats the stage-pure elimination of
     CORE10. The check guards against a corrupted cluster run, not against a bug in the exporter or the elimination.
     (c) stays on one engine.
   - **What a second engine for (c) needs:**
     - (i) an independently written exporter of the raw stage-<=10 conditions of (AX)(i): K38-style Cartesian
       residuals, or X29's (chi, u) model together with the written map to the M31 unknowns (M42 REVIEW: not
       written);
     - (ii) agreement of its raw ideal with `qexp`'s, at least at random rational p;
     - (iii) an independent elimination of the 18 unknowns, for example in Singular. For every pivot row it must
       confirm that the row is linear in its unknown with coefficient c * monomial(h0, g0, s0) after the earlier
       substitutions. It must also confirm that s6v is free, and that the remaining 19 polynomials generate the same
       ideal as G_sym after h0 g0 s0 is inverted.
     - Symbolically this is feasible: CORE10 took 186 s and 1.8 GB. The Standards minimum is one line or one sample.

## Errors and overstatements

1. result.md, "Step 2" (and cluster/README "Why"): "(O) exact for every p with g0 (16h0+g0) != 0 at which the
   boundary germ is the triple point, not only for generic p".
   - What holds at such p is L(O*(p)) >= 17.
   - To exclude escape at another base point p1, Lemma E needs L(O*(p1)) <= 17, and Theorem 1 needs the boundary
     analysis over p1. Both were done only at p0.
   - So nothing follows for (b10) or (AX)(i) at those p. Read (O) as a condition near p0.
2. `verify_exact.py` l. 1-3 ("not the modular engine"): `build_phi` repeats `m49lib.Engine`'s chart code and loader.
   `m46lib.load_core` also reads the uncommitted cache `runs/core10_compact.pkl.out` without checking it against the
   cluster file. A stale cache would pass unnoticed.
   - This review resolves it (fresh cache, same sha256; my own construction agrees).
   - For future use, add a hash check of the cache.
3. `verify_exact.py` l. 259-265: the built-in control perturbs Lam_22(y1). Since y1 = x_1 * 1 with 1 in FREE, (a) is
   tautological there, so the control tests (b) only. Faults F2 and F4 above show that (a) is live. This is not an
   error in the result.
4. result.md row 9 and the brief's wording "a second engine for (c)": STATUS must not record the line comparison as
   a second engine. The lane itself says so.

## STATUS changes

`rounds/R8/STATUS.md`, table "Finite statements", row (AX)(i), column "Missing":
- **Replace** the text from `generic validity over Q: not proved;` through
  `3 of them at two primes) (`swarm/M46/REVIEW.md`);`
- **with** `generic validity over Q: PROVED GIVEN (c): (AX)(i) at stage 10 holds for all complex (h0, g0, s0)
  outside a proper Zariski-closed subset Z of A^3 defined over Q (Z contains h0 g0 s0 = 0; Z is not explicit) (M42
  Lemma 1 + M43 Lemma 2 with (a) exact; M46 Theorem 1, Lemma E, Theorem 2 ACCEPTED; condition (O) at O* exact: M49
  cluster certificate OCERT, dim D_7(I(p)) >= 38 over Q(h0, g0, s0), checked by two independently written verifiers,
  and L(O*(p0)) = 17 over Q) (swarm/M49/REVIEW.md). One engine: (c) = CORE10 (pivots of all 18 eliminated jets are
  constants times monomials in h0, g0, s0; M49's rerun of the same exporter and elimination on two lines agrees, not a
  second engine). Everything at generic p is in the M31 model (exporter qexp, common to (a), (c) and the core);`
- Keep the M40 sentence that follows.

Open questions, Q2:
- **Replace** `Generic validity: reduced to one condition (O) at the orbit O* over p0 (M46, refereed);`
- **with** `Generic validity of (AX)(i) at stage 10: proved given (c) (one engine, CORE10) (M46 + M49 OCERT,
  refereed); the exceptional set Z is not explicit, so (i) for ALL parameters, which Theorem 1 needs, stays open, as do
  the guard loci and (ii-a), (ii-b);`
- Keep the rest of the line (the h0 = s0 escape onward).

## KNOWLEDGE entries

### K53 (update)
- Replace in Scope `O* (L = 17) is open.` with `O* cleared (M49): L(O*(p0)) = 17 over Q, and an exact certificate
  dim D_7(I(p)) >= 38 over Q(h0, g0, s0) gives L >= 17 near p0. All of infinity over p0 is cleared, given (c).`

### K56. A generic lower bound of a local length: a rational dual basis, verified as identities
- Lesson: To show dim O/(I(p) + m^{e+1}) >= N for generic parameters p:
  - Interpolate a kernel basis of the truncated Macaulay matrix as rational functions of p. Measure its degree first
    on two lines by Cauchy interpolation.
  - The degree depends strongly on the column order of the row reduction (here 16 for negative lex against 29-38 for
    degree orders).
  - Then verify (n) normalisation, (b) Lam(Phi_j) = 0 and (a) closedness under the variables as polynomial
    identities, in the UNREDUCED local variables. That keeps the pivot-series denominators out.
  - The check takes seconds; the interpolation is the cost (24 one-core tasks of 4 min).
  - For a second verifier, test Lam(x^beta Phi_j) = 0 directly; it needs no closedness.
  - Put faults at non-free monomials: a perturbation at x_i * (free monomial) is invisible to the closedness test.
- Scope: (AX)(i) stage 10 at O*(p), e = 7, N = 38, 3 parameters, 5 local variables; 2429 entries of degree <= 29,
  denominators g0^a (16h0+g0)^b.
- Evidence: exact (two verifiers, fault-injected). Source: `swarm/M49/verify_exact.py`, `cluster/README.md`,
  `REVIEW.md`; added 2026-11-19 by the referee of M49

### K57. A rerun of the same exporter is not a second engine
- Lesson: Recomputing a symbolic elimination on a line with the same exporter and elimination code (M49 for CORE10)
  guards only against a corrupted run. A second engine for a one-engine hypothesis needs three things:
  - an independently written exporter (K38 Cartesian residuals, or another model with a written map);
  - agreement of the raw ideals at sample points;
  - an independent elimination that checks the pivots.
  Brief for exactly that.
- Scope: hypothesis (c) of (AX)(i) (CORE10); M49's two-line comparison.
- Evidence: process record. Source: `swarm/M49/ccheck.py`, `core_line.py`, `REVIEW.md`; added 2026-11-19 by the
  referee of M49

## Open ends

- No cluster requests are pending from M49; OCERT is done.
- **(c), the only one-engine link of the generic statement.** It is also the common mode of the certificate: both
  verifiers read the CORE10 core. Smallest next step, about 1-2 h:
  - an independent exporter (K38) at 3 random rational p, with its raw ideal compared with `qexp`'s;
  - a Singular elimination on one line with CORE10's pivot order, checking pivots and proportionality of the 19
    polynomials.
  - The symbolic version is a small cluster job.
- **The exceptional set Z is not explicit.** Q2 needs (i) for all parameters. Possible routes are the degree route of
  M43 REVIEW, or the drop planes h0 = s0 (escape at stage 9), 2h0 + s0 = 0 and g0 = 2h0 one at a time.
- Tool hygiene: a hash check of `core10_compact.pkl.out` in `m46lib.load_core`.
