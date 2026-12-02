# M133 brief notes (brief writer, 2 Dec): no brief written

The lane as given is `rounds/R14/strategy/opus.md` P2: bring Theorem A_p to where Theorem 1 is. It has three items:
(1) make the footing of Theorem A_p ACCEPTED; (2) measure the stage-11 and stage-12 obstructions with free profile
tails over the whole domain; (3) estimate one full-domain mod-p run of (AX_p) in the form of W11ALL. The first test
finds item 2 already measured and item 3 answered no by the records. Item 1 is a referee-sized task of 2-3 hours, and
it removes no counterexample. I recommend not launching M133 as posed. At the end I propose a different route to the
same class (the stellarator-symmetric class with pressure), which also takes over X71's slot.

**Closest earlier work.**
- Theorem A_p [190c9e49]: `swarm/M35/theorem.md` Sec. 4-5 and `swarm/M35/REVIEW.md` verdicts 2 and 5-7. Lemma F_p is
  ACCEPTED. X53 verdicts 6 and 11 say "the pressure footing stays in outline". M26's pressure section is in
  `swarm/ORCH/referee_round3.md` (M26).
- (AX_p) [5120c321]: M35/S1; M47/G4, G4G, I11s, I11c and PB (`swarm/M47/REVIEW.md`; `rounds/R8/JOBS.md`).
- Counts with free tails: M100 [028c727c], at 3 primes, stages 4-14, 8 strata; X46 [58720bc9]: obstruction 11 at
  stage 11 and 22 at stage 12.
- Vacuum comparison: M88's W11ALL [0ff527cf].
- X70's brief notes, option 2.

**What is new in the problem:** nothing, beyond the footing reading that nobody has done since R11.

**First test** (by a helper of mine, cores 18-19, under 2 GB; `swarm/M133/brief/`; record reading plus one count).

- **Footing.** M35 REVIEW verdict 2: "Missing for ACCEPTED: the Cartesian identity with all jets symbolic (not only at
  sample points)". The closed forms were checked at random rational points only: `v3_cartesian.py` to level 6, and the
  referee's `cart8.py` to level 10, at 3 seeds. So the gap is an unchecked computation, not a missing step.
  - There is a catch. A_p's proof uses M35 Prop. 1 at every level up to the stage (E4..E10 at stage 11), because
    (AX_p) is stated through the engine. A symbolic check of E4 and E6 covers only Lemma F_p's inputs. There are two
    ways out:
    - (a) restate (AX_p) as the Taylor conditions of the PDE system itself, so that E8 and E10 become evidence only;
    - (b) audit the engine's encoding once: `swarm/M35/pline.py`, the `Ser` operations and `eqs()`, about 80 lines.
  - M26's pressure section was graded "in outline" for a reason that concerns its Theorem P, which A_p does not use.
    The pieces A_p uses are complete, except two transfers that are asserted (`stellarator_vacuum.tex` l. 1768,
    1777). The helper finds them routine (grad p = 0 on the axis gives (B.grad)B = grad F/2 there). Nobody has
    written them out.
- **Past (AX_p) runs with 3 or more free parameters** (from the JOBS rows, not the logs):
  - M47/G4 (4 parameters, s0 = 0, stage 10): (ii-b) s1 is a unit at both primes; charts nr3 and B gave no answer
    (F4 degree 16, 31-57 GB).
  - G4G (guard loci, 3 parameters): 9 of 12 targets are units; 3 gave no answer.
  - At stage 11, even single lines failed:
    - I11s and I11c: no answer at 20,000 s, 36-103 GB;
    - the (h^, g0)-plane: no answer at 10,000 s;
    - the h^ = 0 slice of (ii-a): no answer after 6 h.
  - Part (i) with more than one free parameter was never attempted.
- **Feasibility of item 3.**
  - Vacuum: a line takes 2 s and 0.09 GB; the full domain took 14-27 h and 161 GiB.
  - Pressure: the stage-11 core has 9 unknowns plus 5 parameters, against 5 plus 3 in vacuum. A numeric slice already
    takes 62 s and 2.2 GB, and a line does not finish.
  - So the full domain is beyond the cluster by orders of magnitude (heuristic).
- **Counts on new strata** (`strata_extra.py`, M100's `pcounts.py` with three new strata; `pr_*.txt`, about 26 s
  each; CLAIM, at random points of the coordinate space):
  - no drop in the stage-11 or stage-12 obstruction on the elliptic boundary a_1 = 0, nor on 80 h^ + 3 g0 = 0;
  - such counts cannot locate an exceptional set at all, since they never sample the solution variety.

**Likely failure point.** Item 2 reruns M100. Item 3 ends at "infeasible". Item 1 stalls at "outline" again unless
the lane does (a) or (b) above, and the lane cannot generate a stage-11 pressure system with one symbolic parameter
in 2 GB (3.3-3.6 GB measured).

**Critic's test.**
- With the footing alone, A_p becomes an ACCEPTED implication. A counterexample can still live anywhere in (AX_p)'s
  five-parameter elliptic region with p0 != 0 and four free tails, which is tested only on slices.
- A full-domain decision would leave only explicit hypotheses and the lift from mod p. It is not feasible.
- One concrete hard place: h^ = 0. There the rank drops (M100), D3 and D4 carry the factor h^2 (Lemma F_p), and (ii-a)
  is undecided at stage 11.

**Recommendation: do not launch M133 as posed.**
- **The footing is a referee task, not a lane.** It can start at once: route (a) or (b) above, the symbolic E4 and E6
  check in flint (not sympy), and M26's two transfers written out. 2-3 hours.
- **A better route to the same class, for the two pressure slots together** (my proposal; no first test of it was run
  beyond the pieces named):

  **The stellarator-symmetric pressure class near the axis, at all constants, by a census.**
  - Two of today's first tests combine:
    - With pressure, levels <= 4 have vacuum's shape: the same separants, and plausibly a flow on M23's 7 numbers
      inside one hypersurface with 11 constants (`swarm/X71/BRIEF_NOTES.md`).
    - M132's first test shows that an F_p-census of the symmetric set at all constants and all W is cheap in vacuum
      (3 min at p = 13). It has already found a candidate there: a rigid non-Killing point at special constants,
      which lifts 13-adically (unrefereed; `swarm/M132/BRIEF_NOTES.md`).
  - Unlike vacuum, the pressure system has known non-Killing solutions at level 4 (M23 Thm 6, X31's H = 0 component),
    and both die at level 6 [1c5c866f]. Their stellarator-symmetric members are positive controls for non-Killing
    detection.
  - Question: in the stellarator-symmetric class with pressure, are the level-4 germs at every constant exactly the
    Killing ones and the known families? Then levels 5-6 on whatever else survives.
  - Critic's test. If only Killing points and the known families appear at several primes, a symmetric counterexample
    with pressure can live, near its axis, only:
    - on a component with no F_p-points at the tested primes;
    - at the scope strata (W = 0 or Q = 0 at the symmetry points; kappa = 0 in Garren-Boozer variables);
    - outside the near-axis form (all lines closed; divergence of the series).

    There is no exceptional set in the constants. A new component would be the first new candidate with pressure since
    M23.
  - Gate (the first hour):
    1. the level-4 pressure system as polynomials with symbolic constants (M23's `engine_p.py` or X28);
    2. its symmetric fixed set and the parity of the conditions (as M128's `field_symmetries.py` did in vacuum);
    3. the dilation weights;
    4. the census dimension. Expected about 10 to 11 after the dilation, that is 13^10 to 13^11 points: about 200-2000
       times M132's vacuum census at p = 13. That is hours on the workstation, or one cluster job.
  - Order: after M132 has shown the census at the top rung of the vacuum problem (it runs today). Setup as for X71's
    slot (astra) or M133's (Fable), with 3 GB and the cluster.
