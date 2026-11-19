Last updated 2026-11-19 06:44 by the referee of M50 (Claude Opus 5.5)

# M50 review (round 8): a second engine for hypothesis (c) (CORE10)

I read MISSION.md, result.md, NOTES.md, `e50.py`, `e50line.py`, `elim_line.py` (the Singular script line by line),
`cmp2.py`, `cmp_point.py`, `cmp_core_sym.py`, `content_sym.py`, `linecheck_q.py`, `m46lib_hash.patch` and the run
files. For comparison I read M31 `qexp.py`, M43 `cluster/core10_sym.py`, `core10.log`, and M25 `theorem.md` Lemmas 1
and 3.
- Reruns were made on a scratch copy (`.../scratchpad/ref_M50/`), on cores 8-11. Each run used at most 0.5 GB, and all
  my processes have ended.
- My scripts are not in git: `mine/core_cmp.py` (my own comparison of the two cores), `mine/content10.py`, and a fault
  hook `REF_FAULT` in the scratch copy of `cmp_point.py`.

## Verdicts

1. **e50 is an independently written exporter; its coordinate map is right.** **ACCEPTED, with a caveat on
   independence.**
   - **Imports.** e50 imports only flint, fractions and math. Nothing comes from qexp, qslib or the lanes; the
     comparison scripts read qexp's export file, by design.
   - **What is shared with qexp.**
     - Method and formulas are shared by design: Cartesian T and D, the chi expansion, a1, p, (E0), gamma_3 and
       c_3 are those of qexp's docstring.
     - `line_data` follows `qexp.line_series` step by step.
     - `smul` and `sinv1` are qexp's `xs_mul` and `xs_inv` with the same index bounds. I checked both by reading;
       they are correct.
   - **What is written independently:** the chi assembly, the truncation bookkeeping, the c-jet elimination
     (adjugate with Delta = const*g0^e, against qexp's formal inverse zg), and the elimination (Singular, against
     flint).
   - **The map.** The adapted jets are M31's variables under the same names. `linecheck_q.py` builds the exporter over Q
     at p0 and at (7/3, 11/5, -13/6), with all jets as ring variables. On l it checks, to X^7 and identically in the
     jets: u.B = 1, a = u_y B_z - u_z B_y, k = F'/(2F), and g = W/(2k b^6) with g from (E0). So "exact at 2 points,
     identically in the jets" is what it says.
     - This is M25 Lemma 3's dictionary for c_1 and c_3. The c-jets c_5 and higher do not enter on l.
     - My rerun took 3 s, with identical output. The check is live: with Re c_3 doubled at X^0 or X^2, a and g fail,
       and the lane's faults at X^4 and X^7 also make it fail (`runs/step2.txt`).
2. **The raw ideals agree** at p0, at 3 random points and at 2 points on each of two lines, mod a 31-bit prime: I_9
   is equal, and the stage-10 rows span the same space modulo I_9. **CLAIM (mod p, sample points), reproduced.**
   - The method is right. At a point, the triangular elimination with constant pivots preserves the ideal, and the
     normal form modulo std(C9) is canonical.
   - My rerun of `cmp2.py` at a new point, (5/7, -9/4, 13/3) mod 2^31-1, gives AGREE (25 s).
   - My faults are both detected (DISAGREE):
     - one qexp stage-8 coefficient + 1: the stage-9 ideal becomes [1];
     - one qexp stage-10 coefficient + 1: joint rank 10 against 9.
3. **Symbolic elimination (e50 + Singular over Q(h0, g0, s0)).** In CORE10's order it gives 18 pivots, all of the
   form constant*h0^a g0^b s0^c, with s6v free and 19 polynomials left. **ACCEPTED (exact), as a statement about
   e50's system**, valid on the open set h0 g0 s0 (8h0 - g0) != 0, which contains p0.
   - **Rerun.** `e50line.py sym` took 141 s and 0.48 GB, and both outputs are byte-identical (sha256 f8f14260... for
     `.sing`, 299b48fa... for `.json`). `elim_line.py ... sym` took 113 s and 0.13 GB. The core is byte-identical
     (sha256 415b9ca9...), and the pivot lines and PIVPOLY lines are identical.
   - **Script logic, read line by line.**
     - Each pivot is the coefficient of a row that is linear in v and free of ring variables.
     - Substitution is exact in Q(h0, g0, s0).
     - Every cleardenom is checked: the only non-monomial content is 8h0 - g0, removed once, from raw row 9 =
       D[0,3,0], which is not a pivot row.
     - Pass-9 pivots come from rows of stage <= 9 only, so the stage-9 core is stage-pure, as Lemma 2 needs.
     - s6v and the eliminated unknowns are absent from the core.
     - All printed pivots are polynomials, with no denominator.
   - **Comparison with core10.log.** I compared the 18 monomials one by one: 16 are identical. The other two differ
     only by powers of g0: a6v is g0^2 s0 here against g0 s0, and nr6 is h0 g0^3 against h0 g0. The constants and the
     stage of nr5 differ.
   - **For (c) as M43's REVIEW restated it** (a triangular elimination of the 18 unknowns other than s6v, pivots
     constant in x and non-zero near p0): this holds exactly for e50's system, near p0 and on the whole open set.
     - For the M31 system, which (c) and OCERT concern, it follows only through items 2 and 5, at sample points.
     - So it is a cross-check by a second engine (`rules/COMMON.md`, Standards), not a second proof.
4. **The factor 8h0 - g0.**
   - **Exact facts.**
     - Raw row D[0,3,0] of stage 7 has content 8h0 - g0 in both exporters (lane's `content_sym.py`). I checked that
       qexp's row vanishes identically on g0 = 8h0.
     - None of CORE10's 19 polynomials has this factor. My `content10.py` (10 s) finds one non-monomial content in
       CORE10: 2h0 - g0, in #14, which is a parameter multiple of #2.
     - CORE10 strips only h0, g0 and s0. Its pivots are monomials, so no guard was added. It drops a row only when
       the row is 0 or an exact duplicate.
   - **Inference.** The row reduced to zero in CORE10's elimination.
   - **For (c) and generic validity: harmless.**
     - 8h0 - g0 is a guard of e50's elimination only: Singular's cleardenom divided it out of the raw row. It is not a
       guard of CORE10, which is equivalent to qexp's raw system wherever h0 g0 s0 != 0, on the plane too.
     - (c) is needed only near p0, where 8h0 - g0 = 10.
     - The generic statement asserts only some proper closed Z, so even adding the plane to Z would cost nothing.
5. **The e50 core equals CORE10 at the ideal level**: same stage-9 ideal (vdim 536), and the stage-10 parts span the
   same 5-dimensional space modulo it. The lane tested 3 random points symbolically and 3 per line. **CLAIM (mod p),
   reproduced by an independent check.**
   - My `core_cmp.py` is my own code throughout: the loader, a Singular script that specialises inside Singular, and
     the rank code. At 3 new points, with primes 2^31-1 and 10^9+7, it gives AGREE (about 37 s each).
   - Three faults are all detected:
     - one CORE10 stage-10 coefficient doubled: joint rank 6;
     - one CORE10 stage-9 coefficient + 1: the stage-9 ideals differ, although both vdims stay 536;
     - one e50 stage-10 term doubled: rank 6.
   - The polynomials are not proportional (2 of 19); that is expected for independent eliminations.
   - For the next grade an exact identity is needed: membership over Q(h0, g0, s0), or OCERT's verifier on the e50
     core.
6. **Hash-check patch** for `swarm/M46/m46lib.py` `load_core`. **ACCEPTED as a proposal; not applied.**
   - The pinned hash 6760dd27... is the sha256 of `coresym_L10.json.gz`; decompressed, it is 7be50fec.... The context
     lines match the current file, unchanged since 02:36.
   - It checks provenance only; a cache tampered with while keeping its tag would pass. That is enough against the
     stale-cache risk.

**Does this justify "two engines" for (c)?** Yes.
- The structural content of (c) is now computed exactly by two independently written codes, which agree on the order,
  the monomial pivots (up to g0 powers), s6v and the count of 19.
- The two raw systems agree at 9 sample points (8 by the lane, 1 of mine), and the two cores agree at the ideal level
  at 12 (9 by the lane, 3 of mine). Four primes were used, and every injected fault was detected.
- That meets the Standards for a decisive claim: a second engine on samples.
- What remains CLAIM is the identity of CORE10's polynomials (which OCERT reads) with the second core, and the identity
  of the two raw systems.
- Common to both engines: M25 Lemma 1 (refereed mathematics), the dictionary of M25 Lemma 3 (checked from first
  principles in item 1), and python-flint for the exports.

## Errors and overstatements

1. result.md row 5 and the box, "(c), structural part, for all (h0, g0, s0)". Correct statement: an identity over
   Q(h0, g0, s0) for e50's system, equivalent to that system where h0 g0 s0 (8h0 - g0) != 0. For the M31 system it
   holds through rows 3 and 7 (CLAIM).
2. result.md Step 3, "CORE10 keeps it, because it strips only h0, g0, s0", and the Open end "the plane g0 = 8h0 ...
   named special plane for Q2". Neither holds: no CORE10 polynomial carries 8h0 - g0 (verdict 4). The plane is a guard
   of e50's elimination only.
3. result.md Step 1, "No code from qexp ... is imported or copied". "Imported" is right. "Copied" cannot be confirmed:
   `line_data`, `smul` and `sinv1` follow qexp's code step by step (verdict 1). Say: "written independently except
   for the line-data routine and two series helpers, which follow qexp's structure; the first-principles line check
   protects them".
4. result.md row 4: the label "exact" covers only the count of 9 proportional rows. "Later rows differ by elements of
   I_{w-1}" is the CLAIM of row 3.
5. result.md, suggested STATUS text: "the two cores have the same stage-9 ideal" reads as exact. It holds at sample
   points mod p.
6. `elim_line.py`, proc `gexpn`: it calls a coefficient monomial by looking at its numerator only, so a pivot
   const/(8h0 - g0) would pass. This is not triggered here, because all printed pivots are polynomials, but fix it
   before reuse. The docstring's "cf(0) != 0" is not tested in the code; that is irrelevant here.
7. result.md Step 4, "Apply with `patch -p0`": `patch` is not installed on the workstation. Use
   `git apply -p0 swarm/M50/m46lib_hash.patch`.

## STATUS changes

`rounds/R8/STATUS.md`, table "Finite statements", row (AX)(i), column "Missing":
- **Replace** `generic validity over Q: PROVED GIVEN (c):` **with** `generic validity over Q: PROVED (computer-assisted;
  (c) on two engines, see below):`
- **Replace** `One engine: (c) = CORE10 (pivots of all 18 eliminated jets are constants times monomials in h0, g0, s0;
  M49's rerun of the same exporter and elimination on two lines agrees, not a second engine). Everything at generic p
  is in the M31 model (exporter qexp, common to (a), (c) and the core);`
- **with** `(c) on two engines: CORE10 (qexp + M43 elimination, exact) and M50 (independently written Cartesian
  exporter e50 + own Singular elimination over Q(h0, g0, s0), exact, rerun by the referee): the same triangular
  elimination in CORE10's order, all 18 pivots constant*h0^a g0^b s0^c (16 monomials identical, a6v and nr6 differ by
  powers of g0), s6v free, 19 polynomials; M50's is valid where h0 g0 s0 (8h0 - g0) != 0, CORE10's where h0 g0 s0 !=
  0. The two raw systems (9 points) and the two cores (stage-9 ideal, stage-10 span modulo it; 12 points) agree at
  sample points mod 4 primes (CLAIM); OCERT reads CORE10's polynomials, so their identity with M50's core is CLAIM. Common to both engines:
  M25 Lemma 1 and the dictionary of M25 Lemma 3 (checked from first principles by M50), python-flint
  (swarm/M50/REVIEW.md). (a) and the core that OCERT reads are in the M31 model (exporter qexp);`
- Keep the M40 sentence that follows.

Open questions, Q2:
- **Replace** `Generic validity of (AX)(i) at stage 10: proved given (c) (one engine, CORE10) (M46 + M49 OCERT,
  refereed);`
- **with** `Generic validity of (AX)(i) at stage 10: proved, computer-assisted ((c) on two engines, CORE10 and M50;
  identity of the two cores CLAIM mod p) (M46 + M49 OCERT + M50, refereed);`

If the orchestrator wants an exact identity of the cores before dropping "GIVEN (c)", keep `PROVED GIVEN (c)` and make
only the replacement of the "One engine" sentence.

## KNOWLEDGE entries

### K58. Eliminations with parameter-monomial pivots: Singular over the parameter field
- Lesson: When every pivot is a constant times a parameter monomial, run the elimination in Singular with the
  parameters as the coefficient field, `ring (0,h0,g0,s0)`.
  - Substitute v = -rest/c exactly, then cleardenom after each step.
  - Log every non-monomial content that cleardenom removes; it removes such content silently, and each one is a guard.
  - Do not divide by non-monomial guards with t as a ring variable: that was far too slow.
- Scope: the full symbolic stage-10 core of (AX)(i) (55 c-jet-free rows, 18 pivots) took 113 s and 0.13 GB this way.
  The same core took 186 s and 1.8 GB with flint over Q[h0,g0,s0] on the cluster (CORE10), and more than 3 GB locally
  (K42). Not tried with non-monomial pivots.
- Evidence: exact (referee rerun, byte-identical core). Source: `swarm/M50/elim_line.py`, `REVIEW.md`; added
  2026-11-19 by the referee of M50

### K57 (addition)
- Done for CORE10 by M50 in about 1 h: a K38 exporter, its own c-jet elimination, then K58.
- Cores of independent eliminations are not proportional (2 of 19 here), so compare them at the ideal level, at
  random points mod p:
  - std of the stage-9 parts;
  - at stage 10, where the ideal is [1], the span of the stage-10 polynomials modulo the stage-9 ideal.
- Equal vdim is no test: a one-coefficient fault kept vdim 536.

### K31 (addition)
- Singular: `continue` inside `for` skips the increment (an endless loop; referee test).
- Output redirected to a file is block-buffered; log with `write(":a file", ...)`.
- `division` by a non-monomial polynomial costs time quadratic in the size of the dividend.
- `patch` is not installed on the workstation; use `git apply`.

## Open ends

- No cluster requests are pending.
- Exact identity of the e50 core with CORE10 would remove the last CLAIM in the (c) sentence. Two routes:
  - membership over Q(h0, g0, s0), heavy: a degree-536 Gröbner basis;
  - OCERT's verifier on the e50 core, which needs a new interpolated certificate.
  Neither is needed under the Standards; low priority.
- Apply the hash patch (orchestrator or M46): `git apply -p0 swarm/M50/m46lib_hash.patch`.
- Fix `gexpn` (Error 6) before anyone reuses `elim_line.py`.
- Generic validity does not close Q2: Z is not explicit, and (i) for all parameters stays open. The plane g0 = 8h0
  does not need separate treatment (verdict 4).
