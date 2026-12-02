Last updated 2026-12-02 09:40 by the referee of the R14 composed claim (Claude Opus 5.5)

# Review: "the conclusion of Theorem 1, (N_sigma), holds today at CLAIM level" (R14 strategy panel)

The claim: `rounds/R14/strategy/opus.md` Sec. 1, "Where the critique, and the R13 record, understate the jet route".
Compared with `rounds/R14/strategy/fable.md` Sec. 1. This note checks the facts only. It does not judge the
proposals. It is read-only: I ran no computation.

Read: facts c288533e, 71997388, f785685f, 97361f4f, 0ff527cf, d8c90967, 7be14893, 6394de0d, 30948700, 4fdfb117,
fc3ae9bc, 7f470209, 2f15dd88, 1ca0e753, c0905ea4, 881d8f5d; `swarm/X40/REVIEW.md` verdict 13; `swarm/M88/REVIEW.md`
(Summary, "The guard plane h0 = 0", Errors 1); `swarm/M120/REVIEW.md` verdict 11 and Addendum 2026-11-30;
`swarm/M120/PROOF_B.md`; `rounds/R10/container_theorem.md` Sec. 1-3; `swarm/M126/BRIEF.md` (the problem);
`reports/guide.tex` Theorem 1 (thm:main); `rounds/R13/RESULTS.md`.

## Verdicts

**1. Do [0ff527cf] and [d8c90967] cover (AX)(i) at stage 11 mod p on the domain Theorem 1 needs? Yes, at CLAIM.**
- (i)'s domain. In (AX) at finite stages [71997388] and [f785685f], (i) is stated for real (h0, g0, s0) with
  g0 s0 != 0. Theorem 1 needs it only on D_ell = {g s != 0, g (g - 4h + 4s) > 0} [6394de0d, ACCEPTED].
- Coverage. [0ff527cf] covers all complex points with h0 g0 s0 != 0. It is a unit ideal mod 65521 and mod 65519,
  cluster-checked. The pivots are monomials in (h0, g0, s0), and the derivation over Z_(p) is ACCEPTED
  (M88 verdicts 1-2). [d8c90967] covers the plane h0 = 0 with g0 s0 != 0: a unit at both primes, rerun independently
  (I95_CHECK). Together they cover {g0 s0 != 0}, which contains D_ell. Both hold over the complex numbers, which is
  more than the real statement needs.
- g0 = 0 cannot occur at a crossing of a field as in Theorem 1. At the crossing, Hess_perp psi = c diag(-v/2, -g/2)
  with c != 0. Definiteness gives g v > 0, so g0 != 0, and W = 2 g0 != 0 [6394de0d, 1ca0e753]. A zero of W on the line
  belongs to (AX0) and Theorem A0, which assume a strict-extremum axis, not a definite Hessian. M88's referee states
  the same (Errors 1).
- s0 = 0 can occur. It is not part of (i): it goes through (ii) (item 2). Neither guard plane of (i) is missing.
- Caveat at the same grade. [d8c90967] lacks a positive control at stage 9 on a line of h0 = 0 (its `missing`). Its
  only control is a stage-8 core that is not a unit at random points. The grade stays CLAIM.

**2. May (i) at stage 11 and (ii-a) at stage 17 be taken together? Yes.**
- [71997388], [f785685f] and [97361f4f] state the finite-stage parts with a stage that "may depend on the part and on
  the parameter point". [c288533e]'s note says the same.
- The source is X40 REVIEW verdict 13, ACCEPTED. (AX) enters the proof of Theorem A once, on the jets of one analytic
  solution at one point. Those jets satisfy the conditions of every nominal stage, because T = D = 0 hold identically
  (M25 Lemma 1, Prop. 2). The proof uses no uniformity in the stage.
- For s0 = 0, the chain at the field's crossing is:
  - (ii-a) first target at stage 17 [7be14893] gives nr2 = 0 on all (h0, g0) with g0 != 0, h0 = 0 included
    (target kappa^2 g^17 r2 with I = 0, `PROOF_B.md`);
  - the second target at stage 10 [dc3f3ff7] then gives ni2 = 0;
  - (ii-b) at stage 10 [cefabb8d] gives s1 = n3 = 0.
- The stage-17 equations are the 47 selected equations of [c0905ea4] (proved, two exporters). They are necessary
  conditions on the same jets.

**3. Is "the conclusion of Theorem 1" the statement (N_sigma) [7f470209]? Yes, the same statement.**
- [7f470209] says so ("the conclusion of Theorem 1 without (AX)"). I compared the two texts clause by clause: guide
  Theorem 1 against `swarm/M126/BRIEF.md` (N) together with its (N_sigma).
- The clauses match:
  - Gamma is an embedded closed curve, and Omega a neighbourhood of it with sigma(Omega) = Omega and
    sigma(Gamma) = Gamma.
  - The field is a vacuum field: curl B = div B = 0.
  - Stellarator symmetry: sigma_* B = -B is d sigma B(x) = -B(sigma x).
  - The witness: div u = 0, [u, B] = 0, u.B = 1.
  - On Gamma: B != 0 is tangent to Gamma, and u || B.
  - The Hessian of psi on the normal planes is definite.
- Both are statements about a neighbourhood of the closed axis, a germ along it. Neither assumes global nested tori;
  ellipticity gives small tori near the axis. Both ask for a C^2 witness.
- Theorem 1 is slightly stronger, so Theorem 1 => (N_sigma) holds exactly.
  - A C^1 normalised witness suffices, and definiteness at one point of the axis suffices (X53 verdict 4, in
    [c288533e]'s notes).
  - The crossing structure is automatic. sigma reverses the orientation of Gamma (B is tangent to Gamma, nonzero,
    and d sigma B = -B o sigma), so sigma has exactly two fixed points on Gamma, both on l. Each is a crossing with
    W != 0 by item 1. My own one-line check, not a graph fact.
- No hypothesis differs, so no other implication is needed.

**4. The right statement, and what is exact and what is CLAIM.**
- Opus's composed claim is right as a CLAIM. Three points of the wording need correcting:
  - (a) The (ii-a) leg is **one prime** (2147483647). It is a membership of kappa^2 g^17 r2 in the degree-21 piece
    of the homogenised ideal (LUPROBE21B, one engine at degree 21; M120 Addendum: "CLAIM (mod p, one prime)"). It is
    not a unit ideal at two primes. "Mod p at two primes" fits (i) only. The composite is CLAIM because each input
    is CLAIM. This input is the weaker of the two: COMMON names two primes for a unit ideal, and M120's referee
    accepted one prime only because CERT21D will decide it exactly.
  - (b) "The only gap is the lift to characteristic 0" names two different gaps.
    - For (i), it is the lift of a unit ideal. A characteristic-0 solution escapes the test at p only if it is
      non-integral at every place above p: in a jet coordinate, in a parameter, or in 1/(h0 g0 s0), the guard
      boundary. This must hold at both primes. The valuative criterion is X50 [029cccaf]. M93's route at 65521 is
      open in the cases listed in [0ff527cf]'s `missing`.
    - For (ii-a), the gap is not a lift. A membership mod p does not imply one over Q: t is in L + pZ^n, not
      necessarily in L tensor Q. CERT21D (an exact certificate, running) settles it.
  - (c) "For all parameters" should read "for every field: no exceptional set of crossing data".
- Fable's sentence is the exact reading and is correct. It is conservative in one respect, see the second bullet of
  the corrected statement below.

**Corrected statement.**
- **CLAIM (composed here; inputs CLAIM).** Theorem 1's finite input, (AX) at finite stages [71997388], holds at CLAIM
  level on its whole domain, with no exceptional set:
  - (i) at the single stage 11 on all complex (h0, g0, s0) with g0 s0 != 0, which contains D_ell, unit mod 65521
    and 65519 [0ff527cf, d8c90967];
  - the (ii-a) first target at stage 17 on all (h0, g0) with g0 != 0, mod 2147483647 only [7be14893];
  - the (ii-a) second target and (ii-b) exact at stage 10 [dc3f3ff7, cefabb8d];
  - each part at its own stage (X40 v13).

  Hence, by Theorem 1 [c288533e] (ACCEPTED as an implication), (N_sigma) [7f470209] holds at CLAIM level for every
  field. The composition is a pointer argument, and I accept it. The conclusion's grade is CLAIM.
- **Exact today, with no CLAIM used.** (N_sigma) holds for every field whose normal-form data at one of its two
  crossings lie outside S0, where
  - S0 = (pi(E_T(R)) cap Z(R) cap D_ell) cup ((pi(E_A(R)) cap D_ell,0) x {0}) [30948700 with fc3ae9bc, Remark C1;
    4fdfb117];
  - S0 has dimension at most 2;
  - its s0 != 0 part lies in the explicit, unexpanded hypersurface {h0 g0 s0 Delta = 0} of degree <= 39,259
    [fc3ae9bc note];
  - pi(E_T(R)) itself has no known equation, and its dimension is at most 1 only at CLAIM.
- **Exact once CERT21D passes** (both checkers, and a referee). The s0 = 0 piece drops out, and S0 shrinks to
  S = pi(E_T(R)) cap Z(R) cap D_ell, of dimension at most 2. This is Fable's sentence. Fable presents the dimension
  bound as conditional on CERT21D, but it already holds today with the s0 = 0 piece included.
- The two readings agree. They differ in grade: CLAIM with no exceptional set (Opus), exact with an exceptional set
  of dimension at most 2 (Fable).

**Missing, per grade.**
- CLAIM, as composed: nothing beyond this read. It would be stronger with a second prime for [7be14893] (moot if
  CERT21D passes) and with the stage-9 positive control on h0 = 0 for [d8c90967].
- Exact: two pieces are needed.
  - (ii-a): CERT21D's `CERTIFICATE OK .. (k^2*g^17*r2) .. degree [21]`, the two-checker run, and a referee.
    [97361f4f] then becomes exact.
  - (i) over Q at some finite stage on the real points of S = pi(E_T(R)) cap Z(R) cap D_ell. There are two routes:
    - the characteristic-0 lift of the stage-11 units ([0ff527cf] `missing`: M93's edge cases B, C1, C2a, C2b, D,
      E and jet infinity; [d8c90967]: over Q);
    - exact certificates that cover Z's real points in D_ell (today: lines and points only).
  - Independence from the equations on: a second exporter at stage 11 (K57). The exact grade relative to qexp, like
    [fc3ae9bc]'s, does not need one.
- Proved: once both pieces are exact and refereed, (N_sigma) follows by pointers. Theorem 1 is already ACCEPTED, with
  no "in outline" left.

**5. Does the R13 record omit or misstate this? It omits it. No sentence in it is false.**
- `rounds/R13/RESULTS.md` Sec. 2, table row "| 1 | (i) [f785685f] | ...":
  - The State column lists only exact results and "two planes mod 65521 [ee476e90]" (stage 10).
  - It says "the real points of Z in D_ell undecided".
  - "Where it lives" gives "all of h0 g0 s0 != 0 mod p at stage 10: FAMILIES chart_h1 failed, not resubmitted".

  The row omits the stage-11 coverage of all of g0 s0 != 0 at two primes [0ff527cf, d8c90967]. That coverage is in
  [f785685f]'s own `missing` line ("Mod p all of g0 s0 != 0 is covered at stage 11 (CLAIM ...)"). The row
  above it, for (ii-a), does list its mod-p CLAIM. The asymmetry suggests that mod p nothing covers Z's real points.
  At CLAIM level they are decided.
- The row "| (N) [2f15dd88], (N_sigma) [7f470209] | ..." lists only "proved on classes". It omits the CLAIM-level
  reading of (N_sigma) through Theorem 1.
- The one-paragraph summary, "what remains are the real points of Z in D_ell, which exact methods reach only on lines
  and at points", is accurate: it says "exact methods". The record's referee (`RESULTS_REVIEW.md`) did not flag the
  omission. Its likely cause: the stage-11 facts date from round 11, before the record's span. Sec. 2, however, is
  a state table.
- Proposed State cell for the (i) row, to add: "all of g0 s0 != 0 at stage 11 mod 65521 and 65519 (CLAIM
  [0ff527cf, d8c90967]); over Q open (M93's lift)". For the (N_sigma) row, to add: "CLAIM through Theorem 1 with no
  exceptional set (`swarm/ORCH/review_R14_composed_claim.md`)".

## Proposed graph note (next merge; notes only, no status change)

For (N_sigma) [7f470209], under Notes:

    - At CLAIM through [[c288533e|Theorem 1]], with no exceptional set: its hypothesis [[71997388|(AX) at finite
      stages]] has CLAIM evidence on all of D_ell. (i) at stage 11 on g0 s0 != 0 by [[0ff527cf|...]] and
      [[d8c90967|...]] (65521, 65519); (ii-a) first target at stage 17 on g0 != 0 by [[7be14893|...]] (one prime,
      2147483647); the rest is exact ([[dc3f3ff7|...]], [[cefabb8d|...]]); each part may be at its own stage
      (X40 REVIEW verdict 13). Exact: only off a set of crossing data of dimension <= 2
      ([[30948700|...]] Remark C1, [[4fdfb117|...]]; with CERT21D, off pi(E_T(R)) cap Z(R) cap D_ell).
      `swarm/ORCH/review_R14_composed_claim.md`.

For (AX) at finite stages [71997388], under Notes (a pointer; the state stays in the parts):

    - Mod p on the whole domain: (i) by [[0ff527cf|...]] and [[d8c90967|...]] (stage 11, two primes), (ii-a) first
      target by [[7be14893|...]] (stage 17, one prime); with the exact parts this is Theorem 1's hypothesis at CLAIM
      on all of D_ell (`swarm/ORCH/review_R14_composed_claim.md`).

If the merge prefers an evidence entry to a note, put it on 7f470209 at level CLAIM, grade CLAIM. It depends on
c288533e, 6394de0d, 0ff527cf, d8c90967, 7be14893, dc3f3ff7 and cefabb8d. The status stays partial.

## Outside the task

`reports/guide.tex` has a stale status paragraph for Theorem 1 (last change 23 Nov). It says the implication is
accepted in outline, and that one part of (AX) is decided mod two primes and the other two at sample values. The
graph now has Theorem 1 ACCEPTED, (ii-b) and the second target exact, (i) mod p at stage 11 on its whole domain, and
(ii-a) mod one prime at stage 17. The statement of Theorem 1 there is still right.
