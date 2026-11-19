Last updated 2026-11-19 11:16 by M55 (Claude Opus 5.5)

# M55 cluster requests

All commands from the repository root of a checkout of branch `swarm`, project Python (python-flint 0.9, numpy, scipy);
Singular on PATH for `verify2` only. No msolve. Everything below is exact arithmetic or proposes a candidate that is
then checked exactly; nothing is decided mod p.

## L1CERT

**What.** The first link of the chain that proves (AX0)(ii) at stage 10 (W has a simple zero on the symmetry line at
the crossing, s = 0) exactly over Q for every complex h != 0 (`swarm/M55/NOTES.md`, `theorem.md` when written): a
certificate D(h) * k3v3 = sum_i C_i(h, x) F_i(h, x) in Q[h, x] for the line system `swarm/M55/runs/L1_k3v3.json`
(43 equations of M34's exporter path over Q[h] + the guard row T2*g_1 - 1; rhs k3v3), in TWO column orders, with
gcd(D_1, D_2) a power of h. Once k3v3 = 0, the rest of the chain is tiny and already certified locally (links 2-4:
k4v4, k3v1, k4v2; gcds h^4, h, h^3), and the five targets of (AX0)(ii) lie in the ideal of these four coordinates.

**Why the cluster.** Measured locally (gate, 19 Nov, one prime): support 7131 unknowns (Singular lift mod p), square
pivot system 5460 x 5460, entry h-degree <= 18. Order degasc: deg D = 1001, numerators of degree <= 1005, 2819
non-zero unknowns, 1.38 million non-zero coefficients; order degasc_lex: deg D = 988, 2888 non-zero unknowns, 1.40
million coefficients. Per prime: one dense inverse 5460^2 (about 2 min) + 2200 series steps (about 1.5 min) + the
per-prime reconstruction (10-16 s); peak 1.3 GB. The coefficients need about 150-250 primes of 31 bits (estimate from
the degree; the common-denominator reconstruction needed 45 primes where M53 used 169 on its largest link). So about
30-40 core-hours in one-core tasks, then a reconstruction and two exact checks that need 32-128 GB.

**Pipeline validated locally** on M53's refereed largest link ((AX0_2)(ii), k4v4, order degasc_r1, square 981): the
same per-prime tasks and `recon_fast.py` reproduce M53's certificate exactly (content sha256 74f4674a...c079, as in
`swarm/M53/REVIEW.md`), with 170 or with only 45 primes.

**Steps** (driver `swarm/M55/cluster/l1cert.py`; its doc string lists the files; outputs under
`L1CERT_OUT=<outdir>`, e.g. `out/M55/L1CERT`; keep them on the cluster):

    # 1. array, two orders x 20 tasks (task t = primes 12t .. 12t+11): 1 core, 3 GB, 2 h limit each, mit_preemptable OK
    L1CERT_OUT=<outdir> python swarm/M55/cluster/l1cert.py pp degasc     $SLURM_ARRAY_TASK_ID      # tasks 0..19
    L1CERT_OUT=<outdir> python swarm/M55/cluster/l1cert.py pp degasc_lex $SLURM_ARRAY_TASK_ID      # tasks 0..19
    # 2. after each order's array: 1 core, 48 GB, 4 h
    L1CERT_OUT=<outdir> python swarm/M55/cluster/l1cert.py recon degasc
    L1CERT_OUT=<outdir> python swarm/M55/cluster/l1cert.py recon degasc_lex
    # 3. after each recon: two independent exact checks of that certificate: 1 core, 128 GB, 12 h each
    L1CERT_OUT=<outdir> python swarm/M55/cluster/l1cert.py verify  degasc         # (and degasc_lex)
    L1CERT_OUT=<outdir> python swarm/M55/cluster/l1cert.py verify2 degasc         # (and degasc_lex)
    # 4. after both recons: 1 core, 16 GB, 1 h
    L1CERT_OUT=<outdir> python swarm/M55/cluster/l1cert.py gcd degasc degasc_lex

- Step 1 is restart-safe (a prime whose `pp_<P>.npz` exists is skipped), so preemption costs only the running prime.
  Each prime prints one line `prime i (P): deg D ..., series ... s, total ... s, peak RSS ... GB`; an
  `ERROR: reconstruction not certain` (exit 3) means N is too small: rerun the task with `L1CERT_N=3000`.
- Step 2 ends with `RESULT: certificate written: ... (content sha256 ...)` or `RESULT: MORE PRIMES NEEDED`. In the
  second case run step 1 for tasks 20..29 of that order (primes 240..359) and step 2 again.
- Step 3: `cert_line.py verify` prints `RESULT: IDENTITY VERIFIED: D(t) = sum C_i F_i exactly ...` and `negative
  control ...: detected`; `verify2_sing.py` (independently written: own parsing, integer scaling, Singular in
  characteristic 0) prints `COFACTOR_TERMS <n>`, `REMAINDER_TERMS 0` and `RESULT (verify2, Singular): IDENTITY
  VERIFIED`. Peak memory is an estimate (about 5-20 GB for the sums; Singular's text input is about 2 GB): if verify2
  is killed for memory, please report the peak; it is not a failure of the certificate.
- Step 4 prints the factorisation of both D over Q and `RESULT: gcd IS a product of the guards ['x']` (x = h).

**Please return** (copy to `rounds/R8/cluster_out/M55_L1CERT/`): the stdout of steps 2, 3 and 4, the per-task logs of
step 1 (or their last lines), and the `stats` of both certificates (`python -c "import json; c = json.load(open(...));
print(c['stats'], c['content_sha256'])"`). The certificates themselves (about 2 GB each as JSON) stay on the cluster;
their content sha256 go into `theorem.md`.

**Answers and meaning.**
- Both certificates VERIFIED by both checkers and gcd = h^k: link 1 is exact; with links 2-4 (local, exact) and the
  exact reduction, (AX0)(ii) at stage 10 holds for every complex h != 0, exact over Q (computer-assisted; to be
  refereed). h = 0 is a separate local statement.
- gcd with another factor f(h): either a shared artefact of the two orders or a genuine exceptional h. The lane then
  tries a third order / a support point at a root of f (`supp_root.py`); a second request only if needed.
- FAILED in an exact check: a bug in the pipeline or the certificate, NOT evidence against (AX0)(ii) (the mod-p
  evidence stands). Report the counts.

**Priority.** The only cluster request of this lane; it decides whether (AX0)(ii) (simple zero) becomes exact over Q.
The lane does not wait for it (h = 0 and the write-up continue locally).
