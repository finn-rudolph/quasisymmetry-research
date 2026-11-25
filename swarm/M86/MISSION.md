Last updated 2026-11-25 07:35 by the orchestrator (Claude Opus 5.5)

# M86: the class t = 3 mod v on the line g0 = 6 (follow-up of M85)

Follow-up lane of M85, built on M85's result and its referee report. There is no separate prior-art check: the
review is the prior art. Kind: **target lane**. Model: Fable, effort xhigh. Cores 0-3.

## Background

(AX)(ii-a)'s first target f55883cb is now decided mod p in every piece at two primes (the plane chart AN `[1]` at
65521 and 65519 by msolve 0.11.0, checked 24-25 Nov: `swarm/M84/REVIEW.md` addenda). What is missing is the step to
characteristic 0. M83 built an integral-model route for it and worked the line g0 = 6 (t = h0) at p = 65521; M85 put
Corollary T in **family form** (t a ring variable), which closes units at a genuine special value of t, and the
referee accepted Proposition F, Lemmas C', G'', P, E, E', R (`swarm/M85/REVIEW.md`, verdicts).

What is open is M85's item 3: the residue class **t = 3 mod v** (g0 = 2 h0) at 65521. Closed there: a3vwt, crt, Bs;
Bn is void. Open: the five (T2f) verifications nr2wt, nr3wt, a2vwt, Z2, utT, and the corner units cut and cvt
(CERTP: D(3) != 0 with theta = the product; RADP: (R1) of Lemma R over t0 = 3). No obstruction has been found.
M85's referee estimates 15-20 % that the route reaches the whole plane if item 3 closes, about 10 % if it fails.

## What is wanted, in this order

1. **Put in the nine cluster answers that decide item 3** (`swarm/M85/result.md` Sec. 6, with the referee's
   changes in `swarm/M85/REVIEW.md` Open ends 1-2). Rows: `grep -n 'M85/' rounds/R11/JOBS.md` (and
   `rounds/R10/JOBS.md`); logs in `rounds/R11/cluster_out/M85_*/`.
   - In at launch: FRECON3 utT **HOLDS** at 65521 and 65519 (OUT row 11-24 22:26); FRECON2 a2vwt **HOLDS** at both
     primes (OUT row 11-25 07:27).
   - Running or queued: CERTP utP, vtP at 65521 (380G reruns after OOM at 128G and a bad node) and their 65519 twins;
     RADP utP, vtP at 65521 and 65519; FRECON nr2wt; FRECON2 nr3wt, Z2. Some may take one or two days.
   - For every answer check what Open ends 1 lists: the input hash (65521: 1ac4ce6cdf43872d; 65519:
     0f09dbe751965591; exact rows 248c1ead32914174), the checkout in the log, 65521 and 65519 not among the dropped
     primes for FRECON*. RADP "over t0 = 3: ... : 0" means Lemma R does not apply, **not** an obstruction (Errors 1):
     go to item 2. RADP "1" is a decisive mod-p step: it needs the 65519 answer or a second method (e.g. minAssGTZ of
     the corner locus) before it counts.
   - The orchestrator sends you each answer as it arrives. Do not wait for them: work on item 2 meanwhile, and pause
     (`rules/LANE.md`, Cluster requests, item 4) when only answers are left.
2. **Lemma R with lengths** (R11 IDEAS I66): p is a nonzerodivisor on M = S_q/J_q if M/pM has no embedded primes
   and, at each minimal prime, its length equals the characteristic-0 multiplicity; this allows a thick special
   fibre, which Lemma R (reducedness, `swarm/M85/theorem.md` Sec. 4) does not. Write the statement and proof for a
   referee, in general form (a noetherian ring flat over Z_(p), not only this line's charts): the same lifting step
   is what (AX)(i)'s Route C needs to lift its mod-p UNITs (I67), so state its hypotheses so that they can be checked
   by computations mod p plus multiplicities over Q. Then its first test on this line: the lengths at the minimal
   primes of the corner locus over t0 = 3 mod p against the multiplicities over Q, for cut and cvt (cluster if large).
   It is the fallback if RADP answers 0, and worth having either way.
3. **Decide item 3**: either the class t = 3 mod v closes for every unit (CLAIM at one prime, the decisive mod-p
   steps also at 65519, the lemmas written for a referee), or a concrete obstruction stops the method there (what the
   fibre over t = 3 looks like and why no lemma available closes it). **This is the lane's deliverable.**

**Stop** when item 3 is answered either way (`rules/LANE.md` item 7). Do not start plane computations. Under Next
steps, list the three plane probes of `swarm/M85/REVIEW.md` Open ends 3 (the (T1f) certificate of a3vwt with (h0, g0)
as variables mod p; I60's scaling check for one unit; Bs over Q(h0, g0) with a global mod-p etale test) with your
estimate of their cost given what item 3 needed.

## What we learn

- If item 3 closes: a genuine special class on a line can be closed at a fixed prime by the family form; no special
  line needs a lane of its own, and what it cost prices the plane.
- If it fails: the integral-model route stops at genuine special classes. Say what the obstruction is; that is a
  structural finding in its own right.
- Either way, Lemma R with lengths (if it holds) is a reusable lifting principle from mod-p computations to
  characteristic 0, for (ii-a) and for (i).

## Required reading

- `swarm/M85/result.md` (all; Sec. 6 is the reading of the answers), `swarm/M85/theorem.md` (Sec. 1-4),
  `swarm/M85/REVIEW.md` (all; above all Errors 1-3, Open ends 1-4), `swarm/M85/NOTES.md` (final state),
  `swarm/M85/cluster/README.md`.
- `swarm/M83/theorem.md` Sec. 2-3 and 9 (Corollary T, Lemma G', the cover); `swarm/M83/REVIEW.md` Open ends.
- Facts: `swarm/sw facts show 3bf648c8`, `cec55bc5`, `2e47fe33`, `80ed3538`, `f55883cb`. Knowledge K84 (methods.md).
- `rounds/R11/IDEAS.md` I65-I68.
- M61's referee is running (25 Nov): its `swarm/M61/REVIEW.md` may change what stratum (u) on g0 = 6 rests on (not
  part of item 3). Read it when it exists.
- The D_ell shortcut (only special loci meeting D_ell) does not work within a one-prime method
  (`swarm/M85/REVIEW.md` Open ends 4): do not pursue it.

## Tools

M85's scripts are in `swarm/M85/work/` and its cluster driver is `swarm/M85/cluster/job.sh` (usage at its top); M83's
in `swarm/M83/work/`. Call them by path or copy them into `swarm/M86/work/`; do not edit M83's or M85's files.
Singular through `qslib.singular.run` (fail-closed); CRT reconstruction through `qslib.exact.reconstruct`
(`qslib/README.md`). M85's cluster scratch (`out/M85/` on the cluster: families, bases) is still there; say in
`cluster/README.md` if a request of yours reuses it.

## Standards and resources

- Evidence words as in `rules/COMMON.md`. One prime is CLAIM. For a decisive mod-p step a second prime (65519) is
  cheap: request it at once, together with the first.
- State every exclusion as residue classes t mod v.
- Cores 0-3. No time limit.
- **The cluster is free and you should use it** (`rules/LANE.md`, Cluster requests): request any computation that
  does not fit the workstation in minutes, and pause for it if your next step depends on it; never spend effort
  fitting a computation into the workstation. Write your requests in `swarm/M86/cluster/README.md`.
