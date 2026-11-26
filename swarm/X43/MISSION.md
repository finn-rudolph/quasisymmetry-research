Last updated 2026-11-26 17:16 by the prior-art check X43 (Claude Opus 5.5)

# X43: the (ii-a) first target towards characteristic 0, phase 1: the one-prime route on the whole plane at 65521

You are lane X43 (Codex). Rules: `rules/COMMON.md`, `rules/LANE.md`.

- Model: Astra (`gpt-6-astra`, effort xhigh).
- Cores 8-11 (`swarm/.state/X43.cores`), 3 GB per process. `SW_MEM_GB` up to 6 for one run at a time when `free -g`
  allows; at most two heavy processes at once (the workstation has 15 GB and is shared).
- Kind: **target lane with a gate** (proposed by the prior-art check; the user chooses; an exploration lane with the
  same list is the alternative). This brief covers phase 1 only. Phase 2 needs the user's go on your priced list.
- No time limit; the stop criterion is below.

Read `PRIOR_ART.md` first. Its first test changed the question: mod p the statement is already decided at two primes,
stratum (n) on the plane fell, and the first plane probe ran on the workstation in 2 minutes. Do not redo these
runs; build on them (`prior/`, `prior/results43.txt`).

## Working style

- Think as long as the problem needs. Create `NOTES.md` at once, with a status line at its top. Write results (file,
  evidence word) and dead ends into it as they come; a successor must be able to continue from `MISSION.md` and
  `NOTES.md` alone.
- `swarm/sw sync X43 <TAG> "<one line>"` after each notable result.
- Every computation goes through `swarm/sw run X43 ...` (msolve through `qslib.msolve.run_msolve` or
  `prior/run43.py`; Singular through `qslib.singular.run`). Inputs, logs and answers go to `scratch/` (git-ignored).
  Commit generators, commands, sha256 and small result files (`.txt`, under 2 MB).
- Read other lanes' files and import their scripts by path (`swarm/M83/work/chartlib.py`, `units.sh`, `t1cert.py`;
  `swarm/M85/work/`, `swarm/M86/work/`; `swarm/M104/prof104.py`, `cal104.py`). Never write into their directories.
- The deliverables below are a map, not a checklist order. If a better formulation appears (one that avoids the
  recursion over exceptional curves, say), follow it and say why in `NOTES.md`.

## The question

Theorem 1 (c288533e) has two open hypotheses. One is the (ii-a) first target (f55883cb): at stage 10, for all
(h0, g0) with g0 != 0, no jet with s0 = 0 and nr2 != 0.
- It is decided mod 65521 and mod 65519, every piece (CLAIM; `PRIOR_ART.md` Sec. 0).
- Over Q nothing is decided beyond M31's 79 rational slices.
- Theorem 1's restricted container form (4fdfb117) needs it only over pi(E_A(R)). E_A has about 5e4 points and
  cannot be listed (K88; `PRIOR_ART.md` Sec. 2.2), so the statement is needed in full.

The route to characteristic 0 is the one-prime integral-model route of M83, M85 and M86 (K84). At one prime p = 65521
it sorts a putative algebraic solution by its valuations at a place above p into strata:
- (u) integral with nr2 a unit, excluded by the mod-p UNIT;
- (n) integral with v(nr2) > 0;
- (a) a non-integral jet coordinate, reduced to boundary points of finitely many charts ("units") and excluded there
  by the thick-boundary Nakayama step: (T1f) mod p and (T2f) in characteristic 0;
- (c1) parameters not integral;
- (c2), (c3) a guard in the maximal ideal.

On the line g0 = 6 the route has closed one special residue class after three lanes (3bf648c8). **Phase 1 asks what
the route costs on the whole region R = {h0 g0 (8h0 + g0) != 0} at 65521, with (h0, g0) as ring variables.** Close
what is cheap; formulate what has never been formulated ((c1)-(c3)); price the rest, so that the user can decide on
phase 2 with numbers.

## What is known (pointers; details in `PRIOR_ART.md`)

- (u): charts B and AN on the plane `[1]` at 65521 and 65519 (ae723db4, b9112a7a; at x2 g4, 21 min / 12 GB, M104).
  M83's Lemma S turns UNIT(B) and UNIT(AN) into UNIT(N).
- (n): M83's (n1) on the plane is `[1]` at 65521 and 65519 (`PRIOR_ART.md` Sec. 4.1; this check, one engine).
- (a) on the line g0 = 6: M83's cover by ten units and two empty corners (`swarm/M83/theorem.md` Sec. 9.2,
  ACCEPTED as a cover). The units are a3vwt, nr2wt, a2vwt, nr3wt, Bs, cut, cvt, crt, Bn, Z2; their specs are in
  `swarm/M83/work/units.sh`. Their state at 65521: `swarm/M83/REVIEW.md`, `swarm/M85/REVIEW.md`,
  `swarm/M86/REVIEW.md` verdicts, and fact 3bf648c8's "Missing".
  - Tools (ACCEPTED): cec55bc5 (Corollary T, Lemmas G', C, V, V'), 2e47fe33 (family form, Lemmas C', G'', E, R),
    0ccb5a02 (Lemma L1), 0a191581 (Propositions K, V).
- (a) on the plane, from this check (`PRIOR_ART.md` Sec. 4.3):
  - a3vwt's family J_2 with (h0, g0) ring variables: basis in 134 s / 1.7 GB; tau lies in it, so a3vwt's (T1f)
    holds on R with D = 1.
  - Bs over F_p(h0, g0): 28 s; 16 elements, vdim 20.
  - Input generator: `prior/gen43.py unit` (any unit spec, the plane or any line, `--extra` localisations,
    `--w` Kummer). Its line form reproduces M83's a3vwt input exactly.
  - Certificates: `prior/cert43.py` (D(t), one parameter), `prior/memb43.py` (membership, any parameters).
- Joint grading (`swarm/M83/REVIEW.md` v16; R10 I60): the wt-top pieces are jointly homogeneous in (h0, g0). For
  order-1 wt-units the plane's J_1 over a point with g0 a v-unit is the scaled image of the line's over
  (6 h0/g0, 6), so their (T2) follows from the line's. The line's (T2) classes become special slopes of the plane
  (t = 3 is g0 = 2h0, M98's zero-torsion line, 71ee0c04). (T1) does not scale. The lemma is not written.
- Weights (K70, M104 `result.md` Sec. 2; `PRIOR_ART.md` Sec. 4.4):
  - Unknown weights made (n1) feasible.
  - The guard weight is neutral or slightly harmful on easy unit families. It decided X2 and utP on the line (out of
    memory at 3 GB, against about a minute; utP's D(t) = 1, where M85/CERTP ran out of memory at 128-380 GB). It did
    not bring vtP or nr2wt (order 4) under 3 GB.
  - Calibrate per object: g1 against g4 on the line object, a minute each.
- Open on the line at 65521 (I81; M86 Next steps 2):
  - cut, cvt at the other roots of their D. utP's D = 1 with theta = T U may settle cut's (T1f) at every class.
  - crt at the roots of its D; Z2 at the two roots of its D.
  - nr2wt, nr3wt at the roots of M83's lists.
  - Bs, Bn at residues of degree > 1.
  - Strata (c1)-(c3).

## What is wanted (phase 1 deliverables)

1. **(n) checked.** The (n1) `[1]` at both primes by a second engine or exact linear algebra (`-l 2`; or Singular).
   Minutes.
2. **The plane's cover of stratum (a).** Re-derive M83's cover (Lemma V/V' with wt = (2, 4, 1, 1, 2), e, e'') with
   (h0, g0) as ring variables:
   - Do the charts, orders and the special points (Pb, Lambda', the vertex blow-up) move with (h0, g0) as the joint
     grading predicts?
   - On which curves of the plane does the cover change? (M98: off the guards the wt-boundary jumps only on g0 = 2h0;
     census.)
   - Output: the list of units on the plane with their orders, and the special curves where the list changes.
3. **(T1f) per unit on the plane at 65521.**
   - For each unit: the certificate D(h0, g0), the generator of (J : theta^k) ∩ F_p[h0, g0], or D = 1 by membership
     (`prior/memb43.py`). For corners use theta = T and theta = the product with M83's localisations.
   - Factor each D into curves.
   - Choose the guard weight per object as above.
   - A unit that does not fit 6 GB: write a cluster request at once (the thick units nr2wt, nr3wt, a2vwt at their
     orders; vtP). Do not shrink it to fit.
   - With two parameters the certificate is no longer "the first relation among t^i theta^k". Choose the method
     (bivariate normal forms, Singular `quotient` and `eliminate`, or msolve `-e` on a suitable ideal) and check it
     on the line, where M83's D is known.
4. **(T2f) for the order-1 wt-units by the joint grading.**
   - Write the lemma with its hypotheses: the flat base change t = 6 h0/g0 where g0 is a v-unit, and the scaling of
     the unknowns.
   - Check its key identity exactly on one unit (a3vwt or utT).
   - List the units it covers and those it does not (Bs, Bn, thick units).
   - Say what the line's remaining (T2) classes become on the plane.
   - Close the line's (T2) classes that the plane needs, where M86's tools do it in minutes (I81). Leave the rest
     priced.
5. **The e-units Bs, Bn on the plane** (I68). Lemma E needs an unramified boundary point, so find where it fails:
   - the ramification curve of their boundary families mod p, by characteristic polynomials or discriminants over
     F_p(h0, g0), in the form of M86's Lemma S;
   - what (T2f) needs off and on that curve: a basis over Q(h0, g0) in Singular (try it; price it if it does not
     finish) or a global Lemma E.
6. **(c1), (c2), (c3): formulations.** For each, write which compactification or chart of the parameter plane, which
   theta, which units, and what the mod-p and characteristic-0 inputs would be, with one probe each.
   - (c1): does the joint homogeneity reduce parameter infinity to (a)'s units?
   - (c2), (c3): near h0 = 0, stage 9 fails at finitely many g0 (b99154b5; the line's UNIT needs a degree-1316
     eliminant). Say what that does to the integral structure.
   - Or give the reason no formulation is available.
7. **The priced list** (`result.md`): every item of the route on R at 65521 that remains after 1-6.
   - For each: state, measured or estimated cost, and evidence word.
   - The exceptional curves with their degrees.
   - What each needs: a line-type analysis over the curve's function field, a point analysis, or a cluster basis.
   - A go/no-go recommendation for phase 2 with odds.
   - What the route needs for the lines h0 = 0 and 8h0 + g0 = 0 over Q: named and priced only.

## Stop criterion

Stop when 1-7 are done. An item may be "unfinished: cluster request <name> pending"; pause for answers only if they
change the go/no-go.

Stop earlier, and say so with its scope, if one item shows that the route cannot close R at 65521. Examples:
- a boundary family at a generic plane point is not p-torsion-free (no (T2f));
- a (c)-stratum has no formulation in this framework;
- a unit's plane certificate is out of reach even on the cluster (1.5 TB nodes).

## What we learn

- **If it works:** the plane's route becomes a finite, priced list. The cheap parts (order-1 units, (n), the
  formulations) are closed or written, and the exceptional curves are known with their degrees. The user then decides
  on phase 2, which closes the curves one by one, does (c1)-(c3) and the guard lines. Phase 2 is the only complete
  plan in sight for f55883cb over Q.
- **If it fails:** we learn where the one-prime method breaks on two parameters, and K84 gets its scope. The first
  target then needs another idea: a stage-11 formulation with a smaller boundary, a certificate (K67, priced out by
  M72/M82), or a structural argument. Theorem 1 then stays conditional on it whatever happens to (i).

## Standards

- Every `[1]`, certificate D, or membership mod p is a CLAIM at one prime. Name the engine and the input's sha256.
  - Kummer substitutions (unknowns, guard) keep `[1]` and the membership of polynomials in the original variables
    (7ec0b7a5; `PRIOR_ART.md` Sec. 4).
  - `-l 44` is sound for `[1]` at p in (2^15, 2^16). For memberships and bases use `-g 2` with exact linear algebra,
    or check the reduction in Singular, as `cert43.py` does.
  - Lint every input you did not write with `qslib.msolve.write_input`.
- A decisive claim that would change a fact needs a second engine or a second derivation (`rules/COMMON.md`,
  Standards). (T2f) statements are characteristic-0 statements: bases over Q or Q(h0, g0) are reconstructed,
  validated at p and verified in Singular (K84, Reconstruction).
- A run stopped at a local limit is unfinished, never a result. A non-unit `[1]`-test answer under `-l 44` is not
  sound: rerun with `-l 2` before believing it.
- Keep the scope of every statement explicit: which unit, which order, which theta and localisation, on which part
  of R (off which curves), which prime.

## Cluster requests

`rules/LANE.md`, Cluster requests. Request freely and size generously; do not fit runs into the workstation.
- References: the line's order-4/5 certificates took 569 s / 3.1 GB and 1547 s / 12.4 GB on 16 threads, and Z2's
  1 h / 22 GB (K84). On the plane expect up to 10-100 times that: 16-32 cores, 64-380 GB, both guard weights as
  twins.
- Commands from the repository root, generators committed first, input sha256 in the request. Mode `-g 2` for
  certificates.

## Not in scope

- The lines h0 = 0 and 8h0 + g0 = 0 over Q: name and price them only.
- Listing E_A; K67 certificates.
- X42 ((i) through E_T), M93 (lifting (i)), M104's open runs. Read them freely; do not work on them.
- If you see a use of your tools there (the same boundary machinery is (i)'s Route C), write it under "Next steps".

## Required reading

`PRIOR_ART.md` (all), `prior/results43.txt`; and the list in `PRIOR_ART.md` Sec. 6:
- facts f55883cb and its parts, cec55bc5, 2e47fe33, 0ccb5a02, 0a191581, 71ee0c04, 7ec0b7a5;
- K84, K86, K70 with M104's rewrite;
- `swarm/M83/theorem.md` Sec. 0-2, 6, 8-9 and `REVIEW.md` v16;
- `swarm/M85/theorem.md` Sec. 1-4 and `REVIEW.md` Open ends 3-4;
- `swarm/M86/theorem.md` Sec. 1-4 and `REVIEW.md` Open ends 3-5;
- R11 I65, I68, I80, I81.
