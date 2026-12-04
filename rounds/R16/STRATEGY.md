Last updated 2026-12-03 22:08 by the R16 strategy agent (Claude Fable 5.2)

# Round 16: strategy assessment

For the user and the orchestrator. Not refereed. Grades are quoted from reviews and the graph. Everything that is my
own (reformulations, odds, the proposals of Sec. 3) is by hand and unchecked: read it as heuristic. I ran no
computation. Read: `rules/COMMON.md`, `PROBLEM_STATEMENT.md`, `rounds/R15/RESULTS.md` with `RESULTS_REVIEW.md` (its
corrections are used below; none changes a recommendation), `statements/KNOWN_THEOREMS.md`, the graph index and single
facts, the reviews of X72-X79, M134-M138, the earlier strategy files (R10, R13, R14 panel, the critic), parts of
`reports/guide.tex` and `reports/geometric.tex`, `rounds/R16/JOBS.md` (PLANESEQ's answer of 21:33). A short literature
search with generic terms found no new proof or method; the one neighbouring paper not in `refs/` is Cardona, Duignan,
Perrella, arXiv:2312.14368 (equilibria have no Killing symmetry for generic adapted metrics; it says nothing about the
Euclidean metric, but it is the published form of the project's curved counter-models).

## 0. Short answers

1. **The worry is justified, and it is now measured.** Every open finite statement is a statement over a parameter
   space, and each has met a memory wall or has no price yet (table in Sec. 1.1). (AX)(i) is the clearest case:
   pure degree 37 on a generic line, 41 on the generic plane (PLANESEQ, 3 Dec 21:33), against a threshold of 36. I
   recommend closing the dense route to (i) for good.
2. **A theory, yes, but the missing thing is a mechanism, not a framework.** The framework exists in three pieces
   (bundle form, strain form and V(B), the first-integral tower). Each reduced "Killing" to one scalar and stopped
   there (R15 observation 1). What a theory must supply is a reason that does not depend on the constants. Sec. 2
   states the central statement, what it organises, and a test for whether a theory lane is paying.
3. **Two changes of aim follow.**
   - *Prove less.* Both vacuum routes try to prove local or complex statements at all parameters (no real stage-L
     jet anywhere; no invariant subvariety over C at any constants). The goal needs only real fields on closed tori
     around a closed axis. The eliminations use neither closedness nor reality.
   - *Prefer identities to emptiness.* An identity that is polynomial in the constants holds at all constants at
     once; an elimination that returns [1] holds at the constants it was run at. Every all-constants result so far
     was an identity or an estimate of a fixed form, none an elimination (Sec. 1.2).
4. **One finite statement is worth the effort: (T).** With it, (R5) and hence (N) on W != 0 hold without any
   symmetry assumption, and (AX)(i), (AXG'_L), (A*_L) and (R5_sigma) are no longer needed there. It is the only open
   input not at a wall. But its open part is again uniformity in the constants, so it needs the two changes above.
5. **Stop** (Sec. 5): dense certificates for (i), including one on h0 = 0; memory-capped "top" eliminations without
   new equations; more census primes; exact polishing of sub-cases; (AX_p) slices; new formal frames.
6. **Proposed slate** (Sec. 6): the area condition by two independent lanes; signed identities by machine, on the
   axis first; the uniform programme for (T) with a finite case tree; Q6's direction-field system; pressure
   reconnaissance. No job above a few hundred GB.

## 1. Where the project stands

### 1.1 The open finite statements

| Statement | Uniform over | What was measured | It would give | My verdict |
|---|---|---|---|---|
| (AX)(i) [f785685f] | (h0, g0, s0); needed on a real set of dimension <= 2 [30948700] | CLAIM mod two primes at stage 11; pure degree 37 (line W), 41 (plane) against 36; 2.5 TB at 37, out of reach from 40 on (M138 draft, unrefereed; PLANESEQ) | (N_sigma) in Theorem 1's setting, exact | stop |
| (R5_sigma), stratum S1 [e4580e3d] | five symmetric constants | rung 2 done; top out of memory (peak 398 GB); S1R3 running | (N_sigma) on W != 0, Q != 0, at CLAIM (it is at CLAIM already through Theorem 1) | count test only |
| (R5_sigma), S2 [7e390078] | a finite set; emptiness open | ST2 out of memory at one prime, running at the other | as above | wait for the job |
| (T) [a6f912ca] | the lower constants and w_0 | generic constants: a minute, 1.3 GB per section (X78 C2, CLAIM); exceptional set not located | (N) on W != 0, no symmetry | the main line |
| (AX_p) [5120c321] | five parameters | slices only; the full domain is beyond the cluster (M134) | Theorem A_p: analytic, stellarator-symmetric pressure | stop slices |
| (AXG'_L), (A*_L) [1da07e86, 2a32ce71] | jets without symmetry | false at L = 9 | (N) on W != 0 | superseded by (T) |
| (AX0) [67940337] | D(h, s) = 0 | unchanged since R11 | Theorem A0 (W = 0 at the crossing) | leave |

Three readings of this table.

- **Point checks are cheap, uniformity is the work** (R15 observation 2). No open statement lacks evidence at
  generic parameters. None has an affordable uniform computation.
- **The vacuum routes overlap, and one contains the others.** By M126 Cor. 3.1, (R5) gives (N) [4033d044]. (N) on
  W != 0 contains Theorem 1's conclusion wherever W != 0 at the crossing (I did not compare the regularity
  hypotheses line by line). So (AX)(i) is a way to a special case of what (T) would give. The jet route also proves
  more than Theorem 1 needs: emptiness over the algebraic closure on all of g0 s0 != 0, where a real set of
  dimension <= 2 would do.
- **Complete success of every row leaves the stated problem open.** The rows cover analytic vacuum fields with
  W != 0 on the axis, and analytic stellarator-symmetric pressure. With pressure and free profiles, finite type
  fails [b43c8219], and the problem statement does not ask for analyticity. Only an argument on the closed tori
  reaches that case. This is the strongest reason not to put everything on finite statements.

### 1.2 What has produced results at all parameters

None of them is an elimination with the parameters free.

- Leading parts at infinity that do not contain the constants: X62, X73, X75 with M137 (algebraic (R5), ACCEPTED
  [c398917b]), X78's residue argument [a5f03b8f].
- Universal indicial exponents (Lemma F), and X79's symbol count (finite type of V(B) [936d52e4]).
- Closed fibres, Fourier modes and a Codazzi sign (X77, the torus-area criterion [6628b8e7]).
- A superlinear bound with interpolation (X72 [3a5d9eb7]).

Each is an identity or an estimate whose form does not depend on the parameters. The first two are algebraic and
local; the last two use closed directions and positivity. These are the two kinds of mechanism available.

### 1.3 What kind of truth is this?

The evidence says rigidity is local and algebraic off the rank-one set: no real stage-10 jet with S_u != 0 in about
370000 runs [b4e9106f] (numerical); (R5) for algebraic orbits also over C where k is not identically 0 [c398917b];
(T) at generic constants (CLAIM); near-symmetry rigidity is a statement on germs [795c032a]. If so, the reason is an
identity in the differential ideal at order about 10 (the strain lies in the ideal), and the dense certificates
are that identity written without structure: degree 37 to 41, terabytes. A sign argument on closed tori is then not
the reason, but it can be a shortcut, and for smooth pressure it is the only kind of argument there is. Both
kinds should be pursued; neither is a certificate campaign.

### 1.4 Earlier advice and how it went

- **R13 strategy** (Opus): (ii-a) first, then (i) by stratification, with 20-30 % for (i) over three rounds. (ii-a)
  is exact since CERT21F ([7be14893]; by the certificate route D1 of the Astra assessment). (i) was not reached: three
  rounds later the universal degree is measured out of range. The advice to drop one-prime lifts and more slices
  was right.
- **R13 Astra assessment**: D1 worked for (ii-a) and failed in price for (i); D3 (the plane h0 = 0) is M138's (H),
  waiting on HPROBESEQ; D5 (cokernel at infinity) was held; D6 (formal solutions over real closed fields, "the only
  route here that is not a certificate") was not pursued. D6 read backwards is useful: an algebraic proof of (R5)
  gives (AX)(i) at finite stages as a corollary (heuristic; through M119 verdict 9).
- **R14 panel**: Fable P1 (rigidity at infinity) was dropped at level 4 (X68) and then carried level 5 for algebraic
  orbits (X73, X75). Fable P2 (census with the constants free) found P* and refuted (R4). Opus P1 (a universal
  certificate for (i)) ended, through X69, as M138's no-go. Opus P2 gave Theorem A_p ACCEPTED and showed (AX_p) out
  of reach. Astra P2 and Opus P3 (closure in R^3 at level 4, X67) showed closure a weak lever at level 4. Fable P3
  (X71): pressure level 4 is not rigid. Astra P1 (X70) recognised one class and reformulated the rest.
- **R14 critic**: adopted (`rules/BRIEF_REPO.md`), and used by X78's review.
- **Pattern.** What paid was structure found by small exploratory lanes (the first integrals, P*, the area
  criterion, finite type of V(B)), each at workstation scale. What did not pay was scaling an elimination past the
  point where it first answered. "Measure before building" (M138) saved a certificate campaign.

## 2. Should the project build a theory?

### 2.1 The frame exists; here it is in one statement

X76's bundle form [bfb4fc4c] already states the problem as geometry: planar data on the quotient, plus a flat
metric g with g(B, .) and the volume form independent of the fibre angle; K is Killing iff g is independent of it;
only the conformal class of g on ker B^flat can move, a closed loop in the hyperbolic plane at each point.

In vacuum on W != 0 this becomes explicit in the chart (chi, F, G) (X77 uses it as (s, E, G)); the following is by
hand:

- u = d/dchi, B = F d_chi + G d_F + h d_G. The inverse metric has first row (F, G, h(F, G)) and determinant
  w(F, G)^2, and div B = 0 reads d_F(G/w) + d_G(h/w) = 0.
- The planar data are the vector field (G, h) on the (F, G)-plane with invariant density 1/w. Its closed orbits
  are the flux surfaces, its elliptic fixed point (h_F < 0) is the axis.
- For the foliation by the equipotentials chi = const, the lapse F^(-1/2), the shift -(G, h)/F and the area
  density sqrt(F)/|w| are functions of (F, G) alone. The only thing that can depend on chi is the conformal class
  of the leaf metric.

So the central statement of a theory is:

> **(S) Stationarity.** A flat positive-definite metric in the bundle form on a filled tube around an elliptic core
> does not depend on the fibre angle. In vacuum: a flat metric whose lapse, shift and area density for the
> equipotential foliation are stationary is stationary.

On regular shells with F != 0 and |B| nonconstant on a dense set of tori, (S) is equivalent to one scalar equation,
K(|K|^2) = 0 [6628b8e7]. With pressure this is the open question [5c4e1065], which is the conclusion of Theorem A_p
without (AX_p). In vacuum (S) gives (N). Said for the generator: K lies in V(B) = {v : div v = 0, (sym Dv) B = 0},
and (S) says that it is a Killing field.

### 2.2 What it organises

| Existing result | In the frame |
|---|---|
| (N), (N_sigma), Theorem 1, Theorems G, G* | (S) in vacuum |
| Theorem A_p, Q4 [4b61b244] | (S) with pressure on shells |
| Levels and X73's first integrals [d5aef20e] | The Taylor expansion of (S) at the core. The constants are the Taylor constants of the planar data (h, w), so "the level-n conditions are first integrals" is the statement that the planar data do not depend on chi |
| Stage-L systems, the strain form [96de3ac4] | The Taylor expansion of (S) at a regular point |
| V(B), finite type [936d52e4], near-symmetry rigidity [795c032a], E_all = E_15 [54ffed61] | The tangent space of the solution set of (S) at a symmetric point is V(B) modulo Killing fields (the content of the strain form); regular seeds are where it vanishes; Q6 asks where it does not |
| The area criterion [6628b8e7], the stationary-scalar results (k, the slope a, |K|^2) | One component of the loop controls the loop |
| R^{2,1} [1120cdc4], curved tubes [3ce08a68, 3533ee53], no force balance [20072a76], rank one [93d5fe31] | The boundary of the statement: signature, flatness, a closed row, rank two are each needed |

One consequence I have not seen recorded (heuristic): a non-Killing solution whose level-N orbit is transcendental
gives, by finite determinacy [b3921fdc], a family of dimension >= 2 of formal QS fields with the same planar data,
hence an element of V(B) independent of u and of the Killing fields. So (T) at all levels would follow from: a QS
vacuum field has dim V(B)/Killing <= 1. X79's rank-14 bundle is the tool that speaks to this.

### 2.3 What the frame does not give, and a test for theory lanes

The frame has been written down three times (X63/X65, X76, X77) and X76's referee asked for no further lane on it.
It organises; it has not proved a case that the computations could not reach. A theory lane is paying when it does
one of three things within its round:

1. it lowers the number of parameters over which a finite statement must be uniform;
2. it replaces a pointwise statement of order about 10 by a statement on closed tori of low order;
3. it makes one open statement a corollary of another (as (R5) does for (AX)(i)).

So my answer to the question: build the theory around (S), as the place where mechanisms are searched and where
every result and counter-model has an address, and judge it by these three tests. Do not open lanes that restate
the frame. A one-page map (Sec. 3, P6) is enough writing.

## 3. Proposals

Each: the idea; why it could reach (AX)(i), (T) or (N); a first step; an early test of failure; a setup. The critic's
question is answered in the line "If it succeeds".

### P1. The area condition, by two independent lanes

- **Idea.** Prove K(|K|^2) = 0 from flatness, positivity, closed fibres and the filled elliptic tube ([5c4e1065];
  X77 REVIEW, Next steps 1), in vacuum first, where the planar data are explicit (Sec. 2.1) and the unknowns are two
  functions: lambda = |u|^2 and one off-diagonal component. The induced metric of each flux torus is then
  lambda dchi^2 + 2(1 - F lambda) dchi dtau + F(F lambda - 1) dtau^2 with F = F(tau) known (by hand). The companion
  question [2f603818] (does the off-diagonal strain alone force Killing) belongs to the same lane.
- **Why it reaches the hard cases.** It is (N) in vacuum and Theorem A_p's conclusion with pressure, with no
  parameters at all, and it is the only route to smooth profiles.
- **What is different from X65 and X77.** X77 fixed the target scalar and the sign (excess >= 0, zero iff Killing),
  and its table of curved models says which curvature components a proof must use. Two filters are new:
  - P* [42a45e8c] satisfies levels <= 4 and is not Killing. So an argument that goes order by order from the core
    cannot succeed below level 5; that would be the level tower again. The lane should use the closed directions on
    whole tori.
  - X67's closed axes [4f93b5f8] (closed, embedded, elliptic; level 3 and the W-equations of level 4, Xi_4
    nonconstant) are test objects for any identity that claims to use closedness.
- **First step.** The flux-normal Gauss equation and the remaining Ricci components on the Fourier modes in chi of
  lambda, on a whole torus, with the planar data general.
- **Early test of failure.** After a day, the only identities found are X77's (7) and its relatives with a boundary
  shear flux of no sign (X77 verdict 21). Then stop and record which components were combined.
- **Setup.** Two independent lanes, one Fable and one Astra, each with `statements/KNOWN_THEOREMS.md`, X77's
  `result.md` and its table; no cluster. Independent, because the aim is an idea.
- **If it succeeds:** the problem is closed on regular shells; a counterexample could live only at W = 0, on
  degenerate axes, or where F = 0.

### P2. Signed identities by machine: on the axis first, then on tori

- **Idea.** On a closed real orbit of X73's flow X [d5aef20e], the integral of X(V) vanishes for every
  single-valued V. Search for V, rational in the state and polynomial in the constants, with
  X(V) = q (Xk)^2 + sum_i a_i X(Phi_i) (+ higher tower rows), q of one sign on the real elliptic chart.
  Then Xk = 0 on every closed real level-5 orbit, and [90f798f4] gives Killing. Per degree this is linear algebra in
  seven state variables with the constants as variables. A weaker form: on {X(Phi) = 0, Xk = 0} the first
  nonvanishing derivative of k has a fixed sign, so k has no maximum on a closed orbit. This is M136's
  stratification by stationarity moved from symmetry points to critical points of k, which every closed orbit has
  (a variant of M136's open question 4, and of candidate 2(b) below).
- **Why it reaches (T).** The identity is polynomial in the constants, so it holds at all of them; it uses closedness
  and reality, which no elimination over the algebraic closure can; the system is small.
- **What is different from earlier attempts.** Identities of order <= 2 in u gave no sign (P2, M4 [dbf359bd], whose
  note says "reopen with a multiplier search at order >= 8"); X63 showed no finite-order first integral at level 3.
  Level 5 as first integrals is new since X73, and nobody has searched for a Lyapunov function with them.
- **First step and early test of failure.** A necessary condition, numerical, an hour or two: X67's closed axes
  [4f93b5f8] should be closed real orbits of X with Xi_4 nonconstant (check this against X73's definition of X, and
  that k is nonconstant on them). On each of them the loop integral of sum_i a_i X(Phi_i) must be negative, for one
  choice of the a_i from a finite-dimensional space. This is a linear programme. If it is infeasible for a_i up to
  moderate degree, no identity of this shape exists: record it and stop.
- **Second stage, only if the first gives something.** The same on flux tori: densities B(alpha) + u(beta) with
  single-valued invariants alpha, beta are the ones that integrate to zero for structural reasons (M4 [63cf5cc4]).
  Is (u(|u|^2))^2 times a positive factor of this form modulo the equations? Decide by a linear programme on real
  jets of low stage with S_u != 0 (they exist at low stages; none was found at stage 10 [b4e9106f]). A clean
  negative up to order 9 would turn [dbf359bd] from a record of failed attempts into a statement.
- **Setup.** In the repository (X73's and X78's rows, X67's axes), Opus or Fable, workstation.
- **Odds.** About 10 % for an identity; the negative is cheap and worth recording.
- **If it succeeds:** (N) on W != 0 for closed axes at all constants; left are W = 0 and the strata K Kb = 0, Q = 0.

### P3. (T) by the uniform programme, with a finite case tree

- **Idea.** X78's "uniform local programme" is the continuation of the one method that has given all-constants
  results. Its risk is a case list that grows (left after C7, C8: varying-centre walls, h_F = 0, intermediate
  centres, the supercritical tie, surfaces at irregular primes). The leading field at infinity does not contain the
  constants, so its invariant subvarieties are one list for all constants. C9's initial factor P looks like the
  first of them: if in(D^n Xi_4) = c^n P at every profile (C9, CLAIM) comes without cancellation, then P = 0 is
  invariant for the leading field. The constants enter only through lower layers, lowest weight first. So the cases
  should form a tree whose nodes are free of the constants (heuristic).
- **First step.** Write the tree to depth 2: every node, which results close it (C3, C7, C8, the zero-sum family),
  which are open. Then either prove that it is finite or name the node where it branches without end.
- **Early test of failure.** At depth 2 the open nodes increase, or a node depends on the constants other than
  through finitely many of lowest weight. Then the programme is a patchwork: stop it, and (T) rests on P2 and on
  evidence.
- **Before it starts.** The one-hour reading of the valuation arguments behind C7 and C8 (candidate 9 below), since
  the tree builds on them.
- **Setup.** In the repository (X78's and its referee's engines), Astra, workstation.
- **If it succeeds:** (N) on W != 0 exactly, without symmetry; (AX)(i) becomes a corollary at finite stages.

### P4. The exceptional-direction-field system (Q6) as the theory of V(B)

Candidate 3 below, kept as it is (X79 REVIEW, Next steps 1-3).

- **Idea and why.** In the frame it is the question where the solution set of (S) is singular at a symmetric point.
  It matters for the critic's question in a way no other lane does: an exceptional tokamak, if one exists, is the
  natural place from which a non-symmetric QS equilibrium could branch. Other exceptional seeds were obstructed at
  second order where tested [906451f7, b5a948c8]. The same rank-14 bundle, at a non-symmetric QS field, is the tool
  for the statement dim V(B)/Killing <= 1 of Sec. 2.2.
- **First step.** The curvature and invariance conditions of the connection on W_6 for the direction field of class
  T, as equations in the normalized flux and the profiles, with the lane's angular sectors as low-order data.
- **Early test of failure.** The conditions do not close at an order a workstation can hold, or they can be decided
  only on sampled members: X79 showed that a family defeats any finite sampling [464b3852].
- **Setup.** In the repository (X79's engines), Astra.

### P5. Pressure: structure before scale

- **Idea.** The vacuum breakthrough was X73's reading of level 5 as first integrals of a small flow, not a census.
  With pressure, level 4 is the first overdetermined level and is not rigid; M23's families die at level 6 (X71,
  [1c5c866f]); about one profile constant enters per level. The frame says what the constants are (Taylor constants
  of the planar data of the bundle form), so the pressure levels should also be a flow with first integrals.
- **First step.** Write pressure levels <= 5 in that form, and test whether "constant curvature on an arc implies
  Killing" holds at level 5 or 6. Run candidate 4's census at one or two small primes beside it, as reconnaissance:
  it found the truth in vacuum (P*).
- **Early test of failure.** The flow is singular on the set where the known non-Killing class lies (X71's review
  saw this at the zero-quadrupole set): then say so and stop.
- **Setup.** Independent, Astra or Fable, for the structure; the census in the repository, Opus, a small cluster job.

### P6. A one-page map (writing, no lane)

A brief writer writes `statements/` one page: (S), the dictionary of Sec. 2.2 with ids, and the list of places where
a counterexample can still live: exceptional constants of (T); the strata K Kb = 0 and one-sided Q = 0; W = 0 on the
axis; exceptional symmetric seeds; everything with pressure off Theorem A_p's hypotheses; smooth non-analytic fields;
shells without an axis; degenerate axes. Briefs then cite the map instead of restating it, and the critic's
question has a fixed list to be answered against.

### Considered and not proposed

- **A certified real covering for (i)** on its real set of dimension <= 2 (interval arithmetic). R10's Route B
  judged it "compact parts only" because the edges g -> 0, s -> 0 and infinity need lemmas. M119's presentation would
  make box exclusion simpler than arc tracking, but the edges remain, and (i) is a special case of what (T) gives.
- **Hodograph form** (the Legendre transform of chi solves sigma_2(D^2 chi*) = 0 and |B| becomes the radius): no
  linearisation in three dimensions.
- **A Bonnet-type identity on the equipotential leaves.** My first version was wrong; the correct one is the
  standard lapse equation, which X77 has.
- **Convexity in the hyperbolic plane** (the loop as a map into a nonpositively curved target): the equation for
  the loop is a transport equation forced by the trace-free lapse Hessian, and X77's curved models satisfy the part
  that would carry the convexity.
- **Continuity through thin tubes**: the thin-tube limit of a QS field is not symmetric.
- **Invariant theory** (jets of harmonic functions as binary forms, the QS equations as covariants): it might
  explain the degree 37, but degrees usually rise in covariant form. Not now.

## 4. The ten lane candidates

| # | Candidate | It would settle | Likely outcome | Cost | Verdict |
|---|---|---|---|---|---|
| 1 | (R5_sigma) S1 at the top rung with level-6 rows | S1 at all symmetric constants, mod p: a second CLAIM for (N_sigma), which is at CLAIM already | The same wall, unless the new rows lower the degree of regularity; EQX helped at one prime and not on ST3 | Count: minutes. Top: 380 GB and more, 48 h | **Change.** Only the count of new conditions (M136 Next steps 2, first sentence). Cluster only if the count shows a clear drop. Wait for S1R3 |
| 2a | Exact certificates for S3, S4 | "Stationary to order >= 2 is Killing" from CLAIM to proved | S4 succeeds in seconds or by hand; S3 needs the cluster | Small; S3 a cluster job | **Change.** S4 as a small task. Drop S3: a sub-case that (T) would supersede |
| 2b | M136's stratification for non-symmetric (R5) | Whether the strata cut the 10-unknown top at a general point (M136 open question 4) | The count runs in minutes; the top is larger than S1's, which is at the wall | Minutes for the count | **Change.** Do the count; take the strata at a critical point of k on a closed orbit, where reality adds a sign condition: fold into P2 |
| 3 | Q6: direction-field system; straight-isotropic subfamily; other seeds | Whether class T has exceptional members; removes the one CLAIM in the round-axis results | (1) uncertain, a real theory question; (2), (3) succeed | Workstation; one lane plus two small tasks | **Keep** (P4) |
| 4 | Symmetric pressure census at level 4 with a level-5 filter | Evidence on a pressure (R5) | Level 4 is known not to be rigid (X71), so points will appear; the question is whether the level-5 filter leaves any | p^6 per chart: small primes only | **Keep, small**, beside P5 |
| 5 | X77's follow-ups | (1) is (S) with pressure; (2) the companion criterion | Open; the best chance of a parameter-free proof | 1-2 analyst-days each, no cluster | **Keep, first priority**; as a panel of two (P1) |
| 6 | (R5): locate the exceptional constants on a symbolic line; r = 2 bound; test at omega_G = l_FG = 0 | Whether the exceptional set is a hypersurface | Probably nothing on a generic line: P* sat at codimension 5 at level 4 (M132 v9); at seven primes the symmetric census found, besides Killing points, only reductions of P*, which fails level 5 [4033d044] | Six variables, cluster, modest | **Keep, small.** Use two sections and take the common roots. An empty answer is weak evidence; a root is the most interesting object the project could get: then test it at level 6 and 7, for reality and for h_F < 0 |
| 7 | X72: Section 12 to ACCEPTED; aspect-ratio uniformity | A grade; thin tubes near the circle | The write-up succeeds; uniformity is hard (the inboard boundary layer) | Write-up short; uniformity a lane | **Keep the write-up. Change the lane** to X72 REVIEW Next steps 1: the neighbourhood theorem at a tokamak with pressure, resonant divisors n + m iota [0b1d2410]. That is the physical statement "no QS stellarator near a tokamak" |
| 8 | Tooling for the certificate pipeline | Nothing mathematical | Succeeds | Small | **Drop**, with the certificate route |
| 9 | Referee checks: a(p) against identity (5); reading C7, C8 | Two grades | Succeed | About 1 h each | **Keep both**; C7, C8 before P3 |
| 10 | D5: the cokernel at infinity (held) | Degree predictions for certificates | It would explain 37 and 41 | 1-2 days | **Drop.** Its use was to size certificates; M138 measured them |

Likely to fail: candidate 1 at the top rung, and the aspect-ratio lane of candidate 7. Leading nowhere even if they
succeed: 2a for S3, 8, 10, and candidate 6 if it is read as a proof rather than as a search for one object.

## 5. What the project should stop doing

1. **Dense or universal certificates for (AX)(i).** D_W = 37, plane degree 41, M112's presentation larger. Let
   HPROBESEQ finish, since it runs, and let M138 write up and be refereed. Do not build CERTH even on a "go": an
   exact (i) on the plane h0 = 0 raises one part [d8c90967] from CLAIM to exact and leaves [0ff527cf], hence (i),
   where it is.
2. **Resubmitting "top" eliminations with more memory** (ST1, ST2, S1R3's successors, M132's rung 3, SHU). Only a
   reformulation that changes the size, tested first on a count.
3. **More census primes and twists** once C61t is in.
4. **Exact certificates for sub-cases** that a general statement would supersede (S3; lines and planes of (i)).
5. **(AX_p) on slices** (M134's referee said the same).
6. **Lanes on the frame itself**, and further curved models or subsystem tables (X76's and X77's referees said the
   same).
7. **Reading progress off the number of new facts.** For (N) the open input has had the same shape since round 14:
   uniformity in the constants. A round has moved the problem if a parameter disappeared or an identity appeared.

## 6. A slate for round 16

First wave (four lanes, cores 0-15):

1. P1 a: the area condition, Astra, independent.
2. P1 b: the same question, Fable, independent.
3. P2: signed identities on the axis, in the repository, Opus or Fable.
4. P4: Q6's direction-field system, in the repository (X79's engines are there), Astra.

Small tasks beside them: candidate 9 (both checks); candidate 6's line as one cluster request (two sections, two
primes; the memory the lane asks for); S4 by hand; X72's write-up; P6's map; M138's close when HPROBESEQ answers.

Second wave, as cores free up: P3 (after C7, C8 are read); P5 with the small pressure census; X72's tokamak
neighbourhood lane.

Cluster jobs I would ask for, none submitted: the line eliminant of candidate 6; the pressure census at one or two
small primes. Nothing for (i), nothing above the sizes already used.

Odds, as planning judgements: the area condition proved in vacuum within two rounds, 10-15 %; a signed identity
on the axis, 10 %; (T) at all constants within three rounds by P3, 20-25 %; Q6 decided for class T, 30 %; an exact
(AX)(i) on its whole domain by any route now known, under 5 %. These are low. They are still the lanes whose
success would remove a parameter space, and each has a test that ends it within a day if it is failing.
