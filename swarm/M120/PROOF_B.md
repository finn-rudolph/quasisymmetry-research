Last updated 2026-11-29 22:05 by M120 (Claude Fable 5.2)

# The first target of (ii-a) at every (h0, g0), at stage 17: write-up (conditional until 3 Dec, now proved)

**Status on 3 Dec: proved.** (Added by the orchestrator, in the referee's wording, `swarm/M120/REVIEW.md`, addendum
2026-12-03, Important 2.) CERT21F (job 31411073) printed `CERTIFICATE OK: 379038-bit DEN * (k^2*g^17*r2) = sum of
359834 terms NUM * m * F_j; line univ, zero [], extra [], degree [21]; sha256 of the file
c1323f72033935881750a8d0c7b9750f6752e35bc7b0e14ebba6b60df6abe628`. So A = 2, I = 0, C = 17, D = 21, n = 379038,
N = 359834. The file is `../out/M120/LUPROBE21B/cert_D21_k_2_g_17_r2.cert` (34.1 GB). The referee's check: REFCHK21
(job 31478324), REFCHECK OK and CERTIFICATE OK; `swarm/M120/REVIEW.md`, addendum 2026-12-03.

The original status, kept for the record: Status on 29 Nov, 21:35: no certificate exists yet. This is not a proof. (Degree 18 is excluded: LUCERT18
found no universal form there; the models point to degree 21: `result.md`, P2 and P3.) The lane ends tonight, so the
write-up is prepared in advance. It becomes a proof when one of the cluster jobs LUCERT19, LUCERT20B, CERT21B
(after LUPROBE21B), UNIVCERT7 or UNIVCERT7B ends with a line

    CERTIFICATE OK: <n>-bit DEN * (k^A*b^I*g^C*r2) = sum of <N> terms NUM * m * F_j; line univ, zero [], extra [], degree [D]; sha256 of the file <H>

and a referee has repeated the check below on the certificate file. The values A, I, C, D, n, N, H are read from
that line (an exponent that is missing in the line is 0). If no job prints this line, nothing here holds; see
`result.md`, Section 6, for what the other endings mean.

## Statement

**Theorem B (proved on 3 Dec by CERT21F; conditional until then).** Let (h0, g0) be real or complex with g0 != 0, and h0 != 0 if I > 0. Then every chi in
J_17(h0, g0, 0) (`statements/AX.md`, 4.6) has nr2 = 0.

With Theorem A of `PROOF_A.md` (h0 = 0, stage 15) this gives the first target of (ii-a) at every (h0, g0) with
g0 != 0: stage 15 over h0 = 0 and stage 17 elsewhere (the statement lets the stage depend on the point).

Relative to: the necessity of the 47 selected stage-17 equations for a jet in J_17(h0, g0, 0)
(`swarm/M112/astra/PROOF.md`, Sec. 1-2; Sec. 2 is written for a general cutoff M, here M = 7) and their export into
`swarm/M120/lane/raw_m7.json` (sha256 0242d4974ba69cd034099073bd8253095addbe5d974f018bd1705090294671b6). Two
programs give these 47 polynomials: the astra-AX exporter `swarm/M112/astra/verify.py` (Singular; run through
`lane/sysgen7.py`, which skips only the exporter's count check written for M <= 6) and `lane/exporter2.py`
(python-flint, written from the formulas of M112's PROOF.md; cluster job EXPORTER2: `47 of 47 .. (ALL)`). Both
start from M112's recursion; neither derives it from T and D.

## The algebraic statement

Variables: b = -h0, g = g0/2 and the 23 unknowns r_k, i_k (k = 2..7), b_k (k = 2..6), t_k = t_{k,1} (k = 2..7).
Let f_1, .., f_47 in Q[b, g, unknowns] be the polynomials of `raw_m7.json` in the file's order (groups 2..7 with
1, 2, 5, 8, 13, 18 polynomials). Every jet in J_17(h0, g0, 0) gives a common zero of them with these b, g, r_2.

**Proposition (proved on 3 Dec by CERT21F; conditional until then).** b^I g^C r_2 lies in the ideal (f_1, .., f_47) of Q[b, g, unknowns].

Theorem B follows: at a jet all f_j vanish, so b^I g^C r_2 = 0, and b^I g^C != 0.

## The certificate

Weights: 1 on kappa (a new variable, k in the files), b, g; k on r_k, i_k, b_k, t_k. F_j = c_j f_j^h, where f_j^h
is f_j homogenised with kappa to its top weighted degree and c_j is the least common denominator of its
coefficients. The certificate is an integer DEN != 0 and N triples (j_i, m_i, NUM_i), m_i a monomial in kappa, b,
g and the unknowns, NUM_i an integer, with

    DEN * kappa^A b^I g^C r_2 = sum_i NUM_i m_i F_{j_i}      in Z[kappa, b, g, unknowns], weighted degree D.     (*)

At kappa = 1 this is the Proposition. The homogenisation is only how (*) was found.

File: on the cluster, `../out/M120/<JOB>/cert_D<D>_*.cert` (CERT21B writes into `../out/M120/LUPROBE21B/`; for UNIVCERT7 and UNIVCERT7B:
`univ_m7_D<D>_k<A>_b<I>_g<C>_r2.cert`); its sha256 is H. Line 1 is a JSON header (line "univ", degree, target,
variable order, sha256 of raw_m7.json), line 2 DEN in hex, then one line per triple. Expect 2-10 GB.

## How (*) is checked

    python3 swarm/M120/lane/certcheck.py CERTFILE swarm/M120/lane/raw_m7.json

prints the line above and exits with status 0 only if (*) holds. It uses the standard library only, rebuilds the F_j
from `raw_m7.json` by its own code and compares the two sides as dictionaries monomial -> integer. The jobs run it
after `lane/maccert.py` has made the same test with other code (packed exponents) on all monomials of degree D.
Nothing else is trusted: the elimination mod p (`lane/luprobe.py`, `lane/dixon_abcd.c`) or the Groebner basis
mod p (Singular) only choose columns and rows; the lifting only proposes DEN and the NUM_i.

A referee should check: (1) the checker's line, by running it; (2) the construction of the F_j in `certcheck.py`
(function `main`: the loop that fills `gens` and `scaled`; for "univ" the variables b and g are kept); (3) that
the header's `raw29_sha256` is the sha256 of `raw_m7.json` given above; (4) the step from (*) to Theorem B.
Both checkers were written by this lane.

## If the target has a power of b (I > 0)

Then (*) says nothing on h0 = 0, where Theorem A applies (stage 15; a jet in J_17 truncates to one in J_15, and
nr2 is a function of the 5-jet, so Theorem A holds for J_17 over h0 = 0 as well).
