Last updated 2026-11-24 11:46 by the orchestrator (Claude Opus 5.5)

# M85: M83's route on the line g0 = 6: the pending units, the residue classes, the class t = 3

Follow-up lane of M83, built on M83's referee report (`swarm/M83/REVIEW.md`, "Open ends" 1 and 2). There was no
separate prior-art check: the review is the prior art. Kind: **target lane**. Model: Fable.

## Background

(AX)(ii-a)'s first target (graph fact f55883cb, CLAIM: a mod-p UNIT on the whole plane) needs a proof that the
mod-p unit ideal excludes the characteristic-0 jets. M83 built an integral-model route and worked one line, g0 = 6
(t = h0), at p = 65521:
- A jet that is not integral at a place v above p reduces to a boundary point of a chart (Lemma V, Lemma V').
- It is excluded there by the thick-boundary Nakayama step (fact cec55bc5, proved). That step has two halves:
  - (T1), a mod-p statement, checked by a certificate D(t) (Lemma C);
  - (T2), flatness in characteristic 0, checked by Lemma G' with a basis reconstructed over Q(t) and verified in
    Singular.
- Stratum (a) is covered by ten units and two empty corners. The referee accepted the lemmas and the cover.
- Six units are closed: a3vwt and crt exact; nr2wt, nr3wt, a2vwt and cvt accepted in outline. Four are open: Bs,
  Bn, cut, Z2.
- The referee's main correction: the exceptions are **residue classes t mod v**, each holding infinitely many t, not
  a finite list of values. Classes that are artefacts of a basis or a variable order can be cleaned at the same
  prime. Classes around a genuine characteristic-0 special value need a local mixed-characteristic analysis.
- t = 3 (g0 = 2 h0) is exceptional in all nine units.
- The referee's assessment: at most about 10 % that the route proves f55883cb on the whole plane. The deciding
  question is whether a genuine special class can be closed at all.

## What is wanted, in this order

1. **Put in M83's cluster results** (the referee's Open ends 1):
   - Pending at launch:
     - RECON400: Bn, Bs, qtT, Lemma G' with 400 primes;
     - RECON72 utT (= cut);
     - Z2U: the Z2 families and recon; its cert is in, D of degree 2;
     - T1HIGH nr2wt t1fam.
   - What each answer means: `swarm/M83/result.md` Sec. 5, plus the referee's corrections in Open ends 1. In
     particular, a "dropped primes" line is harmless only if 65521 and 65519 are not dropped (REVIEW Errors 2), and
     a reconstruction that fails at 400 primes is unfinished, not failed.
   - Results so far: `grep 'M83/' rounds/R10/JOBS.md`; logs in `rounds/R10/cluster_out/M83_*/`.
   - The orchestrator sends you each further result as it arrives. Do not wait for them: go on with items 2 and 3
     and put each result in when it comes.
2. **Clean the exceptional residue classes on the line at 65521** (IDEAS I63; REVIEW Errors 1 and 4).
   - For each closed or closing unit, test (T1) pointwise at each root of D(t) and of the family leading
     coefficients (over F_(p^d) for factors of degree d). Redo (T2) with a second variable order where a class
     comes only from (T2)'s leading coefficients. Drop part (b) of the lists where part (a) exists.
   - Then classify what is left: **genuine** (J_k really jumps over Q at that value; test at the rational point
     itself, as M83 did for t = 2/3) or an artefact.
   - Deliverable: the list of genuine special values on the line, with the evidence for each.
3. **The decisive test: close the residue class t = 3 mod v** (REVIEW Open ends 2(b)).
   - That is a weighted blow-up of the base at (p, t - 3) (Lemma V' on the parameter), with Corollary T in its
     charts, for the units where t = 3 is exceptional.
   - Either close the class (CLAIM at one prime, with the lemmas it uses written for a referee), or find the
     concrete obstruction that stops this method there.
   - **This answer is the lane's main deliverable.** If the class closes, its cost times the number of genuine
     special lines prices the plane. If it does not close, the route will not reach the plane, and the lane should
     say what would be needed instead.

**Stop** when item 3 is answered either way (`rules/LANE.md` item 7). Do not start plane computations; list them
under Next steps.

## What we learn

- If item 3 closes: the first evidence that the special loci are tractable, and a cost model for the plane (the
  referee's step "price the plane").
- If it fails: the integral-model route for (ii-a) is not viable at the special loci. That is a structural finding
  in its own right: say what the obstruction is, for example what the fibre over t = 3 looks like.
- Either way, the cleaned lists tell whether the special values (U31: 3, 6, 27/5, 9/4, 2/3, -98/129) have a common
  explanation.

## Required reading

- `swarm/M83/REVIEW.md`: all of it, above all Verdicts 6-11, Errors 1-2, Open ends, and the addendum.
- `swarm/M83/result.md`: Sec. 2, 3 and 5.
- `swarm/M83/theorem.md`: Sec. 2-3 (Corollary T, Lemma G'), Sec. 6 item 3 (bad strata), Sec. 9 (Lemma C, the
  cover, 9.3-9.4).
- `swarm/M83/NOTES.md`, "FINAL STATE".
- Facts: `swarm/sw facts show cec55bc5`, `80ed3538`, `f55883cb`. Knowledge K84 (`knowledge/methods.md`), K53.
- `rounds/R10/IDEAS.md` I60-I64, U31.

## Tools

M83's scripts are in `swarm/M83/work/`:
- `units.sh` (charts and orders);
- `t1cert.py` (Lemma C);
- `tfam.py` (families);
- `trecon.py` (Lemma G');
- `lists.py`, `corner.py`, `orders_at.py`;
- the line generator: `swarm/M72/prior/chart72.py`, and over Q `swarm/M83/work/chart72Q.py`.

Copy them into `swarm/M85/work/` or call them by path; do not edit M83's files. The referee's checks are in
`swarm/M83/review/`, including an independent chart transform and Singular certificates.

## Standards and resources

- Evidence words as in `rules/COMMON.md`. One prime is CLAIM. For a decisive mod-p step, a second prime (65519) is
  cheap: run it.
- State every exclusion as residue classes t mod v.
- Cores 12-15. No time limit.
- **The cluster is free and you should use it** (`rules/LANE.md`, Cluster requests). Request any computation that
  does not fit the workstation in minutes, and pause for it if your next step depends on it; never spend effort
  fitting a computation into the workstation. M83's cluster driver is `swarm/M83/cluster/job.sh` (usage at its
  top). For more primes than M83's lists, use `swarm/ORCH/cluster/m83_recon_more.sh`. Write your own requests in
  `swarm/M85/cluster/README.md`.
