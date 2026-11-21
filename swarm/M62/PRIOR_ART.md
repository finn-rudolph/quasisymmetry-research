Last updated 2026-11-21 08:48 by the brief writer of M62 (Claude Opus 5.5)

# M62 prior-art check: an exact identity of CORE10 with M50's second-engine core

Evidence words as in `rules/COMMON.md`. The tests below were run by the brief writer. They are exact computations
with one checker (python-flint). Nobody has refereed them.

## What the CLAIM link is, and which statement removes it

- **Where the CLAIM sits.** Generic validity of (AX)(i) [fc3ae9bc] is proved (exact, ACCEPTED) relative to qexp and
  CORE10. The chain reads only CORE10's polynomials:
  - M46 Props. 1-4 and Theorem 1 (B-tops, ranks, decompositions);
  - the upper bounds behind L(O*(p0)) = 17 (M49 REVIEW v2);
  - OCERT's identity (b).
  M43 Prop. 1 reads qexp's raw rows at p0, and (c) reads `core10.log`. The CLAIM is the second evidence on CORE10
  [73a41666] and on e50 [4031ca90]: the raw systems and the cores agree only at sample points modulo 4 primes (M50 REVIEW
  v2, v5), "so OCERT's input (CORE10) equals M50's core only as CLAIM". So it is not a step of the proof. It is the
  second-engine cross-check of the exporter and the elimination. The Standards are already met at sample level (M50
  REVIEW, end of verdicts). Making it exact strengthens the trust base; no grade of fc3ae9bc depends on it.
- **Candidate statements, judged.**
  - (a) OCERT's verifier on M50's core: **tested (T1), it passes**, but it is the wrong statement. M50's core is a
    different generating set (its B-degrees differ, see T1). The test re-checks one link (the dual space at O*) for
    that generating set. It says nothing about the other places where the chain reads CORE10, and it is no identity.
    M50 REVIEW's remark that it "needs a new interpolated certificate" does not hold: the existing certificate passes
    as it is.
  - (b) Ideal-level identity over the function field Q(h0, g0, s0):
    - At stage 10 it is vacuous. Both ideals are [1] there, and [1] over Q(p) is generic validity itself.
    - In M50's finer form (stage-9 ideals equal, stage-10 spans equal modulo them) it needs a Gröbner basis of a
      degree-536 ideal over Q(h0, g0, s0) (M50 REVIEW, Open ends: heavy).
    - Over Q[h0, g0, s0] localised at the guards it needs membership certificates; also heavy.
    - Not needed (see c).
  - (c) **The statement that removes the link:** *M50's second engine, with its c-jet pivot rows set to qexp's,
    reproduces CORE10 polynomial by polynomial over Q[h0, g0, s0].* This is an exact, symbolic polynomial identity,
    with no sampling and no Gröbner basis. **Measured: true (T3, T4).**
- **Why M50's cores differed (finding).** The only difference between the two pipelines is the choice of c-jet pivot
  rows:
  - `e50line.py` picks them by rank at a random point;
  - qexp picks the smallest row with a unit coefficient. At stage 10 symbolically that includes `D[3,3,0]`.
  Different pivot blocks give equivalent but different conditions: they differ by multiples of lower-stage
  conditions. This propagated into other core pivots (the two g0-power differences, nr5 from another row) and into cores
  of which only 2 of 19 polynomials are proportional. With the same pivot rows, the raw conditions are identical.

## Independence (M50 REVIEW verdict 1 caveat)

- **Shared by design:** the model and the formulas. These are M25 Lemma 1 (T, D), the chi expansion, (E0), gamma_3 and c_3.
- **Shared structure:** `line_data`, `smul` and `sinv1` follow qexp's code step by step. They were checked by reading, and
  `linecheck_q.py` checks the dictionary from first principles at two rational points, identically in the jets.
- **Shared arithmetic:** python-flint, in both exporters.
- **Taken from qexp by the harmonisation:** six lists of row labels (the c-jet pivot rows), and no polynomial. Any
  invertible pivot block is valid, and the harmonised blocks were checked to have Delta_w = const * g0^e with
  e = 2, 0, 0, 1, 4, 9 for w = 5..10 (`harm_sym.txt`).
- **Written independently:**
  - the chi assembly, the Cartesian T and D, and the truncation;
  - the c-jet elimination arithmetic (adjugate, fraction-free);
  - the core elimination (M50's Singular script, against CORE10's flint code);
  - the comparison scripts (here).
- **Verdict.** "Independent" holds in the sense of M50 v1: an independent implementation of shared formulas, nothing
  more. The identity removes the sampling. It does not remove these common modes and does not check M25's model.

## Closest earlier attempts

- **M50** (`swarm/M50/result.md`, `REVIEW.md`): e50 exporter, own c-jet elimination and Singular elimination, built
  in the same order as CORE10. It compared at random points modulo 31-bit primes (CLAIM). Symbolically it found:
  - 9 of 55 raw rows proportional;
  - 2 of 19 core polynomials proportional;
  - 16 of 18 pivot monomials equal.
  Two exact routes were proposed: membership over Q(p) (heavy), and OCERT's verifier on e50's core.
- **M49** `ccheck.py`: CORE10 against the same code on two lines. A rerun, not a second engine (M49 REVIEW v7; K57).
- **M43** `check_cert_singular.py`: its own implementation of the elimination rule, at p0 only (Prop. 1).
- **M54** `engine2_slice.py` and **M57** `control/k57_point.py`: e50 as a point second engine for qexp's (ii-b) line
  export and its (ii-a) nr2 = 0 export. Agreement at 2-4 points modulo p (CLAIM).
- **Ledger and reports.** `knowledge/attempts.md` lists "OCERT's verifier on e50's core" as not tried in the (AX)(i)
  section, and "an exact identity of CORE10 with e50's core" as open under Trust base. `rounds/R8/RESULTS.md` Sec. 3,
  rows 2 and 8, name this same gap for qexp's exports in general.

## What is new

- **Harmonising the c-jet pivot rows.** Taking them as labels from the first exporter turns a sampled ideal-level
  comparison of independent pipelines into a polynomial identity. This has not been tried before.
  K57's advice ("cores of independent eliminations are not proportional: compare at the ideal level at random points
  mod p") describes what happens without harmonisation. With it, the cores are equal.
- **The same method elsewhere.** It applies to qexp's other exports (T5) and, as a further idea for the orchestrator,
  to the (AX0) trust base: M35's engine against X29's exporter with M34's driver, which agree only at sample points.

## First tests (scripts and logs in `swarm/M62/prior/`; cores 4-7, at most 0.55 GB)

- **T1 `ocert_on_e50.py`** (OCERT's verifier on M50's own core).
  - Setup: `swarm/M49/verify_exact.py`, unchanged; only its core loader is replaced by a parser of
    `swarm/M50/runs/elim_sym.core.out` (sha256 415b9ca9..., the referee's byte-identical rerun).
  - Result: (n) 0, (b) 0 of 722, (a) 0 of 6307 violations, in 3 s. Every chart polynomial vanishes at O*(p)
    identically. The control on CORE10 passes the same way.
  - The B-degrees of the two generating sets differ: 7, 6, 9, 8, 8, ... against 7, 9, 6, 8, 10, ...
  - One verifier only; the referee's `indep_check.py` (M49) is not in git. Log: `ocert_on_e50.txt`.
- **T2 `harm_p0.py`** (exact over Q at a point).
  - Points: p0, (7/3, 11/5, -13/6) and (3, -7, 0).
  - At the two points with s0 != 0, qexp and e50 pick the same c-jet pivot sets. At s0 = 0 they do not: with e50's own
    pivots only 10 conditions are proportional.
  - With qexp's pivots, every condition is proportional to the qexp condition with the same label. The e50 rows that
    qexp drops as duplicates are proportional to D[0,0,1].
  - Logs: `harm_p0.txt`, `harm_pt2.txt`, `harm_pt_s00.txt`.
- **T3 `harm_sym.py`** ((h0, g0, s0) symbolic; 70 s, 0.55 GB).
  - qexp's symbolic c-jet pivot rows were recorded (`QLog`, a copy of `qexp.QEng.solve_stage` plus one logging line).
  - e50 was run through a copy of `e50line.Line.run`, with P forced to those rows.
  - Result: **all 55 e50 rows are proportional over Q(h0, g0, s0) to the qexp row with the same label. 54 are identical,
    and D[1,1,0] differs by the factor h0.**
  - Copy control (`copy_control.txt`): with e50line's own pivots, the copied code reproduces M50's `line_sym.sing.out`
    byte for byte after the header (the file's sha256 is f8f14260..., as in M50 REVIEW v3). It also gives M50's
    9 of 55 proportional rows.
  - Log: `harm_sym.txt`.
- **T4** (M50's Singular elimination of the harmonised rows).
  - Run: `swarm/M50/elim_line.py`, unchanged, 45 s.
    - The 18 pivots have exactly `core10.log`'s monomials, constants and stages, up to sign. nr5 now comes from a
      stage-8 row, as in CORE10; M50's own run took it from stage 9.
    - Two non-monomial contents were removed: 8h0 - g0 from raw D[0,3,0], as in M50, and 2h0 - g0.
    - 18 polynomials are left (`harm_elim_log.txt`).
  - Comparison `cmp_cores_prop.py` (flint), against CORE10 read through M49's refereed cache, sha256 f1b3a245...:
    **each of the 18 is ± a CORE10 polynomial, and every CORE10 polynomial is hit.** CORE10's f_14 = (2h0 - g0) f_2,
    which the Singular run merged with f_2. So CORE10 equals the second engine's core.
  - Faults: one coefficient +1 in a stage-9 polynomial, and the last term dropped from a stage-10 polynomial. Both
    were detected (`cmp_cores_fault.txt`). Log: `cmp_cores_harm.txt`.
- **T5** (feasibility of Part B, the (ii) exports).
  - `harm_sym.py --s0zero`: qexp `QEng(10, sym, sym, 0)`, i.e. the (ii-a) form. 55 of 55 rows proportional.
  - `harm_sym.py --s0zero --n2zero`: nr2 = ni2 = 0, as in qexp's `n2zero`, i.e. the (ii-b) form. 55 of 55
    (18 s).
  - Logs: `harm_sym_s0zero.txt`, `harm_sym_iib.txt`.
- **Large files** (scratch, not in git; sha256 in `copy_control.txt`). Regenerate them in about 2 min, from the
  repository root:

      gunzip -c rounds/R8/cluster_out/M49_OCERT/cert_full.json.gz > <scratch>/cert_full.json
      swarm/sw run M62 swarm/M62/prior/ocert_on_e50.py <scratch>/cert_full.json
      swarm/sw run M62 swarm/M62/prior/harm_p0.py 1,-2,3/2
      SW_TIMEOUT=1500 swarm/sw run M62 swarm/M62/prior/harm_sym.py --dump <scratch>/harm_sym.sing
      SW_TIMEOUT=1500 swarm/sw run M62 swarm/M50/elim_line.py <scratch>/harm_sym.sing <scratch>/harm_elim.out sym
      swarm/sw run M62 swarm/M62/prior/cmp_cores_prop.py <scratch>/harm_elim.out.core

## Expected failure mode

- **Part A.** Little can fail, because the identity is already measured. The risks are elsewhere:
  - Over-reading. The identity removes the sampling, not the shared model or flint (Independence, above).
  - A second checker that shares code with the first one: my parser, m46lib, flint, or `qslib` (K40, K57).
  - A Singular checker that prints a success after a read error (pitfalls in `knowledge/INDEX.md`).
- **Part B.** The fixed-parameter exports use special branches of qexp:
  - the line mode `g0 = '*c'`, with h0 as the unit;
  - the exports with h0 = 0 or g0 = 6;
  - the L = 9 exports;
  - possible pending c-jets, which e50 does not implement.
  Some of them may need a substitution other than zero in the copied `Line.run`, or e50 may fail there. A mismatch
  would be a finding about one exporter on that parameter set, to be localised and reported, not fixed silently.

## Required reading

- `swarm/M50/result.md`, `swarm/M50/REVIEW.md` (verdicts 1-5, Errors 3 and 6), `swarm/M50/e50.py` (`Exporter`,
  `eliminate_cjets`), `swarm/M50/e50line.py`, `swarm/M50/elim_line.py`.
- `swarm/M31/qexp.py`: the docstring, `solve_stage`, `clear_z`, `line_series` (n2zero), and the `'*c'` line mode.
- `swarm/M43/cluster/core10_sym.py`, `rounds/R8/cluster_out/M43_CORE10/core10.log`.
- `swarm/M49/REVIEW.md`: verdicts 1, 2 and 7.
- Facts (`swarm/sw facts show <id>`): 73a41666, 4031ca90, 8da8c3b8, fc3ae9bc, 5883af2c. For Part B also c4a63570,
  1af6196b, 3fa6c8e6, 8906f171, ec334c80, f54f8dbc and 73f54d5f (M43 Prop. 1).
- Knowledge: K57, K58, K40, K23, K69, and the tool pitfalls in `knowledge/INDEX.md` (Singular checkers; evidence that
  git ignores).
- `knowledge/attempts.md`: the (AX)(i) section and "Trust base of the exact (AX) and (AX0) results".
- `rounds/R8/RESULTS.md` Sec. 3, the trust-base table, rows 2 and 8.

## Recommendation

**Launch, short (about 2.5 h, Opus at maximum effort).** The first test already measured the identity. The lane makes
it a result a referee can check: a rerun from git, a second checker in Singular off flint, fault injection, and the
exact statement with its common modes (Part A, at most 1 h). If the orchestrator prefers not to spend a lane on
Part A, a referee could take `swarm/M62/prior/` as input and write the second checker. Part B needs a lane in any case.

What the brief changes against the question:
1. "OCERT's verifier on e50's core" is not the statement that removes the link. It passes (T1), but on a different
   generating set, and it checks one link, not an identity. The brief asks for the harmonised polynomial identity.
2. The ideal-level comparison over Q[h0, g0, s0] localised at the guards is dropped. It is heavy and not needed.
3. "Independent" is qualified: identical outputs of two implementations of shared formulas.
4. **Part B is added.** It applies the same identity, time-boxed, to qexp's other exports behind the ACCEPTED exact
   (AX) facts. `rounds/R8/RESULTS.md` Sec. 3 row 2 names exactly this gap ("e50 agrees with qexp ... at sample points
   mod p"). The tooling is the same and T5 shows that it works for the (ii-a) and (ii-b) forms. Part B upgrades the
   exporter link of about eight exact facts.
