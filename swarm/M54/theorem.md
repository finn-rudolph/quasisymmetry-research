Last updated 2026-11-19 10:42 by M54 (Claude Opus 5.5)

# M54: (AX)(ii-b) on the line 16 h0 + g0 = 0, exact over Q (round 8)

Model and notation as in M31 `theorem.md` Sec. 1 (axis-type point, k(0) = 1, a(0) = 0; parameters h0, g0, s0;
adapted jets a_n, s_j, n_n = nr_n + i ni_n; raw conditions of nominal stage <= L exported by `swarm/M31/qexp.py`,
Fact E). (AX)(ii-b) reads: s0 = 0 and n_2 = 0 imply s_1 = 0 and n_3 = 0 (M31 Sec. 1.1).

## Theorem (M54)

Let s0 = 0, n_2 = 0 and g0 = -16 h0 with h0 a non-zero complex number. Then every common zero (real or complex) of
the raw conditions of nominal stage <= 10 on this line has

    s_1 = 0,    nr_3 = 0,    ni_3 = 0.

The raw conditions are the 50 polynomials of `qexp.QEng(10, 'sym', '*-16', '0', n2zero=True)` (the command-line
form is `qexp.py --L 10 --n2zero 1 --g0 '*-16'`), dumped in `runs/iib_A_L10.json`. This file is byte-identical to
M31's `runs/iib_A_L10.json` (sha256 0a93ee55d5da93b637364faeb5c7ebe6cd44d2285b68af7f9f9bb937e56f2384), the dump from
which M31's `cluster/lineD_gen.py` made the five LD polynomials. On the line, qexp's pivots are rational multiples of
powers of h0, so for h0 != 0 (that is, g0 != 0) the dump is equivalent to the stage-10 conditions (Fact E).

**Corollary ((AX)(ii-b) over Q, everywhere).** Together with M31 Theorem 1 (stage 9, all complex (h0, g0) with
g0 (16 h0 + g0) != 0; a stage-10 jet satisfies the stage-9 conditions), (AX)(ii-b) holds at nominal stage 10 for all
complex (h0, g0) with g0 != 0. No point is exceptional: h0 = 0 on the line means g0 = 0, which is outside the hypothesis.

Status: exact (identities over Q, each checked by two independently written programs; faults injected; end-to-end
rerun); unrefereed. Before: CLAIM (M31 Sec. 4.2: `[1]` mod 65521 and msolve char 0 on the LD system; M27's engine at
two primes; M31's cluster job LD: lift B verified with a target of degree 427 that is not a power of h0, lift D's check
29623469 pending).

## Proof

Fix h0 != 0, g0 = -16 h0, and a common zero J of the 50 raw conditions. Suppose s_1(J) != 0.

**Step 1: reduction to M31's five polynomials (exact; straight-line certificate).** `runs/red_LD.slp` (sha256
39849f76cf6e5e21451903d398a5d9d02f8d40f0c68cd6bbd0e8e5351d0b6689) is a certificate in M31's format (M31 `theorem.md`
Sec. 2): RAW = the 50 conditions of the dump above, with its sha256; GUARD h0 and GUARD s1v; 404 STEP elements
e_k = (sum_j m_j e_j) / d, each d a rational times a product of guard powers; five CLAIMs. It repeats
`lineD_gen.py`'s eliminations in M31's `SLP` class (`reduce_ld.py`):
- s2v, ni3, s3v, ni4, nr4, s4v, ni5, nr5, s5v, ni6, nr6, s6v, ni7, nr7, each from an element in which it is linear
  with coefficient rational * h0^a (a = 1, 1, 2, 2, 2, 4, 4, 4, 6, 6, 6, 8, 8, 8);
- then a3v, a4v, a5v, a6v, with coefficients 252 s1 h0, 38304 s1^2 h0^3, 2960133120 s1^3 h0^5,
  -3410073354240 s1^4 h0^7.
  A pivot coefficient only multiplies (pseudo-substitution), so its form does not matter for soundness; divisions are by
  guard powers only.
- Guards. M31 says the LD polynomials assume h0 != 0 and s_1 != 0 (M31 `theorem.md` Sec. 4.2; `cluster/README.md`:
  "the eliminations before the five polynomials only divided by powers of h0 and s_1"). The checkers verify exactly
  this: every divisor is a rational times a product of powers of h0 and s1v.
- 18 elements remain. The five claimed ones are E1, E2, F3, F4, F5 of `swarm/M31/cluster/lineD_system.json`
  (sha256 4179af0cd7404c0d4b58c2d3f7d5a5b274784e5d8670021057d15fed6994dc1a): the CLAIM polynomials are parsed from
  that file's strings.

Checked by M31's two checkers: `slp_verify.py` (python-flint) and `slp2singular.py` (Singular). The Singular script
was rerun from a file with the full output read (`slp_check.py`): no error line, "SINGULAR SLP VERIFIED: 50 raw, 404
steps, 5 claims". Two faults were rejected by both checkers: one multiplier coefficient + 1, one claim coefficient + 1
(`runs/red_LD.check.txt`).
By the soundness of such certificates (M31 Sec. 2), the five polynomials vanish at J, because h0 s_1(J) != 0. So
x = (a2v, nr3, s1v, tt) = (a_2(J), nr_3(J), s_1(J), 1/s_1(J)) is a common zero, at t = h0, of the six rows of the
line system `runs/m31LD.json`: E1, E2, F3, F4, F5 with h0 renamed t, and F6 = tt s1v - 1 (sha256
3acc026b26c3e33f5a171431fdf8baa948e7f8c5e7b52a2c364ddab0f4c8e670, made by `mkline_m31.py`; identical to M53's
`runs/m31LD.json`).

**Step 2: two certificates over Q[t] (exact).** With M53's tool (`cert_line.py`, K65) there are D_1, D_2 in Q[t],
monic, and cofactors C_{k,i} in Q[t, a2v, nr3, s1v, tt] (non-negative powers of t only) with

    D_k(t) = sum_{i=1..6} C_{k,i}(t, x) F_i(t, x)        identically in Q[t, a2v, nr3, s1v, tt],  k = 1, 2.

| k | column order | deg D_k | D_k over Q (irreducible factors: degree^multiplicity) | non-zero cofactor coefficients | max bits (num + den) | content sha256 |
|---|---|---|---|---|---|---|
| 1 | degasc_rev | 310 | t^8 P_202 P_40^2 P_12 P_8 | 34340 (235 unknowns) | 3596 | 2230d64146eae225734bbbfe655a9488b7c14525586315fa92184b1ececae0a2 |
| 2 | rev | 323 | t^7 P_250 P_62 (17636 t^2 + 13)(26 t^2 + 3) | 58805 (385 unknowns) | 3711 | a150360624064a16b24d76419f115bb031d19a8b58b322faa1311fdd0c2d8007 |

gcd(D_1, D_2) = t^7 (`cert_line.py gcd`, python-flint over Q). Both D_k exactly: `runs/LD.D.json`.
Evaluating both identities at t = h0 and at the common zero x of Step 1 gives D_1(h0) = D_2(h0) = 0. The gcd over Q is
the gcd over C, so h0^7 = 0, which contradicts h0 != 0. Hence s_1(J) = 0.

**Step 3: n_3.** The stage <= 9 conditions of the dump are exactly the 32 conditions of M31's `cert/iib_A_L9.json`
(sha256 bccb797ff31c82b222ae993511ff15cb71a51772fb8f7582d8dc7a85ece206d8), compared as polynomials by
`reduce_ld.py`. That file is the raw dump of M31 Theorem 1'
(chart D2, certificate `cert/cert_iib_D2.slp`, ACCEPTED by M31's referee, `swarm/ORCH/referee_round3.md` l. 1839).
So J is a common zero of the stage-9 line conditions with s_1 = 0 and h0 != 0, and Theorem 1' gives
nr_3(J) = ni_3(J) = 0.  QED

## Evidence and reproduction

exact.
- **Two checkers per certificate.**
  - `cert_line.py verify`: python-flint fmpq_mpoly in Q[t, a2v, nr3, s1v, tt]; IDENTITY VERIFIED, 1.2 s and 2.2 s. The
    control (+1/7 at one cofactor coefficient) was detected.
  - `verify2_sing.py`: written independently by M53, with M54's option `--m31`. It scales to integers in pure Python
    and does all arithmetic in Singular in characteristic 0. The rows are M31's five strings, parsed by Singular itself,
    with h0 replaced by t and tt*s1v - 1 appended; they are also compared with the line file (M31_ROWS_DIFFERING 0).
    IDENTITY VERIFIED: COFACTOR_TERMS 34340 and 58805, REMAINDER_TERMS 0.
  - Both verifiers assert D != 0 (M53 referee, Error 7).
- **Faults.**
  - +1 at integer coefficients 0 and 17000 (degasc_rev) and 30000 (rev): Singular FAILED (remainders of 2, 37 and
    2 terms).
  - One coefficient of E1 changed in a copy of M31's file (23408 -> 23409): with that file as the only source of
    rows, FAILED (8202 remainder terms); together with the line file, M31_ROWS_DIFFERING 1, FAILED.
- **Input against M31's original file (K57).**
  - The SLP's claims are M31's strings.
  - verify2 parses M31's strings in Singular.
  - The raw dump is byte-identical to M31's.
  - The line file, the support (907 unknowns, from one Singular lift mod 2147483629 at t0 = 288545019) and the
    degasc structure are identical to M53's measurement (`swarm/M53/runs/m31LD.*`).
- **Second engine on slices (K57; CLAIM, mod p, sample points).** `engine2_slice.py` runs M50's independently written
  exporter e50 at (h0, g0, s0) = (h, -16h, 0) with nr2 = ni2 = 0. (e50 is a Cartesian-residual exporter with its own
  c-jet elimination, sharing no code with qexp.) Points: h = 987654321 mod 2147483629, h = 123456789 mod 2147483587,
  h = 5 mod 65521.
  - e50's first-principles line check holds.
  - Singular std: the ideals of e50's and qexp's conditions are EQUAL at stage <= 9 and at stage <= 10.
  - e50's conditions with tt s1v - 1 give <1>.
  - A control (the monomial a2v added to one e50 stage-10 row) was detected. `runs/engine2_slices.txt`.
- **Positive control for the gcd test (K64 style).** `control_stage9.py` runs the same pipeline on the STAGE-9 line
  system: M31's stage-9 line dump, the same eliminations, 4 polynomials (57, 37, 18, 96 terms, as M31's referee
  found) and tt s1v - 1. Here the statement fails at finitely many h0.
  - Support 1640 unknowns, square 1025; deg D mod 2147483629 is 384 (degasc_rev) and 373 (rev).
  - Singular's eliminant of the system mod p has degree 248 (after removing t^3), is even, and has factor degrees
    106, 56, 56, 13, 13, 2, 2.
  - It divides both D mod p and their gcd (degree 308 without t). So the gcd test sees genuine exceptional values when
    they exist (`runs/control_stage9.txt`).
- **Order choice.** `probe_orders.py` computed D mod 2147483629 for 8 orders.
  - All five degree-ascending orders share a non-t factor of degree 88 mod p.
  - degdesc and nat share one of degree 224.
  - rev shares nothing but t-powers with degasc_rev. This pair was used, and the exact gcd confirms it.
- **Reproduction.** `bash swarm/M54/run_all.sh` (repository root; about 10 min, under 1 GB; `M54_WORK` sets the work
  directory) reruns everything: dump, SLP and both SLP checkers with faults, line file, support, structures, series mod
  170 primes (0.65 s per prime), Pade, CRT, both identity checks with faults, gcd, the second-engine slices and the
  positive control. The
  certificates (33.9 MB and 61.2 MB JSON) are not in git; the rerun regenerates them, to be compared by their content
  sha256 above. The rerun at 10:34-10:41 (separate work directory) reproduced everything:
  - the dump (byte-identical) and the SLP with its checks and faults;
  - the line file, support and structures (identical);
  - both certificates with the SAME content sha256, both identity checks and the faults;
  - gcd t^7 and the three e50 slices (`runs/rerun_summary.txt`).

Trust base:
- the exporter qexp and Fact E (M31; accepted in outline by M31's referee; e50 agrees at three sample points);
- the passage from fields to these conditions (M25 Lemma 1, M27 Theorem A), as for M31 Theorem 1;
- M31 Theorem 1' for n_3;
- M31's two SLP checkers, python-flint, Singular.
Not trusted: the generators. These are `reduce_ld.py` with M31's `linear_elim` (choice and order of the pivots), the
support lift, the pivot columns, the series, Pade and CRT. A wrong candidate would fail the exact checks.

Scope: nominal stage 10, the line g0 = -16 h0 with h0 != 0, s0 = 0, n_2 = 0. At stage 9 the line is NOT decided for
all h0: M31's referee found mod p an even polynomial of degree 248 in h0 whose roots carry stage-9 solutions with
s_1 != 0.
