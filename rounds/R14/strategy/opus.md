Last updated 2026-12-02 by the strategy panelist opus (Claude Opus 5.5)

# Round 14 strategy: opus

Evidence words used below: **read** (in a graph fact via `swarm/sw facts show`, a review or a report), **composed**
(my own combination of read facts; no referee has seen it), **expect** (my judgement, unchecked). I ran no
computation.

## 1. Diagnosis

**The critic is right about the pattern, and it goes one level deeper than the critique says.** Each finite tool
fixes or samples the very data a counterexample is free to choose, then decides the generic case:
- the stage-10 lines fix the crossing parameters (h0, g0, s0);
- X64 fixed W;
- Job S, which the user has asked M128 to package, fixes the five symmetric constants (h_F, h_FF, omega_F, l_FF,
  l_GG) at random.

Job S is the X64 mistake one level up. The X64 referee states the gap: "a decision at random constants gives at most
generic (R4)", and after Job S "the exceptional symmetric constants ... are the remaining gap" (`swarm/X64/REVIEW.md`,
notes for da2ce361; Next steps 1).

The root cause on the geometric side has a name. Every identity of levels 3-4 is affine in seven constants that have
no sign (`reports/geometric.tex`, Theorem levels34; M126 `lane/result.md` S5). An argument at one point, or near one
shape, has to fix or bound them, and every exceptional set since R12 is where that fails: the limit sector
(a_F, a_G) != 0, the tube bound of Thm 13, the planar sextupole bound, X64's W.

**Where the critique, and the R13 record, understate the jet route.** For Theorem 1 the decisive evidence is not the
eight lines. Mod p, (AX) is decided on its whole parameter domain:
- (i) at stage 11 for every complex (h0, g0, s0) with h0 g0 s0 != 0, mod 65521 and 65519 [0ff527cf, CLAIM,
  cluster-checked], and on the plane h0 = 0 [d8c90967, CLAIM, rerun independently]; together they cover
  g0 s0 != 0, which contains D_ell;
- (ii-a) first target at stage 17 on the whole plane g0 != 0, mod p [7be14893, CLAIM]; CERT21D is its exact
  certificate;
- (ii-b) and the (ii-a) second target are exact [cefabb8d, dc3f3ff7];
- each part may be taken at its own stage [c288533e, note].

So, *composed*: **the conclusion of Theorem 1, which is (N_sigma) [7f470209], holds today at CLAIM level for all
parameters.** The R13 table omits the stage-11 row (it lists only the stage-10 situation for (i)).

What is left there is arithmetic, not geometry. Mod p, the stage-11 system has no exceptional set at all. A
characteristic-0 solution could only hide through bad reduction at both primes, or at jet or parameter infinity
(M93's unfinished lift, [0ff527cf] `missing`). One exact universal identity of the CERT21D kind closes that.

The critic is right that "every tested family passed" proves nothing about Z. The R13 sentence "the obstacle is the
size of certificates" is true for a different reason: the full-domain mod-p runs, not the lines.

**Consequence.** The geometric route's symmetric targets are dominated by evidence the project already has: Job S
reaches (N_sigma) at generic constants only, case A of the limit system only its small-W corner. Job S tests the
*method* (does level 4 suffice?), not the conjecture. The open mathematics is (N) without stellarator symmetry at
|W| bounded away from 0, where nothing applies (`swarm/ORCH/WORKING_MEM.md`), and the pressure branch.

**What a proof of (N) must use** (read: three accepted negatives, plus one filter I add, composed):
1. the definiteness of the metric, i.e. reality (M126 Thm 2 [1120cdc4]);
2. flatness beyond Ric(B,B) (X65 v7: a positive-definite tube with the full strong-QS structure, h_F < 0 and
   Ric(B,B) = 0; even with u Killing);
3. levels >= 3 (geometric.tex Sec. 3.3).
4. (my addition) **the trivial Euclidean holonomy of the closed axis.** Elliptic helical vacuum fields are Killing,
   have periodic axis data and h_F < 0 (M126 Cor. 3.1: elliptic Killing axes are helices). Each closes in the flat
   quotient of R^3 by its screw motion. So any argument that uses only periodicity of the axis data plus local
   equations is refuted by them. The loop identities (S4.1) and (LM), and every mean identity of M126 S4, are of this
   kind. A proof must use that the axis closes in R^3 itself, as the Killing proof does ("a closed Killing orbit is a
   circle"). X65's closure moments are the only use of this so far, and only to first order at planar curves.

## 2. Proposals, ranked

### P1. Make (N_sigma) a theorem: Theorem 1 with exact universal certificates

**Question.** Is there one exact identity, g0^a s0^b h0^c * 1 in the stage-11 ideal of (AX)(i), valid for all
parameters at once? Together with CERT21D for (ii-a), it would make Theorem 1 unconditional.

**Why it matters.** It is the shortest way from the present state to an unconditional theorem on the original
problem's most important class:
- no stellarator-symmetric vacuum field with nested tori about an elliptic axis is quasisymmetric;
- nearly every QS design in use is stellarator-symmetric (expect).

Everything else in Theorem 1 is ACCEPTED (Lemma F, propagation, the Killing maximum principle, the container form).

**Mechanism.** Theorem 1's mechanism is geometric, not patchwork: parity on the symmetry line, a regular singular point
at the crossing with universal indicial factors, propagation of zero strain, and the maximum principle for Delta*
against a Killing witness. Its finite input is decided mod p on the whole domain. A universal certificate is an exact
check of a decided statement, which is the role the user gives computer algebra. CERT21D is the template: one form,
kappa^2 g^17 r2, found at the universal degree 21 by a graded probe and certified by Dixon lifting.

**Critic's test.** If it succeeds exactly as hoped, a counterexample can live only without stellarator symmetry, with
pressure, at a degenerate axis (W = 0 at the crossing: Theorems B, A0, with their own inputs), with all field lines
closed, or with a witness singular on the axis. These are explicit hypotheses, not an exceptional set of data. What we learn about that place: the counterexample must
break the discrete symmetry that all designs have. That pins the problem to (N) and pressure, below.

**First lane (about 4 h, workstation; Opus or Fable).** M120's LUPROBE template applied to (i) at stage 11.
1. Take M60's three-parameter core as M88's W11ALL ran it (qexp + core60, weights (3,2,4,3,5)) and find the
   universal pure degree mod p:
   - the smallest D with a guard monomial times 1 in the degree-D piece;
   - first on one line through the origin and on the plane h0 = 0 (d8c90967's core: 70 rows, 14 unknowns, small);
   - then the gap to the line degree (M120 found +3).
2. Estimate the size of the exact Dixon certificate at that D for the full domain.
3. Write the job spec.

Success teaches: a go or no-go with a measured cost. Failure (no universal degree within reach) teaches that (i) needs
the lift instead (M93's charts), which is a different and known job.

**Main risk.** The universal degree for three parameters at stage 11 may be out of reach (W11ALL needed 161 GB mod p).
And the user has moved off this route. I rank it first anyway: it is the only proposal whose success leaves no
exceptional data, only explicit hypotheses.

### P2. Pressure in the stellarator-symmetric class: bring Theorem A_p to where Theorem 1 is

**Question.**
- Can the footing of Theorem A_p [190c9e49] be made ACCEPTED? Its parts are the pressure line system (M35 Prop. 1)
  and M26's pressure section (in outline), with Lemma F_p already ACCEPTED.
- Is (AX_p) [5120c321] decided mod p on its whole domain at stage 11, with free profile tails, as (i) is for vacuum?

**Why it matters.** It closes the scope gap the critic names. The original problem has pressure; Theorem 1 does not.
A_p with (AX_p) would say: every stellarator-symmetric QS MHS equilibrium with C != 0 and an elliptic axis is
axisymmetric.

**Mechanism.** The same architecture: Lemma F_p is ACCEPTED, and the odd sector of the pressure system has vacuum's
shape [67e22ac9]. At a random point the free profile tails absorb the whole stage-10 obstruction, while 11 directions
of obstruction remain at stage 11 (X46 [58720bc9], CLAIM). So the decisive stage is 11 or higher (read). (AX_p) has
five parameters and evidence only on slices.

**Critic's test.** If it succeeds, a counterexample can live only without stellarator symmetry, in class (a) (C = 0),
at a degenerate pressure axis, or with closed lines: hypotheses again, not exceptional data. With P1, the
stellarator-symmetric class is settled with and without pressure.

**First lane (about 4 h).** A referee-style reading of the pressure line system, the one footing piece still in
outline (M35 v2, X53 v6). Then a count with free tails:
- the dimension of the stage-11 and stage-12 obstructions over the whole (h^, g0, c0, p0, s0) domain, mod p at random
  points;
- a feasibility estimate for one full-domain mod-p run, in W11ALL's form.

Success teaches which stage decides (AX_p), and whether a full-domain run fits 380 GB. If instead the free-tail
obstruction vanishes on part of the domain, (AX_p) fails or needs higher stages there. That set would be the first
concrete place where a counterexample with pressure could live, worth knowing either way.

**Main risk.** Five parameters may put the full-domain decision beyond the cluster. Then the right output is the
footing alone (an ACCEPTED implication) and a precise statement of the open input.

### P3. (N) without symmetry at |W| ~ 1: make the closed axis the input, not a boundary condition

**Question.** Along a closed axis, do levels <= 4, together with the *full* Euclidean closure (holonomy = identity,
not just periodic data), force h_F >= 0?

Or the precise negative: is there a closed curve in R^3 carrying real, periodic, non-Killing data of levels <= 4 with
h_F < 0? Such a curve would mean that no near-axis argument at level 4 can prove (N), and that (R4) is not the
question.

**Why it matters.** It is the frontier, and the only proposal here aimed at (N) itself. It also decides whether the
whole (R4) programme (X64, Job S) can ever deliver (N).

**Mechanism.** The filter in Sec. 1 (item 4) says what is missing: every local or mean argument is refuted by elliptic
helices in the screw quotient. The data of a closed axis enter (N) twice:
- the level equations are local, with seven free constants;
- the closure map Gamma -> SE(3) (6 conditions on (kappa, tau)) is global and has no constants.

I expect its linearised cokernel to be spanned by the Euclidean Killing fields paired with the curve's normals;
X65's three identities are the planar case (X65 REVIEW v1). Pairing the level identities with these constant-free
functionals is how X65 eliminated the level-3 constants in the planar limit. The lane asks whether it works at finite
W, where the trivial holonomy can meet the one level-4 reality input, M126 S4(3):
h_FFF - Xi_4^min = 16 |K|^-4 |Q|^-2 (J - J_*)^2, with mean(J) = 0 on a closed axis.

**Critic's test.**
- If it succeeds as hoped (a signed, constant-free closed-axis identity at level 4), (N) holds wherever the closure
  functionals have full rank. A counterexample could live only where they lose rank. In X65's planar limit that is
  the curves with a rotational symmetry of order >= 2 and the curves of constant width: an explicit, natural class
  (field-period shapes), which P1 covers when the field is also stellarator-symmetric.
- If the negative is found, the lesson is decisive: level 4 cannot prove (N). No more (R4) computation; any proof
  needs level >= 5 or a non-near-axis argument.

Both outcomes say something about where the counterexample lives. A neighbourhood theorem does not.

**First lane (about 4 h, Fable or Opus at max; a hand computation, CAS only for exact checks).**
1. At a general closed curve with W != 0 (not a limit), write the level-3 equation A = h_FF + omega_F U_0 + omega_G V_0
   and the two level-4 equations as identities along the curve.
2. Compute the six closure functionals and decide by a rank count whether pairing the three level equations with them
   (and with the reality square and (S4.1)) can eliminate the seven constants and leave a constant-free relation.
   X65 did this for level 3 alone with three functionals, in the planar limit.
3. If it does not close, try to construct the negative instead: a closed curve with a periodic level-<=4 solution and
   h_F < 0 in the class where it is cheapest (expect: curves with a discrete rotational symmetry, where the rank
   drops).

**Main risk.** Neither half closes in 4 h. The count in step 2 is the gate: if the constants cannot be eliminated even
formally, stop there and record why. That record is the X63-type result.

### P4 (lower). Job S, as a detector only

If submitted, only its negative outcome counts: a non-Killing symmetric germ through level 4, the cheapest answer to
P3's second half in the symmetric class. A Killing-only outcome adds nothing to (N_sigma), already at CLAIM for all
parameters (Sec. 1), and must not be described as evidence for it.

## 3. What to stop or deprioritise

- **General (R4) by elimination at sample constants:** beyond 1 TB and generic only (X64 referee). Stop.
- **Any lane whose best outcome is "at generic constants / W / parameters".** Write the critic's test into every brief;
  a test at a sampled point is a detector, not a decision.
- **The degenerate-axis limit, case A included:** stopped by three referees; its symmetric case is dominated by
  Theorem 1's CLAIM.
- **New neighbourhood theorems** (planar, spherical, near-circle, near Killing jets: M126 open question 4, Thm 8'
  samples): only when one removes a named exceptional set of an existing theorem.
- **Line, ray and cone certificates for (i) at stage 10:** the full-domain mod-p decision exists at stage 11.
- **Level-2 criteria and holonomy-blind loop identities:** refuted by helices in the screw quotient (Sec. 1, item 4).

## 4. The target

**Two targets, in order:**
1. **The stellarator-symmetric problem, with and without pressure, as a theorem (P1, then P2).** It is within reach;
   it answers the original question for the class that matters physically; and its failure modes are explicit
   hypotheses, not data.
2. **(N) without symmetry, by exploration lanes designed so that both outcomes teach (P3).** The project should stop
   presenting (N) as "nearly reduced": no current tool reaches |W| ~ 1. The honest description is an open conjecture,
   three accepted negatives about what a proof must use, plus the holonomy filter above.

**Not the target:** extending a four-level trajectory to an exact field. None is known, and by finite type
(`reports/guide.tex`, Sec. general, item 2) one would almost surely fail at level 5. If P3 or Job S produces one, test
level 5 on it as a check, not a lane.

**For the orchestrator, the one-line brief of my first proposal:** "Measure the universal pure degree of (AX)(i) at
stage 11 mod p in M120's LUPROBE form (kappa-graded, M60's core as M88 ran it), on the plane h0 = 0 and one line, then estimate the
exact Dixon certificate for the full domain; output a go/no-go and a cluster job spec; 4 h, workstation, no cluster
submission."
