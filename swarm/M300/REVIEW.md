# M300 review: symmetric periodic orbits of the vacuum level-≤4 flow

Referee: Claude Opus 5.5, 20 Dec 2026, cores 0-1. Read: BRIEF.md, BRIEF_NOTES.md, result.md, NOTES.md,
`code/rigid_modp.py`, `code/conic_modp.py`, `code/pstar_modp.py`, `code/killing_rank.py`, `code/lm.py` (scan mode),
the cited logs; facts `7f4c1a9f`, `fa5003f0`, `6ef55225`, `828a3af9`, `42a45e8c`, `85a384b9`, `64f35a61`, `4b1dee36`,
`2f15dd88`; M126 result.md §7, M277 REVIEW.md, M299 result.md. My scripts and logs: [review/](review/).

**Headline.** The exact rigidity results hold. They are reproduced, and they are confirmed by a second engine of my
own, written from M126's level-3/4 rows. That engine shares no code with X64's export of $X$ and $\Xi_4$, or with the
lane's prolongation, Jacobian and dictionary code.
- Near P\* and near the vacuum conic, the complexified solution set of levels ≤ 4 is the 3-dimensional orbit of the
  flow, the rotation and the scaling, at all seven constants (results 0 and 2: **ACCEPTED, exact**).
- The search is a separate matter. It is numerical, found nothing, and by the lane's own basin measurements has no
  power. It is not evidence for $(R4_\sigma^{\rm per})$.
- One side result is wrong. The Killing family has dimension 9, not 8. So the "extra tangent direction" at the
  Killing point does not exist, and next step 6 is void.
- The decisive files of result 2 are **not committed** (Important).

## Reruns

| command (all `SW_CORES=0-1 swarm/sw run M300 …`) | time | outcome |
|---|---|---|
| `swarm/M300/code/rigid_modp.py 24 4` | 99 s | identical to `rigid_modp.txt` (working-tree version), timings aside ([rerun](review/rerun_rigid_modp.txt)) |
| `swarm/M300/code/conic_modp.py 24 2` (uncommitted file) | 90 s | identical to `conic_modp.txt` ([rerun](review/rerun_conic_modp.txt)) |
| `swarm/M300/code/pstar_modp.py 10 6` | 9 s | identical to `pstar_modp10.txt` |
| `swarm/M300/code/screw.py` | 2 s | identical to `screw.txt` |
| `review/check_primes.py` | 1 s | the arithmetic of the conic's reduction ([log](review/check_primes.txt)) |
| `review/jet126.py pstar M 41 53 73 89`, M = 16, 18, 19, 20, 26 | 16 s at M = 26 | referee engine at P\* ([log](review/jet126_pstar.txt)) |
| `review/conic_jet126.py conic M 1000537:755436:332286 [1000721:909291:416276]`, M = 16…20, 26 | 88 s at M = 26 | referee engine at the conic, all 32 sign points ([log](review/jet126_conic.txt)) |
| `review/jet126.py killing M 41 53 1000537`, M = 16, 22, 30; `review/killing_family.py killing 22 41 53 1000537` | 18 s | Killing control ([log](review/jet126_killing.txt), [family](review/killing_family.txt)) |
| `review/negctl.py x 20 41 53` | 3 s | negative controls ([log](review/negctl.txt)) |

**The referee engine** (`review/jet126.py`).
- **Inputs.** It uses only M126's polynomials $\mathcal C_3,w_{11},e_{03},e_{12}$ (`level4.compute`; fact
  `64f35a61`, confirmed by independent derivations) and M126's derivation ($K'=g-2\bar KQ$, $g'=h_FK-2\bar gQ$ and
  conjugates, $DQ_j=Q_{j+1}$). $\mathcal C_3$ and $w_{11}$ are real ($\mathrm{cj}=$ itself, checked); $e_{03},e_{12}$
  enter with their conjugates.
- **Unknowns.** $K_0,\bar K_0,g_0,\bar g_0$, the Taylor coefficients $q_0..q_M$, $\bar q_0..\bar q_M$ of $Q,\bar Q$, and
  the 8 constants (with $h_{FFF}$), all independent and complex.
- **Rows.** Every Taylor coefficient of the six polynomials that involves only $q_j$ with $j\le M$.
- **Base series.** It is solved from the initial data order by order. $\mathcal C_3[n]$ and $w_{11}[n-1]$ fix
  $q_{n+2},\bar q_{n+2}$; the $2\times2$ minors are checked to be units. At $n=0$ the second equation is $J=0$.
  $h_{FFF}$ comes from $e_{03}$.
- **Positive control.** Every $e_{03},e_{12}$ row and its conjugate must then vanish, at all orders.
- **Rank.** The engine computes the kernel of the Jacobian of all rows over $\mathbb F_p$ (python-flint), then
  projects it to the initial data $(K_0,\bar K_0,g_0,\bar g_0,q_0,\bar q_0,q_1,\bar q_1,q_2,\bar q_2$, constants$)$.
- **Why the projection bounds the tangent space.**
  - Let $\Phi$ be the series map: initial data to the jet. The initial data of solutions are the zero set of
    $F\circ\Phi$, where $F$ are the rows.
  - $\ker d(F\circ\Phi)$ injects into $\pi_0(\ker dF)$, because $\pi_0\circ d\Phi=\mathrm{id}$.
  - So a projected kernel of dimension 3 gives rank $\ge13$ on the lane's 16 unknowns. This is the lane's hypothesis
    for the implicit-function argument, reached without $X$ or $\Xi_4$.
  - The kernels decrease with $M$.

## Verdicts

**Exact results**

0. **P\* is rigid among all solutions of levels ≤ 4.**
   - *Statement.* $V=\{X^k\Xi_4=0,\ k\ge1\}$ lies in $\mathbb C^{16}$: the 9 state coordinates complexified, and the 7
     constants (fact `7f4c1a9f`; $W\ne0$, $Q\ne0$). Near P\* (`swarm/M132/lane/exact_point.json`, chart $k=1$),
     and near its Galois conjugate and sign images, $V$ is the 3-dimensional orbit of the flow, the frame rotation and
     the scaling. So P\* has no deformation at levels ≤ 4: not symmetric, not at other constants, not complex.
   - *Grade:* **ACCEPTED (exact).**
   - *Lane.* Rank 13 of the Jacobian of $c_1..c_n$ for $n=16..24$, mod 41, 53, 73, 89. The flow, rotation and
     scaling vectors lie in the kernel exactly, and the controls pass.
   - *The reduction argument* (result.md l. 64-67) is correct. The field is $\mathbb Q(i,\sqrt D,\gamma)$, not
     $\mathbb Q(\sqrt D,\gamma)$. One degree-1 prime suffices; the rank is the same in every embedding, so it covers
     the conjugates. The other primes are repeats.
   - *Referee engine,* at all four primes:
     - The series solved from P\*'s initial data makes all 92 non-trivial rows vanish ($M=26$). This is also a check
       of P\* in M126's own rows, without X64's export.
     - The projected kernel has dimension 5, 4, 4 at $M=16,18,19$, then **3 at $M=20$ and $26$**. It is exactly the
       span of the flow, the rotation and the scaling; their Jacobian residues are 0.
     - Negative controls: with $\ell_{GG}+1$, 66 of 105 rows are nonzero; at a random point, 67 of 105.
   - *Missing:* nothing.
1. **P\* is a regular, isolated point of $V_\sigma$.**
   - *Grade:* **ACCEPTED.**
   - *The lane's determinant.* The Jacobian of $\xi_2..\xi_{16}$ in $w$ has $\det\ne0$ mod 41, 47, 53, 73, 79
     (reproduced; one engine).
   - *It also follows from result 0, by parity.*
     - At a point of Fix, $\sigma$ reverses $X$ and conjugates the rotation to its inverse. So $X$ and the rotation
       generator are $\sigma$-odd.
     - The scaling preserves Fix but changes $k$.
     - So $T_{P^*}V\cap T(\mathrm{Fix}\cap\{k=1\})=0$, because P\* is not Killing. The even conditions restricted to
       the chart therefore have rank 8.
2. **The vacuum conic is rigid among all solutions of levels ≤ 4.**
   - *Statement.* As in result 0, at M277's conic, in M126's chart at the symmetry point $\kappa^2=A+e$. The
     dictionary is $a=\sigma$, $\omega_0=-n$, $h_F=-n^2$. The statement holds at all 16 sign choices of
     $(i,n,e,k)$. These include the second symmetry point ($e\mapsto-e$) and the reflection.
   - *Hypothesis:* the conic is a level-≤4 solution in M126's chart. This is M277 REVIEW 1a (ACCEPTED; M126 rows at
     60 digits).
   - *Grade:* **ACCEPTED (exact).**
   - *Lane* (`conic_modp.py`, uncommitted). Rank 13 for $n=16..24$ at both primes and all 16 signs. Constants solved
     from M126's rows; $\omega_G=\ell_{FG}=0$ comes out of the solve.
   - *The reduction argument* (result.md l. 123-131), checked in `check_primes.txt`:
     - $q$ is irreducible (flint factorisation). It is even, $q=r(A^2)$, with $r$ irreducible.
     - $A=755436$ and $909291$ are simple roots.
     - $\gcd(h,g)$ mod $p$ has degree 1 at both primes, so $s$ reduces to the unique common root. Also, $q$ occurs to
       the first power in $\mathrm{Res}_s(h,g)$, so $s\in\mathbb Q(A)$.
     - The denominators of $N$ are nonzero. $N$, $A^2-1$, $-1$, $A\pm e$ are squares, with $(A+e)(A-e)=1$.
     - The simple root makes $\mathbb Z[A]_{(p,A-a)}$ a DVR with residue field $\mathbb F_p$. Every place of the
       coordinate field above it then reduces the conic to one of the 16 points.
   - *Referee engine,* with my own implementation of M277's referee's dictionary, at all 32 points of both primes:
     - (L2) holds on the dictionary series.
     - The constants solved from $\mathcal C_3$ and from the level-4 rows (with conjugates) equal the lane's.
     - The series solved from the initial data equals the dictionary series.
     - All rows vanish.
     - The projected kernel is 5, 4, 4, 3 at $M=16,18,19,20$, the same profile as P\*, and **3 at $M=26$**. It is
       spanned by the flow, the rotation and the scaling.
   - *Missing:* nothing for the statement as conditioned on 1a.
   - *Relation to M277.* It upgrades M277 REVIEW 1d ("rigid, accepted in outline; missing a second prime or the
     rank over $\mathbb Q(A)$"), in M126's formulation.

**Numerical results**

3. **The conic's cell from M126's flow.**
   - Angle $0.8239248170\,\pi$, translation $-0.099015990047$.
   - *Grade:* numerical (float64, DOP853 $10^{-13}$); reproduced. It is a third engine for M277 1c (ACCEPTED) and
     agrees to 12 digits.
4. **P\*'s real orbit reaches no rotated Fix.**
   - *Grade:* **ACCEPTED**, as a consequence of the accepted formula of `42a45e8c` (M132 verdict 4). There
     $\mathrm{Re}(\bar Kg)=-\sqrt{-C}\tan(\sqrt{-C}s)$ with $|K|=1$. It vanishes only at $s=0$ on $(-2.968,2.968)$,
     and $g$ and $Q$ have a pole at the ends. `orbits.txt` illustrates this numerically.
   - "Periodic through the pole with period $\pi/\sqrt{-C}$" is CLAIM, and not needed.
5. **Search.**
   - *Grade:* numerical, CLAIM. It carries **no evidence** for $(R4_\sigma^{\rm per})$, as the lane says.
   - *Counts.* They match the logs and jsonl files: 1440/132, 624/4, 384/20, 864/50, 720/16. Every run stopped at a
     time cap or the session break and is reported as such.
   - *Provenance.*
     - The floored scans started after the last change of the committed `lm.py` (12:44:44; efe70f1), at 12:44:47
       and about 12:58.
     - `scanA_B` started about 12:18:30. It ran the `lm.py` committed at 12:36 (caf5731); the only later change is
       the `M300_FLOOR` option (default off) and two jsonl fields.
     - `scanB_B` ran `shoot.py` of 4e5ca7e.
     - The output formats match those versions.
     - The scans' command lines (number of batches, time caps) are not recorded; they can be inferred from the logs.
   - *End points.* The classification of the low-residual end points (the $W=0$ locus, the $Q(0)\to0$ valleys as
     artefacts of row equilibration, undecided interior near-solutions) is CLAIM. I did not rerun it.
6. **Power of the tools.**
   - *Grade:* numerical, CLAIM. The conclusion is heuristic: a basin of relative size about $10^{-3}$ in 8
     dimensions makes random multistart powerless. I accept the conclusion as stated.
   - *Pitfall.* Row-equilibrated residuals produce false end points near $Q(0)\to0$.

**Side results**

7. **Same rank profile at P\* and at the conic** (11, 12, 12, 13 for 13–16 rows).
   - *Grade:* exact at the tested primes. My engine shows the same coincidence in its own count (5, 4, 4, 3).
   - The reading "the profile belongs to the system, so non-Killing solutions are expected to be rigid" is heuristic.
8. **Side observation at X64's Killing point** ("tangent space 9, one more than the family"): **rejected.**
   - The Killing family has dimension **9** in the 16 unknowns, not 8. See M126 Theorem 5(a), with parameters
     $(K,\tau_0,Q_0,C_0,O_0)\in\mathbb C^*\times\mathbb R\times\mathbb C^3$, and Prop. 7.1: "$16-7=9$".
   - `review/killing_family.py` parametrises the complexified Killing jets. The Killing family's tangent space at
     X64's point is 9-dimensional at 41, 53 and 1000537 ($M=22$), and equals the solution set's tangent space.
   - The projected kernel stays 9 up to $M=30$.
   - So rank 7 is exactly the family's codimension, and nothing extra is there. The control itself stays valid:
     rank $7<13$ shows that the test sees families.

## Errors and overstatements

1. **The Killing family's dimension.**
   - *Where:* result.md l. 58-63 (the side observation), l. 352-355 (next step 6); `code/killing_rank.py` docstring
     l. 3-6.
   - *Correct statement:* "The Killing family has dimension 9 (M126 Thm 5(a), Prop. 7.1). Rank 7 at X64's Killing point
     equals its codimension. The tangent space there is the family's (referee, exact mod 41, 53, 1000537, $M\le30$)."
   - Next step 6 should be dropped.
2. **The field of P\*.**
   - *Where:* result.md l. 64 and l. 88.
   - *Correct statement:* the field is $\mathbb Q(i,\sqrt D,\gamma)$. The chart has $g=i\gamma$. This does not change
     the argument.
3. **The brief's exclusion of P\*.** BRIEF_NOTES l. 41-42 and BRIEF.md ("their data are constant modulo the rotation,
   so they are periodic too"; "M277's wording of (R4$^{\rm per}$) is false as stated").
   - Result 4 shows these statements are false, and they already follow from `42a45e8c`.
   - **M277's wording of its open question 2 stands as it was:** P\* is not a periodic real solution and needs no
     exclusion.
4. **The time line in result.md.**
   - *Where:* result.md l. 3, and l. 325.
   - *What it says:* "11:11–15:25" on l. 3; on l. 325, "Nothing after the 13:15 commit".
   - *Correct statement:* the lane ended about 13:50; 15:25 was its deadline. The last commit is e014f05 at 13:07:35.
     In it `rigid_conic.txt` is an empty file.
5. **"Second engine"** (result 0, result 2: `rigid_mp.py`).
   - It is a second solver of the same export, not an independent engine in the sense of `rules/REFEREE.md`.
   - The independent cross-check is the referee engine above.

## Relation to the graph

**New fact (proposed, proved).** *The known non-Killing vacuum solutions of levels ≤ 4 are rigid (M300).*
- *Statement.* Let $V=\{X^k\Xi_4=0,\ k\ge1\}\subset\mathbb C^{16}$: the state $(K,\bar K,g,\bar g,Q,\bar Q,Q',\bar Q',J)$
  complexified, with the 7 constants $h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}$ (`7f4c1a9f`).
- Near P\* (`42a45e8c`), near its Galois conjugate and sign images, and near every point of the vacuum conic (M277
  Theorem C) and its sign images, $V$ is the 3-dimensional orbit of the point under the flow of $X$, the frame
  rotation and the scaling. Equivalently, the Jacobian of $X^1\Xi_4,\dots,X^{16}\Xi_4$ has rank 13 there.
- Neither solution has a deformation as a solution of levels ≤ 4: symmetric or not, at any real or complex
  constants. Both are isolated points of $V_\sigma$ up to scaling; P\* is a regular one.
- *Hypothesis for the conic:* it is a level-≤4 solution in M126's chart, with the dictionary $a=\sigma$, $\omega_0=-n$,
  $h_F=-n^2$ (M277 REVIEW 1a).
- *Grade:* ACCEPTED (exact).
- *Evidence.*
  - *Lane:* rank 13 of the prolongation Jacobian (X64's export, first-order jets over $\mathbb F_p$), with
    reduction at degree-1 primes:
    - P\* mod 41, 53, 73, 89;
    - the conic mod 1000537 and 1000721, at all 16 sign choices above one simple root of the irreducible degree-20
      $q$.
  - *Referee:* an independent engine from M126's rows $\mathcal C_3,w_{11},e_{03},e_{12}$ (no X64 export, no code of
    the lane):
    - the tangent space of the formal solution set, projected to the initial data, is exactly
      span(flow, rotation, scaling) for jet order $M\ge20$, at the same primes and points;
    - the same rank profile at both points;
    - controls: positive (all rows vanish), negative (perturbed and random points), and a family (X64's Killing
      point: tangent dimension 9 = the Killing family's).
- *Files:* `swarm/M300/code/rigid_modp.py`, `rigid_modp.txt`, `code/conic_modp.py`, `conic_modp.txt`,
  `code/pstar_modp.py`, `pstar_modp10.txt`; `swarm/M300/review/jet126.py`, `review/conic_jet126.py`,
  `review/check_primes.txt`, `review/jet126_pstar.txt`, `review/jet126_conic.txt`, `review/killing_family.txt`.
- *Uses:* `7f4c1a9f`, `64f35a61`, `6ef55225`, `42a45e8c`, M277's conic.

**Notes for existing or pending facts.**
- `42a45e8c` (P\*): "Rigid among all solutions of levels ≤ 4, at all constants (M300; new fact above). Its real
  orbit meets Fix once and reaches no rotated Fix before the pole of $g$ and $Q$. Only $K$ is constant modulo the
  rotation, so P\* is no symmetric periodic orbit (M300 result 4, from verdict 4)."
- M277's proposed fact on the vacuum conic (not yet merged): change "rigid … accepted in outline" to "rigid among all
  solutions of levels ≤ 4 in M126's chart, ACCEPTED (exact; M300 result 2, referee engine)". The screw of the cell
  is confirmed by a third engine (M300 `screw.txt`, 12 digits).
- `4b1dee36` (Q8): "Both known non-Killing vacuum solutions of levels ≤ 4 (P\*, the vacuum conic) are rigid (M300).
  A float64 multistart for symmetric periodic orbits (M300) found none, and has no power against conic-like solutions
  (measured basin about $10^{-3}$; CLAIM). Q8 is not moved."
- M277 open question 2 ((R4$^{\rm per}$), pending): keep its wording; P\* is not a member.
- `fa5003f0` and `85a384b9`: unchanged. Nothing contradicts a fact.

## Open questions

1. **Is the non-Killing part of $V$ zero-dimensional modulo flow, rotation and scaling?** That is, is every non-Killing
   solution of levels ≤ 4 rigid?
   - Both known ones have the same rank profile. Rung 2 of M132's ladder excludes non-Killing components whose image
     has codimension ≤ 2 in the symmetric constant space; rungs ≥ 3 are out of reach of F4.
   - A positive answer would make every closed vacuum third-order axis a coincidence of two conditions on finitely
     many orbits.
2. **The conic's two soft directions** (singular values $3.8\cdot10^{-7}$ and $3.2\cdot10^{-8}$, against ≥ $6\cdot10^{-5}$
   for the others). Are they tangent to a positive-dimensional set of level-≤3 solutions, along which only the level-4
   rows fail? The referee engine can test this by dropping the $e_{03},e_{12}$ rows.
3. **$(R4^{\rm per})$ without the symmetry, and through $Q=0$** (the brief's second target; M132 open question 4).
   Not attempted.

## What it answers

- **The brief's structural question:** "Is any known member part of a positive-dimensional family?" **No, exactly.**
  It is answered more strongly than asked: rigidity holds among all level-≤4 solutions, not only symmetric periodic
  ones. The rigidity of the conic now rests on two engines.
- **The search question:** "Is there another orbit?" **Not answered.** The search found nothing, and its own power test
  shows that it could not have found a conic-like solution. A "no" here needs an algebraic or homotopy method.
- **Certification (brief item 3):** answered correctly.
  - The local dimension is exactly certifiable at algebraic points.
  - Constancy of $\Xi_4$ is not certifiable by intervals.
  - A new numerical candidate first needs 40-100 digits and an algebraic identification.
- **Premise.**
  - The lane replaced shooting by Taylor conditions at Fix. That was sound, and it is what made the exact rank tests
    possible.
  - The brief's addition "exclude P\*" was wrong (Errors 3).
  - The lane is outside the round's aim (pressure theorem). Its subject is Q8, the truncated near-axis question. For
    fields, (N) is proved (`2f15dd88`).
  - So nothing follows for the equilibrium problem itself. For Q8, no closed elliptic vacuum axis at third order is
    known: both known non-Killing solutions are rigid, and the conic does not close.
- **M299.** Its vacuum slice agrees: on the rigid-ellipse stratum the vacuum P4 solutions are the Killing data and the
  conic.

## Tools and techniques

- **An exact local-dimension certificate at an algebraic solution.** The lane's recipe is:
  - the rank of the prolongation Jacobian over $\mathbb F_p$ at a degree-1 prime;
  - control of the Galois orbit (an irreducible defining polynomial, a simple root, every sign above it);
  - the symmetry vectors as the lower bound.

  It runs in minutes. My variant works in jet space directly from a hierarchy's rows: solve the determined rows for
  the series, then take the kernel of all rows, projected to the initial data. It needs no reduced flow and no first
  integral. So it applies wherever rows exist:
  - with pressure (p4lib / X162 rows);
  - at level 5 (X73's export);
  - in MHS hierarchies.

  It could certify, for example, the local dimensions of M277's Theorem F families (completeness in outline), or
  test X151's arc for rigidity.
- **Pitfall for numerical searches in this chart** (worth a line in `rules/` or `qslib/README.md`). Merit functions
  equilibrated by gradient norms give false end points near $Q(0)\to0$ and $W=0$, with scaled residuals of $10^{-13}$
  to $10^{-16}$ while $\xi_2=O(0.1)$. Report unscaled residuals.

## Important

1. **Commit the lane's files.** The lane's sync at 13:46 was denied; the last commit is e014f05 (13:07).
   - Untracked: result 2's decisive files, `code/conic_modp.py` and `conic_modp.txt`, and `code/killing_rank.py`.
   - Committed empty: `rigid_conic.txt`.
   - Modified, not committed: `code/rigid_modp.py` (Killing control), `rigid_modp.txt`, the final scan logs
     (`scanA_Af.*`, `scanA_Bf.jsonl`, `scanA_Bf2.txt`), result.md, NOTES.md.
   - The orchestrator should run `swarm/sw sync M300` with this review and `review/`. I reran the working-tree files:
     they reproduce.
2. **Do not merge the side observation** about the Killing point (Errors 1). The family is 9-dimensional, and there is
   no extra direction.
3. **Keep M277's wording** of (R4$^{\rm per}$). The brief's exclusion of P\* rests on a false premise (Errors 3).

## Next steps

1. No new lane is needed for this question now. A real "no" for $(R4_\sigma^{\rm per})$ needs global methods: rungs
   ≥ 3, homotopy on cluster with Bertini or HomotopyContinuation.jl (to be installed), or a census at primes where
   large-degree orbits have points. Each is costly, and its value for the project (Q8, a truncated question) is modest.
2. If a lane is spent here, use the certificate rather than searches:
   - test open question 2 (the soft directions; minutes);
   - certify the local dimensions of M277's Theorem F pressure families and of X151's arc. This is a short
     repository lane with the jet-space engine on p4lib rows.
3. Drop the lane's next step 6 (`killing_rank.py`).
