Last updated 2026-12-08 14:40 by the referee of M166 (Claude Opus 5.5, cores 0-7, 4 GB)

# M166 review: the (T⁰) probe (is $\mathcal E_0$ empty?)

Scope: `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `NOTES.md`, `cluster/README.md`, all of `work/` (read:
`m166lib.py`, `extls.py`, `fixq0.py`, `fixoddr4.py`, `genq0.py`, `genrank4.py`, `polar.py` header, `task.py`, `kp.py`,
the controls), the transcripts in `runs/`, and the cluster outputs of w1, w2 (`rounds/R19/cluster_out/M166_w{1,2}/`)
with the orchestrator's report on w3. Sources compared: M163 `lane/result.md` Theorems A, B (l. 52-118), S4's
Appendix (`rounds/R19/strategy/strategy.tex` l. 496-528). Every file the lane cites as evidence is in git.

**Headline.** The lane did not answer its question, and does not claim to. (T⁰) stays open: nothing was found,
and nothing was reduced to a computed locus. What it has is correct and reproduces:
- a sound local criterion (Lyapunov–Schmidt) that turns "a 2-dimensional component through $P$" into "an explicit
  germ $g$ in two variables vanishes identically" at rank 5, plus a lowest-form criterion at rank 4;
- correct parity facts at $\theta$-fixed points, which explain why S4's quadric test cannot decide there;
- pointwise null results at random points of eleven special strata, at two primes (CLAIM).

I re-derived the local results independently, in Singular, with its own loader of the rows, its own $D$ and a
different method (a tangent-cone certificate). That covers all 18 planted points and 13 points of Galois orbits,
6 of them non-rational (degree 2-5). I also checked three pair cuts in Singular. Everything agrees.

The two strata where a counterexample is most likely were not computed: off-$\theta$ $\{q\equiv0\}$ (w2) and
off-$\theta$ rank $\le4$ (w3). Both cluster requests died at the 60 GB cap. The random-$\kappa$ test, and very likely
the $\mathcal B_3$ polar tests, carry no information beyond Theorem B.

Nothing in the graph is contradicted. The user's decision (14:03) stands: (T⁰) is parked as M166-a.

## Reruns and own checks

All runs used `swarm/sw run M166` on cores 0-7, at most 4 GB. My scripts and outputs are in `review/`.

| What | Command | Time | Result |
|---|---|---|---|
| $\theta$-fixed $q\equiv0$, all orbits, seed 1, 65521 | `ALLORBITS=1 work/fixq0.py 1 65521` | 2 min 30 s, 0.75 GB | identical: input sha256 `2fe2e526b23bc271`, 1373 solutions, orbits [1,1,1,2,3,13,16,24,54,1258], every orbit rank 5 and LS order 4 (`review/rerun_fixq0_allorbits_s1_p65521.txt`) |
| 15 cuts, Killing $q\equiv0$, 65519 | `work/kp.py runs/killq0_s1_p65519.txt 65519 pairs` | 73 s, 1.9 GB | same cut values, all 15 UNIT (`review/rerun_killq0_s1_p65519_pairs.txt`) |
| Ends (§2.3) | `work/topdim.py` | 22 s | identical: 4 minimal primes, two of dim 3 (`review/rerun_topdim.txt`) |
| **Local structure, second engine** | `review/sing_local.py TRANSCRIPT p 7` and `CONE=5` (own) | 1-3 s per point | all 18 planted rational points, see verdict 3 (`review/sing_local_all.txt`, `review/sing_cone_all.txt`) |
| **Non-rational orbits, second engine** | `review/dump_orbits.py` + `review/sing_orbit.py` (own) | 2-4 s per orbit | orbits of degree $\le3$, $\le5$, $\le4$ of the fixq0, fixrank4, fixoddr4 fibres (seed 1, 65521), see verdict 4 (`review/sing_orbits.txt`) |
| **Pair cuts, second engine** | `review/sing_cut.py` (own) | 115-184 s each | see verdict 2 (`review/sing_cuts.txt`) |
| Non-trivial positive control | `review/lscontrol2.py`, `sing_local.py --control` | seconds | see verdict 5 (`review/controls.txt`) |
| Off-$\theta$ rank-5 points (my question) | `review/genrank5.py 1 p` (the lane's `genrank4.py` cut down to one left-kernel vector) | 3 s per prime | see verdict 7 (`review/genrank5_s1.txt`) |
| w1 inputs | `work/task.py STRATUM SEED P` with `M166_PAIRS=tc` | seconds | identical to the w1 outputs, see "Cluster results" (`review/w1_regen.txt`) |

**My independent pipeline** (`sing_local.py`, `sing_cut.py`, `sing_orbit.py`) shares only the text files
`swarm/M146/attach/rows/{field,rows_chart}.txt` with the lane. M146 checked those files against a second
reduction.
- Singular reads them itself, not through `laurent.py`/`fl.py`.
- $D$ is Singular's (the `Dx` of `load.sing`), with $DR_1=Dx(R_1)$ and $DR_2=Dx(R_2)$.
- $ti,ci,di$ stay ring variables with $t\,ti-1$, $c\,ci-1$, $d\,di-1$ instead of the lane's numerators and guard.
- $\kappa$ and $P$ enter through a single map that also translates $P$ to the origin.
- Non-rational orbits use Singular's own algebraic extension (`minpoly`).

**The local certificate** (`CONE=5`):
- Compute a standard basis of $I+\mathfrak m^5$ in the local ordering `ds`, and keep the initial forms of degree
  $\le4$. They span an ideal $T\subset\operatorname{in}(I)$, the tangent-cone ideal.
- Then $\dim V(T)\ge\dim(\text{tangent cone})=\dim_PZ(\kappa)$.
- So $\dim V(T)=1$ certifies, mod $p$ at that point, that no component of dimension $\ge2$ passes through $P$.

I also print the Hilbert–Samuel function $HS(k)=\dim\mathcal O/(I+\mathfrak m^k)$. It grows linearly for a curve
germ and quadratically for a surface germ.

## Verdicts

Notation as in the lane:
- $N=(R_0,R_1,R_2,R_3,DR_1,DR_2)$, and $J=J_P$ is its $6\times7$ Jacobian.
- $\Sigma_k$: the points of rank 5 with $j^kg=0$. $\Sigma_\infty$: the points of rank 5 with $g\equiv0$.
- "CLAIM, 2 primes": unit ideals and local tests mod 65521 and 65519 at random points.

**1. The Lyapunov–Schmidt criterion and the reduction of $\mathcal E_0$ (result.md §2.1; ARGUMENT in the lane).**
*Statement.* Let $P\in Z(\kappa)$ with $\operatorname{rank}J_P=5$.
- Near $P$, $Z(\kappa)\cong\{v\in\ker J: g(v)=0\}$ with $g(v)=\ell\cdot N(P+v+w(v))$.
- A component of dimension $\ge2$ passes through $P$ iff $g\equiv0$, and $j^2g=q/2$.
- At rank 4, if the lowest forms of $g_1,g_2$ (after recombining proportional quadrics) are coprime, then
  $\dim_PZ=1$.
- Hence every point of a component of dimension $\ge2$ lies in $\Sigma_\infty$ (rank 5) or in $\{\operatorname{rank}\le4\}$,
  and $\mathcal E_0\subset\pi(\Sigma_k\cup\{\operatorname{rank}\le4\})$ for every $k$.

*Check.* I read it line by line.
- $N=QN+(\ell\cdot N)n$ with $\ell\cdot n=1$. The implicit function theorem solves $QN=0$ for $w\in W$.
- Over $\mathbb F_p$ the same holds formally: $\widehat{\mathcal O}_{Z,P}\cong\mathbb F[[v_1,v_2]]/(g)$, so the
  criterion is valid for the mod-$p$ fibres the lane computes.
- At rank 4, the tangent cone lies in $V(\operatorname{in}g_1,\operatorname{in}g_2)$. Two coprime forms in three
  variables cut out a cone of dimension 1.
- The recombination changes $g_2$ by a multiple of $g_1$. Its cubic is then defined modulo $q_1\cdot$(linear), which
  does not affect coprimality with $q_1$.
- `ls_test` constructs an arc that agrees with the LS arc as long as $\ell\cdot e_j=0$. So the first nonzero
  $\ell\cdot e_j$ is the order of $g(sv)$, which is the multiplicity of $g$ for a random $v$. The assertion that all
  lower coefficients vanish is a real internal check.

*The brief's trichotomy* ("rank 5 with $q\equiv0$, or rank $\le4$, or the polar locus") covers every case. It is even
generous: the local criterion holds at every point of $U$, polar points included. The polar locus is special only
because there $\Pi$ is undefined and the dimension counts of Theorem B do not apply.

*Grade:* **ACCEPTED** (elementary; complete as written).

*The expected dimensions are counted, not justified* (heuristic). The chain 13, 10, 6, 1, empty comes from
codimensions 2, 3, 4, 5, 6.
- These are lower bounds for the dimension of each nonempty component. A counterexample is precisely a failure of
  the count.
- Supported so far: the dominant components of the $\theta$-fixed planting systems have the expected dimension
  (finite random fibres, e.g. 1373, 366, 40, 33). Off $\theta$, the rank-$\le5$ stratum does too (my 176-point
  fibres, verdict 7).
- Off $\theta$, nothing beyond the first jet is tested.

**2. No component of dimension $\ge2$ at random points of the special strata (result.md §1 item 1, §3).**
*Statement.* At the planted $\kappa$, all 15 coordinate-pair cuts of $Z(\kappa)$ are the unit ideal mod $p$. The
strata:
- polar $\mathcal B_3^a$, $\mathcal B_3^b$, $\mathcal B_2$;
- $\theta$-fixed: rank $J_+\le2$, rank $J_-\le1$, rank $\le3$, and rank 5 with $q\equiv0$;
- symmetric Killing: $q\equiv0$, rank $J_-\le1$, rank $J_+\le2$;
- the resonant Killing family.

With w1, every one of them is unit at both primes. w1 also covers free fall, $g=k=0$, symmetric $g=k=0$ and random
$\kappa$ at 65519.

*The test is valid.* Let $C$ be a component of dimension $\ge2$.
- $R_0$ is monic in $\eta$ up to the unit $-16cdt^2$, so $\eta$ is integral over the six other coordinates on $U$.
  The projection of $C$ to $(t,c,d,a,u,v)$ is therefore finite, and some pair $(x,y)$ of these coordinates is
  algebraically independent on $C$.
- The image of $C$ in the $(x,y)$-plane is then dense and constructible. A random $(x_0,y_0)$ lies in it, except
  with probability about $\deg/p$.
- So *some* cut, not *every* cut, meets $C$, and "all 15 unit" excludes $C$.
- The guard $z\,tcd-1$ (on the coordinates among $t,c,d$ that are not cut; the cut values are nonzero) removes
  exactly the complement of $U$. On $U$, $V(\text{rows})=V(\text{numerators})$, because the denominators are
  monomials in $t,c,d$.

*Checks:*
- the 65519 run at Killing $q\equiv0$ reproduces (verdict table above);
- Singular, with my own loader and $D$, agrees on three cuts: $(t,c)$ and $(c,d)$ at the fixq0 seed-1 $\kappa$, and
  $(t,c)$ at w1's killrank4 seed-1 $\kappa$ mod 65519, all UNIT;
- the planted-point control in Singular (cut through $P$) is NOT UNIT, of dimension 0 with vdim 2.

*Grade:* **ACCEPTED as CLAIM, two primes, with a second engine on three cuts.**

*Scope.* Mod $p$; one random point per stratum and seed; the 15 cuts only at $\mathbb F_p$-rational $\kappa$. What it
shows: no component of the stratum lies wholly over $\mathcal E_0$, i.e. $\mathcal E_0\cap\pi(S)$ is not dense in
$\pi(S)$. It says nothing about special points of $\pi(S)$, and nothing about $\mathcal E_0$ off the tested families.

Two of the rows carry no information beyond Theorem B:
- Random $\kappa$: Theorem B already puts $\mathcal E_0$ in a closed set of dimension $\le12$.
- Very likely $\mathcal B_3^a$ and $\mathcal B_3^b$. `polar.py a` and `polar.py b` sample a 14-parameter family (8 low
  constants, 5 coordinates, a point of the $m$-line). If $Z(\kappa)$ meets $\{Da=0\}$ in a nonempty finite set for
  generic $\kappa$, that family dominates $\mathbb C^{14}$, and a random point of it is a random $\kappa$.
- $\mathcal B_2$ fixes $h_F$ by $P$ and samples at most a hypersurface of $\kappa$-space.

These rows are pipeline checks, not tests of the polar locus as a home for $\mathcal E_0$. Such a home would be a
component inside $\{Da\,Db=0\}$ at special $\kappa$, which the lane lists as (e).

**3. Local dimension 1 at the planted points (result.md §1 item 2, rational points).**
*Statement.* At every planted point the local test gives $\dim_PZ(\kappa)=1$:
- rank 5: LS order 4;
- rank 4: coprime quadrics, or after recombination a coprime quadric and cubic;
- rank 6 (polar): smooth.

*Independent re-derivation* (`review/sing_local_all.txt`, `review/sing_cone_all.txt`): at all 18 planted rational
points in `runs/` (both primes where they exist), the generators vanish, and the rank and $HS(k)$, $k=1..7$, are:

| points | rank $J$ | $HS(1..7)$ | meaning |
|---|---|---|---|
| fixq0 s1 (65521), killq0 s1 (both primes) | 5 | 1,3,6,10,14,18,22 | a plane curve germ of multiplicity exactly 4 (a surface would give 15, 21, 28) |
| fixoddr4 s1 (both primes) and s2, killodd4 s1 (both primes) | 4 | 1,4,9,15,21,27,33 | one quadric and one cubic, a complete intersection: the "proportional quadrics" of the parity argument, seen independently |
| fixrank4 s1, killrank4 s1, resonant s1 (both primes) | 4 | 1,4,8,12,16,20,24 | two coprime quadrics ($HS(3)=8$, $HS(4)=12$ already prove coprimality) |
| fixrank3 s1 (both primes) | 3 | 1,5,12,20,28,36,44 | three quadrics, a complete intersection of degree 8 |
| polar a, b (both primes), b2 | 6 | 1,2,...,7 | smooth curve |

- The cone certificate gives $\dim V(T)=1$ at all 18 points.
- Mora's `dim(std(I))` gives 1 where it fit in 3.5 GB (the rank-5 and rank-6 points).
- At rank 5, $HS(5)=14<15$ alone proves $g\not\equiv0$.

*Grade:* **ACCEPTED as CLAIM** (mod $p$, at these points), second engine and method. New: the lane had no local test
at the rank-3 points. They also have local dimension 1 (certificate).

**4. Local dimension 1 at all points of random fibres of seven $\theta$-fixed strata (result.md §1 item 2,
"all orbits").**
*Statement:* every Galois orbit of the random fibre of each planting system gives local dimension 1, at both primes.
The fibres are: $q\equiv0$ (1373 points), Killing $q\equiv0$ (366), rank $J_-\le1$ (33), rank $J_+\le2$ (40),
Killing $J_-\le1$ (9), Killing $J_+\le2$ (5) and resonant (119).

*Checks:*
- The rerun of fixq0 reproduces exactly.
- At the orbits of degree $\le3$ (fixq0), $\le5$ (fixrank4) and $\le4$ (fixoddr4) at 65521, Singular over its own
  $\mathbb F_p[\theta]/\phi$ gives the same rank, the same $HS$ pattern as in verdict 3, and cone bound 1. That is 13
  orbit points, 6 of them in non-rational orbits (degrees 2, 3; 2, 5; 2, 4).

*Caveats:*
- (i) `extls.c2_ext` (rank 4) is a one-sided Monte Carlo test. A nonzero resultant along one random affine line in
  the kernel proves coprimality unless the line's direction $B$ lies on the common factor; the code does not check
  that the leading coefficients are nonzero. The error is at most about $2/p$ per orbit. `ls_ext` (rank 5) is
  deterministic.
- (ii) The planting charts ($\ell_0=1$, the kernel normalizations, the guard $u\ne0$) miss components that lie
  outside them.
- (iii) For fixrank4 and resonant, the all-orbit fibre is that of attempt 0, which has no rational point. The
  planted $\kappa$ with the 15 cuts comes from a later attempt, so it is a different random fibre.

*Grade:* **ACCEPTED as CLAIM, two primes**, for the conclusion "every component of these strata that dominates the
planting parameters (inside the charts) has local dimension 1 at its generic points". For $q\equiv0$ in particular,
$\Sigma_4^\theta$ is a proper closed subset of each such component. Nothing is said about $\Sigma_4^\theta$ itself
(expected: finitely many scaling orbits), or about components that do not dominate.

**5. The controls (result.md §1 item 2, last bullet).**
- **`lscontrol` ($DR_2\to DR_1$) is trivial as a test of detection.** The left kernel is $e_{DR_1}-e_{DR_2}$, so
  $\ell\cdot N\equiv0$ as a polynomial, and $g\equiv0$ comes out along any arc. It does exercise the arc
  construction (the assertions on the lower coefficients).
- My non-trivial control replaces $DR_2$ by $(1+t)DR_1$. Then $\ell\cdot N=(t_0-t)DR_1\not\equiv0$, and
  $V(R_0..R_3,DR_1)$ is $\ge2$-dimensional.
  - `ls_test` returns 0 to order 7 at four points, in two directions.
  - Singular gives $HS=1,3,6,10,15,21,28$ and cone bound 2.
  - Meanwhile, at the same points the true system gives order 4.
- So the test detects a surface when there is one. The lane's conclusion stands; its control was weaker than
  described.
- `paircontrol` (NOT UNIT when $DR_2\to DR_1$) is forced by the equation count. It only shows that the machinery can
  say NOT UNIT. The brief writer's planted-point control, and mine in Singular, are the better ones.
- `c2control` (raw proportional quadrics give resultant 0) is fine.

*Grade:* accepted, with the remark on `lscontrol`.

**6. Parity at $\theta$-fixed points (result.md §2.1 "Parity").**
*Statement:*
- $J=J_+\oplus J_-$ with sizes $4\times3$ and $2\times4$, so rank $\le5$ at every $\theta$-fixed point.
- At rank 5, $g$ is even. Its cubic vanishes and the decisive order is 4, then 6.
- At rank 4 with rank $J_-=1$, the two quadrics are proportional.
- At rank $J_+=2$ there are no even–odd cross terms.

*Check:*
- The block structure follows from the $\pm1$ eigenspaces of $d\theta$ at a fixed point. The split 4+2 generators and
  3+4 directions is the lane's (`fixparity.py`, numerical).
- The pivot complement $W$ used in the code is not $\theta$-invariant, so the computed $g$ need not be exactly even.
  But the multiplicity and the lowest form do not depend on $W$, so the statements hold.
- My $HS$ data confirm the predicted shapes independently: multiplicity 4 at $q\equiv0$, and exactly one quadric at
  $J_-=1$.

*Grade:* **accepted in outline.**

**7. Off-$\theta$ rank-5 points (my question).**
- The lane writes (§5(a)) "untested beyond the generic rank-5 points, where $q\ne0$ (S4)". S4's Appendix tested
  only the two $\theta$-fixed families.
- I planted random off-$\theta$ rank-5 points (`review/genrank5.py`: $P$'s six coordinates and seven low constants
  random; unknowns $\eta,\omega_F$ and the left kernel; 7 equations in 7 unknowns).
- The fibre has 176 points at both primes.
- At the rational point at each prime: rank 5, $q\ne0$ with nonzero discriminant, LS order 2.

*Grade:* CLAIM, two primes. The generic point of the dominant component of $\{\operatorname{rank}\le5\}$ off $\theta$
has local dimension 1 (tangent cone: two lines), and $\Sigma_2\subsetneq\Sigma_0$ there. Expected, and now checked.

**8. Polar structure (result.md §2.2).**
- On $\mathcal B_2$, rank $A=2$, and the $DR_1,DR_2$ rows of $B$ vanish. This is consistent: if the
  $m$-coefficients of $R_1,R_2$ depend on $(t,a)$ only, those of $DR_i$ are combinations of $Dt$ and $Da$, and both
  vanish on $\mathcal B_2$. Indeed $Dt=t(2(c+d-a)-\delta t)=0$ when $a=c+d-\delta t/2$.
- Planted points have rank 6 (Singular: smooth).

*Grade:* CLAIM (random points), not checked further.

**9. Ends (result.md §2.3).**
- The top weighted forms vanish on two 3-dimensional components $\{a=0,\eta=u(u+v)\}$ and $\{a=0,\eta=-v(u+v)\}$
  in $(a,u,v,\eta,G)$, so the asymptotic test at weights $(1,1,1,2)$ is inconclusive.
- Reproduced (Singular, exact, one engine). The top forms themselves come from the lane's `fl.py` numerators; I did
  not re-derive them.

*Grade:* accepted as stated (incidental, inconclusive).

**10. Failures (result.md §4, §6).**
`planeh.py` (2.8 GB), `genq0.py` (w2: 60 GB, both primes) and `genrank4.py` (w3: 60 GB at 65521) gave no answer. This
is reported correctly. The off-$\theta$ strata $\{q\equiv0\}$ and $\{\operatorname{rank}\le4\}$ are **not checked by
computation**.

## Cluster results w1, w2, w3 (checked 2026-12-08 14:00-14:25)

**w1** (job 32245969): COMPLETED, 28 of 28 tasks.
- *Code.* The job was preempted once.
  - The log shows restart 1 at checkout `55ef2e3`, with "3 done before". So 25 tasks ran at `55ef2e3` and 3 at the
    submit checkout `5807cde`. The JOBS row's "rerun from scratch" is inexact.
  - Between the two checkouts the code the tasks run is unchanged: `task.py`, `polar.py`, `fixrank4.py`, `fixq0.py`,
    and in `m166lib.py` the functions used. The diff adds an environment-guarded control in `ls_test` and a new
    function `corank2_higher`.
- *Inputs.* I regenerated four tasks at HEAD (killrank4 1 65519, polar_a 1 65519, gksym 2 65521, ff 1 65519). KAPPA,
  P and the planting input sha256 are identical to the outputs. fixq0 2 65521 matches the lane's workstation test
  (sha256 `c4fa744856db5902`).
- *Answers.* Every task file has 15 RESULT lines, all UNIT. The LOCAL lines are rank 5 with order 4 (fixq0), rank 4
  with common factor 1 (fixrank4, killrank4), and rank 6 (polar). Singular reproduces one w1 cut (verdict 2).
- *Meaning.*
  - The second prime is now in for polar $\mathcal B_3^a$ and $\mathcal B_2$, $\theta$-fixed $J_+\le2$,
    $\theta$-fixed $q\equiv0$ (seeds 2-3 at 65521, seeds 1-2 at 65519) and Killing $J_+\le2$.
  - Free fall (random $\alpha,\beta,\gamma$), $g=k=0$, symmetric $g=k=0$ and random $\kappa$ are now in at 65519.
  - No verdict changes. Verdicts 2-4 are at "CLAIM, two primes" with w1 included.

**w2** (jobs 32248674/5): NO ANSWER at both primes. The memory cap of 60 GB was hit after about 48 min.
- The 65521 input sha256 `c3d3cb3e77f53f87` equals the workstation run's (`runs/genq0_s1_p65521.txt`).
- The checkout was `5da2e45`.
- Nothing is learned. Off-$\theta$ $q\equiv0$ stays untested.

**w3** (jobs 32250328/32): NO ANSWER at 65521 after 5162 s, 60 GB (orchestrator). The input sha256
`acf1acdbb0de7645` equals the workstation run's (`runs/genrank4_s1_p65521.txt`). 65519 is still running and is
expected to hit the same cap.
- *What an answer would decide.* `dim1: True` with 15 unit cuts would make the generic off-$\theta$ rank-$\le4$ point
  a tested CLAIM at one prime. That changes no verdict.
- A common factor (`dim1` False/None) or a NOT UNIT cut would be a candidate jumped fibre. It would overturn the
  lane's null picture and reopen the threefold and surface nodes of (T).
- It can be checked cheaply: `review/sing_local.py` and `review/sing_cut.py` at the transcript's KAPPA/P lines take
  seconds to minutes.
- "dimension 1" (the planting system is positive-dimensional) would mean the rank-4 conditions are dependent off
  $\theta$, an excess, to be reported.

## Errors and overstatements

- `result.md` l. 87-88 (table "Expected dimensions"): "1, a single scaling orbit" should read "expected 1, i.e.
  finitely many scaling orbits", and "empty" should read "expected empty". These are counts (heuristic), not
  results.
- `result.md` l. 90: "A 2-dim component $C$ puts $\{\kappa\}\times C$ into $\Sigma_\infty$". Correct: its rank-5 points
  lie in $\Sigma_\infty$, its rank-$\le4$ points in $\{\operatorname{rank}\le4\}$.
- `result.md` l. 69-72 (and §1 item 2): "positive controls for both tests". The `ls_test` control ($DR_2\to DR_1$)
  makes $\ell\cdot N\equiv0$ identically, so it is trivial. The non-trivial control (verdict 5) confirms the
  conclusion.
- `result.md` l. 282-283: "generic rank-5 points, where $q\ne0$ (S4)". S4 tested only $\theta$-fixed families. The
  off-$\theta$ statement is my verdict 7 (CLAIM, two primes).
- `result.md` l. 24-34 (table): "all 40 points of the fibre" and "all 119 points" refer to the attempt-0 fibres. The
  cuts were run at a rational point of a later attempt (verdict 4 (iii)). The w1 column is now "unit".
- `result.md` l. 254: "radial model, free fall, random constants. All unit at 2 primes". The brief has two primes
  only for the radial model. Free fall ($\alpha=\beta=\gamma=0$ and one random member) and random $\kappa$ were at
  65521. w1 now adds a random free-fall member and a random $\kappa$ at 65519: different points.
- `result.md` §1 item 1 table and §2.2: the polar rows read as tests of the polar locus. For $\mathcal B_3^{a,b}$
  they are very likely random-$\kappa$ tests (verdict 2), and those are implied by Theorem B.
- `result.md` §6: the w1, w2, w3 statuses are outdated (see above).
- `extls.c2_ext` docstring ("resultant != 0 proves the lowest forms coprime"): true unless the random direction
  lies on the common factor, i.e. a one-sided Monte Carlo test (verdict 4 (i)).

## Relation to the graph

No fact is contradicted. M163 Theorem B (ACCEPTED) is used as stated. Proposed text for the merge:

1. **Local criterion for jumped fibres of $Z(\kappa)$ (M166 §2.1)**, proved, ACCEPTED (M166 REVIEW, verdict 1).
   - On the chart $U$, for every $\kappa$ with $\delta\ne0$ and every $P\in Z(\kappa)$ with
     $\operatorname{rank}J_P=5$: $Z(\kappa)$ near $P$ is $\{v\in\ker J_P: g(v)=0\}$ with
     $g(v)=\ell\cdot N(P+v+w(v))$ (Lyapunov–Schmidt).
   - A component of dimension $\ge2$ passes through $P$ iff $g\equiv0$, and $j^2g=\frac12q_P$.
   - At rank 4, coprime lowest forms of the two LS functions give $\dim_PZ(\kappa)=1$.
   - Hence $\mathcal E_0\subset\pi(\Sigma_\infty\cup\{\operatorname{rank}J\le4\})$, with
     $\Sigma_\infty=\{(\kappa,P):\operatorname{rank}J_P=5,\ g\equiv0\}$.
   - At $\theta$-fixed points (symmetric constants), $g$ has multiplicity in $\{2,4,6,\dots\}$, so S4's
     second-order test is inconclusive exactly where $q\equiv0$ or rank $J_-=1$ (accepted in outline).
   - Expected dimensions of the jet strata: heuristic.
2. **No jumped fibre at random points of eleven special strata (M166)**, CLAIM, two primes, ACCEPTED as such.
   - For $\kappa$ planted mod 65521 and mod 65519 with a point of the stratum, all 15 coordinate-pair cuts of
     $Z(\kappa)$ are the unit ideal, and the local dimension at the planted point is 1.
   - The strata: polar $\mathcal B_3^a$, $\mathcal B_3^b$, $\mathcal B_2$; $\theta$-fixed with rank $J_+\le2$,
     rank $J_-\le1$, rank $\le3$, and rank 5 with $q\equiv0$; symmetric Killing with $q\equiv0$, $J_-\le1$,
     $J_+\le2$; the resonant family.
   - Also free fall, $g=k=0$, symmetric $g=k=0$ and random $\kappa$.
   - Second engine: Singular (own loader and $D$) on three cuts and on all 18 planted local tests.
   - Scope: only that no stratum lies wholly over $\mathcal E_0$. The random-$\kappa$ and (very likely)
     $\mathcal B_3$ rows are implied by Theorem B.
3. **Local dimension 1 on random fibres of the $\theta$-fixed strata (M166)**, CLAIM, two primes.
   - At every point (all Galois orbits) of a random fibre of the seven $\theta$-fixed planting systems:
     $q\equiv0$ (1373 points), Killing $q\equiv0$ (366), $J_-\le1$ (33), $J_+\le2$ (40), Killing $J_-\le1$ (9),
     Killing $J_+\le2$ (5), resonant (119).
   - Hence on every component of these strata that dominates the planting parameters, a component of dimension
     $\ge2$ of $Z(\kappa)$ can pass only through a proper closed subset. For $q\equiv0$:
     $\Sigma_4^\theta\subsetneq$ each such component.
   - Rank-4 orbits by a Monte Carlo resultant. Singular re-derivation at 13 orbit points.
4. **Generic off-$\theta$ rank-5 points have $q$ nondegenerate (M166 review)**, CLAIM, two primes: one rational point
   of a 176-point random fibre per prime.
5. **Open, not checked by computation:**
   - off-$\theta$ $\{\operatorname{rank}5, q\equiv0\}$ and off-$\theta$ $\{\operatorname{rank}\le4\}$ (w2 and w3 hit
     60 GB);
   - $\Sigma_4^\theta$ and $\Sigma_3,\Sigma_4$ off $\theta$;
   - components inside the polar locus at special $\kappa$.

   (T⁰) itself stays open, parked as lane candidate M166-a (user, 14:03).

## Open questions

1. Is $\Sigma_4^\theta$ (rank 5, $q\equiv0$, quartic $\equiv0$, $\theta$-fixed) a finite union of scaling orbits,
   and is the sextic of $g$ nonzero on it? If so, no component of dimension $\ge2$ passes through a $\theta$-fixed
   rank-5 point (within the charts).
2. Off $\theta$: is the cubic of $g$ nonzero at generic points of $\{\operatorname{rank}5,q\equiv0\}$ (the w2
   question), and is $\Sigma_4$ finite modulo scaling?
3. Off $\theta$: at generic points of $\{\operatorname{rank}\le4\}$, are the two lowest forms coprime (the w3
   question)? Does that stratum have the expected dimension 9?
4. Is there a $\kappa$ for which $Z(\kappa)\cap\{Da\,Db=0\}$ contains a surface?

## What it answers

- **The question.** Is $\mathcal E_0$ empty? Find a component, or reduce $\mathcal E_0$ to an explicit locus and
  test it.
- **The answer.** Neither.
  - The reduction $\mathcal E_0\subset\pi(\Sigma_\infty\cup\{\operatorname{rank}\le4\})$ is correct and sharper
    than the brief's necessary condition (all orders, every point of the component). But the loci are not computed,
    so "nothing found" does not localize $\mathcal E_0$.
  - The tests are pointwise. They show that no tested family lies wholly over $\mathcal E_0$. Since
    $\dim\mathcal E_0\le12$ is known (Theorem B), this is weak evidence. The lane says so (§4, §5).
  - The two strata where the counting is least supported (off $\theta$) were not reached.
- **The premise.** The brief asked the right question for deciding whether (T)'s threefold and surface nodes need
  formalizing. It also foresaw this outcome ("weak evidence" without part 2). The lane did part 2 as far as the
  workstation allowed.
- **What follows for the equilibrium problem.** Nothing changes. (N) and (T\*₄) are proved independently. (T) stays
  as M163 left it, and the user has decided to formalize its existing proof.

## Tools and techniques

- **The tangent-cone certificate** (`review/sing_local.py`, `CONE=K`; `sing_orbit.py` over $\mathbb F_p(\theta)$).
  - It computes the initial forms of degree $<K$ of a standard basis of $I+\mathfrak m^K$ in `ds`, then $\dim V$ of
    the ideal they span.
  - $\dim V=1$ certifies that no component of dimension $\ge2$ passes through $P$, mod $p$ at that point.
  - It runs in 1-4 s per point here and needs no rank case analysis, no kernel normalization and no parity.
  - It replaces `ls_test`, `corank2_higher` and `c2_ext` (including rank $\le3$, where the lane had nothing), and is
    deterministic.
  - Usable wherever a fibre-dimension question at a point arises (M163's resonant data, M161-type questions).
- **The Lyapunov–Schmidt series** (`m166lib.ls_test`) and the extension-field versions (`extls.py`).
  - Cheap, and "test every point of a random fibre, one point per Galois orbit" is the right default instead of
    rational points only. The lane's remark (§9) is well taken.
- **The pair-cut test** with one guard (brief writer). One $\kappa$ takes about 75 s on 4 cores.

## Important

- Nothing in the graph is shown wrong.
- The merge should use the updated cluster statuses (w1 unit; w2, w3 NO ANSWER) and the corrections above. In
  particular, do not record "q ≠ 0 at generic rank-5 points (S4)" as S4's: it is verdict 7 here.
- Process: the w1 restart ran checkout `55ef2e3`, not the submit checkout, with 3 tasks kept from the first start.
  It is harmless here (the code is unchanged), but the JOBS OUT row says "rerun from scratch".

## Next steps

Per the user's decision: no larger cluster reruns, (T⁰) parked as M166-a.

- **A uniform argument.** I do not see one.
  - $Z(\kappa)$ is not $D$-invariant, so no derivative argument applies (S4 Sec. 2.3 item 2).
  - Once $\delta=1$ the scaling symmetry is used up.
  - The ends at weights $(1,1,1,2)$ are inconclusive (§2.3). A next-order ends analysis along the two cylinders
    $\eta\approx u(u+v)$ and $\eta\approx-v(u+v)$ with $a=o(u)$ is the only uniform route I can name. It would only
    exclude components on which $t,c,d$ are bounded.
- **A cheap decisive test.** I see none.
  - A counterexample would sit in $\Sigma_\infty$, i.e. in an excess intersection. The natural candidates are the
    points of $\Sigma_4^\theta$ and $\Sigma_4$, expected finitely many scaling orbits.
  - Computing them is the 38-unknown system of result.md §7 (or larger off $\theta$). No 1-parameter slice meets
    them generically.
  - Pointwise tests at given $\kappa$ are cheap (15 cuts in about 75 s; local certificate in seconds). They decide
    only the $\kappa$ they are given.
- **If M166-a is revived:**
  - Use the tangent-cone certificate as the local tool.
  - First look for a smaller formulation of the off-$\theta$ plantings. The rank-5 planting is tiny (7 unknowns,
    176 points, 0.1 s; `review/genrank5.py`). The blow-up comes with the auxiliary unknowns of the $q\equiv0$ and
    rank-4 conditions ($w_2$ has 20 unknowns, $w_3$ has 14), whose equations have degree 3-7 after $B^{-1}$ is
    eliminated. I have no smaller formulation that I have tested. That is a lane-sized idea, not a rerun.
