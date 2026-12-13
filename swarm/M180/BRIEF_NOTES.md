# M180 brief notes

## Closest earlier work

- **X140** ([result](../X140/result.md), [review](../X140/REVIEW.md), graph ff4c5d30): a vacuum shell or accumulating QS
  tori force $B=c\nabla\phi$. Two things drive it: analytic continuation of the weak invariants ($T\equiv0$,
  e51972a2), and vacuum tools on the whole enclosed solid (potential sections, Hopf's lemma for subharmonic $F$,
  (N)). This is exactly the case $\lambda_0=0$ of task (A).
- **X162 and X164** (9bf982ee): the angular filling theorem for any current. There the axis supplies the seed.
  [X162 open question 3](../X162/REVIEW.md#open-questions) and
  [X164 question 3](../X164/REVIEW.md#open-questions-and-next-steps) ask for 2.a without that axis seed.
- **X155** (22ddbfcd, adc439ff): propagation within an angular interval. It stops at the ends of the interval.
- **X77, X82, M139** (6628b8e7, 5c4e1065, 2f603818): local rigidity on shells. It is proved in vacuum, and with
  current only on analytic filled tubes about an elliptic axis.
- **C8** (88a3983a): only pure-type shells cannot be glued.

## What is new

1. **The class.** The brief asks for **all real-analytic fields**, whatever the current or pressure, not only
   "nonvacuum force-free". The proposed mechanism uses analyticity alone, and linear force-free fields are analytic
   automatically.
2. **The endpoint.** The angular filling theorem replaces (N) and X140's extremum classification.
3. **The split.** Seed, propagation and extension are kept apart. Propagation is done (X155). For analytic fields
   extension is free (identity theorem), and the seed can be imported from the axis through the continued rank
   condition. For non-analytic current, both seed and extension cross flux surfaces, the characteristic direction of
   MHS.

## First test

Exact symbolic checks, all under one minute in total on cores 8–11 with 2 GB. Scripts and outputs are in
[brief/](brief/).

| Script | sha256 (first 12) | Result |
|---|---|---|
| `rank_test.py` | `e94871b4ff7d` | ABC Beltrami fields. $T\equiv0$ and $N\parallel e_y$ for the $y$-symmetric field. $T=-12197025\sqrt3/8-842325\sqrt6/16\ne0$ for $(2,3,5)$ at $(\pi/3,\pi/4,\pi/6)$, and $dT/d\varepsilon=-11835\sqrt6/4$ about the symmetric field. The invariant propagated by analyticity is a real constraint already at first order. |
| `cylinder_glue.py` | `a517e90c41d7` | Uniform-twist band in a periodic cylinder, mode resonant everywhere. Force$\cdot B_0=-p_0'\,\delta B_r$. At $\delta B_r=0$ the radial row is $-2\beta B_z\,\delta B_\theta$, so $\delta B=0$. |
| `gold_hoyle_ff.py` | `f9517cdcf90e` | Force-free Gold–Hoyle ($\lambda_0'\ne0$, $\delta p=0$). The radial row is $4i\beta^3r^2\,\delta B_r/(m(1+\beta^2r^2))\propto\lambda_0'\,\delta B_r$, so $\delta B=0$. |

**What it shows.**

- The analytic route has a nontrivial invariant.
- Flat gluing across closed-line bands, the first place one would look for an extension counterexample, fails at
  first order in the cylinder.
- Not tested: toroidal coupling, and the classical irregular singular point of Newcomb's equation at a shearless
  rational surface with a Suydam-stable pressure gradient. That point admits flat one-sided solutions, so it is the
  only first-order gluing mechanism I found. It is heuristic here. For force-free fields the indicial equation is of
  Euler type there, so there is no such mechanism.

**Hand checks, to be verified by the lane** (stated in the brief):

- the rank of $\{dF_k\}$ is invariant under the $B$ flow;
- on irrational tori, tangency of $N$ holds everywhere or nowhere;
- $K=N/\omega(N,B)$ has constant components in Boozer angles.

## Likely failure point

- **A closed-line core.** A rational plateau near $\Gamma$ would close all lines on $U$ by analyticity. On closed-line
  tori the weak symmetry produced by the rank condition need not be Boozer, since $A$ need not be a flux function.
  L2's (W) branch with varying axial strength shows that formal near-axis structures of that kind exist (60a25b24).
  X140 needed vacuum tools (waveforms, (N)) for its vacuum analogue, periodic.md.
- **Secondary risks.**
  - A transverse shearless band, where $N$ crosses the tori.
  - A shell of rank at most one, with strength independent of the label. This is where X140 used Hopf's lemma for
    vacuum.

## Recommendation

**Launch.**

- **Payoff.** The lane can plausibly give a theorem that answers 2.a negatively for every real-analytic filled
  equilibrium, linear force-free included. It also gives a shorter proof of the filled vacuum case.
- **Round aim.** This serves the R23 aim, "simplify, conceptualize, broader context". It shows that
  X161/X162's axis theorem is the only rigidity input needed for shells once information can cross flux surfaces. It
  also places the remaining open cases exactly where that crossing fails.

**Changes against the problem as given.**

- Broadened from nonvacuum force-free to real-analytic $B$. The mechanism uses analyticity only, and constant-$\lambda$
  force-free fields are the natural instance.
- For smooth variable current the brief asks only for precise statements of seed and extension, not for a solution.
  The seed there is the standalone-shell rigidity problem (5c4e1065/2f603818), open since R16. It also needs the
  transported defect $h$ on transverse rational bands, the case X164 asked about. Nothing in the graph forces a
  rotational subinterval there, and I see no 4-hour route.

**For the orchestrator, outside this lane.**

- **Gluing.** A smooth filled equilibrium that is exactly axisymmetric on a shell and non-symmetric elsewhere would
  answer 2.a **and both versions of 2.b** positively, independently of QS. The open questions do not mention this. A
  separate lane could test first-order flat gluing at a shearless rational surface with a Suydam-stable pressure
  gradient, in toroidal geometry with sideband coupling, before anyone attempts a nonlinear construction.
- **If M180 succeeds,** the 2.a entry in `OPEN_QUESTIONS.md` should read "No for real-analytic fillings", not "No in
  vacuum".

### Orchestrator’s scope at launch

I kept the writer’s suggested analytic starting point and restored the full smooth question,
including variable-current force-free shells. The notes above record the writer’s assessment.
The lane should check the proposed continuation and finiteness arguments independently.
