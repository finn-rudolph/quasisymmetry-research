Last updated 2026-11-19 04:50 by M49 (Claude Fable 5.2)

# M49 cluster requests

All commands from the repository root of a checkout of branch `swarm`, project Python (python-flint 0.9, numpy); no
msolve, no Singular. The lane has ended; nothing waits for the answer inside the lane.

## OCERT

**What.** An exact certificate over Q(h0, g0, s0) for condition (O) of `swarm/M46/theorem.md` Sec. 6 (the last open
hypothesis of generic validity of (AX)(i) apart from the single-engine (c)): 38 independent functionals Lam_s(p) on
the 792 monomials of degree <= 7 in the five local variables at the boundary orbit O*(p), rational in p, that
annihilate I(p) + m^8 (I(p) = the ideal of the 19 chart polynomials of the symbolic stage-10 core). Then
dim D_7(I(p)) >= 38 for every p with g0 (16 h0 + g0) != 0, hence L(O*(p)) >= 38 - 21 = 17 wherever the reduced
boundary germ is the plane triple point (generic p), which is (O).

**Why it is small.** Measured (M49 `result.md`): in the RREF basis for the column order 'lex' the functionals have
2429 non-zero values, each N(p) / (g0^a (16 h0 + g0)^b) with a, b <= 10 and N of total degree <= 29 (partial degrees
<= 14, 27, 11 in h0, g0, s0; N(-p) = (-1)^deg N(p)), identical on two lines through p0; the per-entry data are in
`swarm/M49/runs/k5lex_meta.json`. So N lives on 1529 (even) / 1617 (odd) monomials, and 1700 random points per prime
determine it, with 83 / 171 points left as a check.

**Steps** (driver `swarm/M49/cluster/ocert.py`; its doc string lists the files).

    python swarm/M49/cluster/ocert.py prep            # once, before the array: 1 core, 2 GB, 5 min
    python swarm/M49/cluster/ocert.py points $i       # array i = 0..23 (one 31-bit prime each): 1 core, 2 GB, 1 h limit
    python swarm/M49/cluster/ocert.py cert 12         # after the array: 1 core, 16 GB, 2 h limit
    python swarm/M49/cluster/ocert.py verify          # after cert: 1 core, 32 GB, 12 h limit

- `points`: 1700 evaluations of the modular engine (`m49lib.k5_at`, 0.25 s each on the workstation, 0.4 s when three
  run side by side): 8-20 min per task; restart-safe (an existing file is skipped), mit_preemptable is fine. Each
  task prints `stray non-zero values 0; violations ... [0, 0, 0]`; anything else is an error.
- `cert K`: interpolation mod the first K primes (every fitted numerator is checked at the held-out points: the line
  `entries failing the check: 0`; an assertion stops the run otherwise), Chinese remaindering on K - 1 primes,
  rational reconstruction, comparison with the K-th prime. It ends with `RESULT: certificate written` or
  `RESULT: MORE PRIMES NEEDED`: then rerun with `cert 18`, then `cert 24` (the coefficients on a line needed 235
  bits = 8 primes; those of the entries of degree <= 8 in three parameters 164 bits; 12 may not be enough).
  The certificate `swarm/M49/runs/cert_full.json.out` is large (estimated 50-200 MB): keep it on the cluster.
- `verify`: `verify_exact.py` (fmpq_mpoly; it uses the certificate, the core file and flint only, not the modular
  engine) checks as polynomial identities: (n) Lam_s(s') = delta; (b) Lam_s(Phi_j) = 0 for the 19 polynomials
  (722 identities); (a) closedness of the span under multiplication by the five variables (about 6300
  identities). Its doc string has the argument that (n), (a), (b) give dim D_7 >= 38. Then a negative control (one
  coefficient changed) that must print `detected`.
Total about 5-10 core-hours. It would also fit on the workstation (4 cores, 0.3 GB per process, 1-2 h).

**Tested locally** (`swarm/M49/NOTES.md`, 04:41-04:46): the three scripts end to end (1) in line mode: the complete
certificate on the line p0 + t (2,3,5) over Q(t), 12 primes, 22028 coefficients, verified exactly in 3 s, control
detected (`runs/verify_line_2_3_5.txt`); (2) in three parameters for the 1453 entries of degree <= 8 (8 primes x 100
points): 11 complete functionals verified exactly over Q(h0, g0, s0) (`runs/verify_mini8.txt`). NOT tested: the
full-size run (the size of `cert` and the time of `verify` are estimates).

**Answers and meaning.**
- `RESULT: CERTIFICATE VERIFIED: dim D_7(I(p)) >= 38 over Q(h0, g0, s0)` and `negative control ... detected`: (O)
  holds, exact (one engine; to be refereed together with `verify_exact.py`, 250 lines). With M46 Theorem 1 and
  Lemma E this gives (b10), and with (a), (c) generic validity of (AX)(i) (M46 Theorem 2). Please copy the stdout of
  `cert` and `verify` to `rounds/R8/cluster_out/M49_OCERT/`.
- `RESULT: FAILED` with violation counts: the certificate or a script is wrong; this is NOT evidence against (O)
  (the modular evidence stands). Report the counts per condition.
- An assertion in `cert` (`support too small or wrong parity`): the degree data of `k5lex_meta.json` are too small
  for some entry; rerun `cert K --noparity` needs 3146 + 5 points per prime (`OCERT_NPTS=3200` and a new
  `OCERT_TAG`), or report.

**Priority.** Decides the status of (O) (and so of generic validity of (AX)(i), given (c)); small. Not urgent for
Q2 as a whole (generic validity does not close Q2: M43 REVIEW).
