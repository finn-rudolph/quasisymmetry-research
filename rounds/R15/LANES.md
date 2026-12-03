Last updated 2026-12-02 21:33 by the orchestrator (swarm/ORCH/open_round.sh)

# Round 15: lanes

Last merge commit: `79a77b6425b31930bf7072b05281142b31986e87` (2026-12-02 21:33, "[ORCH] round 14 closed: graph merge of 16 reviews (M132, M128 + Job S, M127, M134, X64, X65, X67, X72, X73, M135, the si...").

Status: opened 2 Dec 21:33 after round 14's close. The round's aim (the user, 3 Dec): close (R5) [4033d044], the case of non-constant curvature at level 5; the jet route waits for CERT21F (then its referee and X69's generic-plane probe).

## Open items carried over

- CERT21F (31411073; JOBS.md NOTE row): the exact certificate of (ii-a)(b) [7be14893], CERT21D continued with M135's code;
  on CERTIFICATE OK tell the user first; then refcheck.py, a referee batched with the ILINE6 and UNIVPURE7 addenda,
  PROOF_B.md; the hazards in `swarm/M135/REVIEW.md` (top). Then the LU file (195 GB) can go (cluster_rm.sh).
- M132 PAUSED (2 h 07 left): resume when its census jobs are in (`swarm/ORCH/WORKING_MEM.md`); C41t half 1 (31361199)
  and C61 half 0 (31364222) finished in R14 without an OUT row: write each census's OUT row with both halves. When
  M132 ends: a referee addendum for its cluster results.
- From R14's referees: X69's generic-plane probe at D = 36-37 after CERT21F (`swarm/X69/REVIEW.md`); a small tooling
  lane for the certificate pipeline's hazards, after CERT21F (`swarm/M135/REVIEW.md`, Next steps 2, items 1-3; the
  wait policy is set per job at submission instead of porting dixon_wide.c: `HOWTO.md`, Cluster 3).

## Next lanes

At most three lines, each removed when its lane is launched or dropped (`rules/ORCH.md`, A lane's life).

- Agreed (the user, 3 Dec), brief writer running from 09:40: X77, X76's referee's question (bundle form, which components of
  Riem(g) = 0 force the fibre loop constant), Astra max effort, cores 4-7, 4 h. Behind: the exceptional tokamaks Q6
- Held: theory of the cokernel at infinity (assessment D5)

## Lanes

Next free IDs: M137 (Claude), X78 (Codex). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| M132 | Stellarator-symmetric (R4) at all constants and all W: first the brief writer's unrefereed non-Killing candidate mod 13 (char 0, why all orders vanish, reality, h_F), then the census at more primes and the all-constants decision | In the repository; Opus xhigh (Agent); cores 4-7, 3 GB; cluster (submitted at once); brief writer (Opus) | 2 Dec 12:37, 4 h | ENDED 3 Dec 08:08 (resumed about 07:58 by the user, ran 10 min, 194k tokens; before: 1 h 53 min, 509k tokens): census p = 13-61, every survivor an exact reduction of P* (CLAIM per prime); R2 [1] at both primes, the plain-F4 ladder ends at rung 2 (R3 about 20 TB); `swarm/M132/result.md`. Referee addendum for the cluster results (Opus xhigh, 40 min, 275k tokens; REVIEW.md verdicts 12-15): census per prime and R2 at two primes confirmed (CLAIM), independent survivor check, R2 inputs regenerated and checked against X64's r4_mod; three minor errors; C53t/C61t for a later referee. Earlier:  (R4) false as posed (exact, unrefereed): the p = 13 candidate is a real elliptic (h_F = -0.2805) non-Killing symmetric level-4 solution over Q(sqrt D), D = 42749544067441; its axis is a helix, its data blow up at s ~ 2.97 and the level-2 loop identity fails: no closed axis. All non-Killing helical-axis solutions at all constants: exactly 4 points (char 0, Singular-checked). Restated (R4_sigma^hel); census p = 13, 17, 29 and rung 1 consistent; `swarm/M132/result.md`. 509k tokens so far. Referee (Opus xhigh, 31 min, 380k tokens, on the finished parts; `swarm/M132/REVIEW.md`): the counterexample P* to (R4) as posed ACCEPTED (exact, an independent derivation from the definitions); the helical classification at all constants ACCEPTED (exact, also without the Q != 0 guard); R1 and the census checks pass (CLAIM per prime). New (the referee's, exact on two engines, unchecked): P* does not extend to level 5 (rank 5, augmented rank 6 at all four helical points), so it is a truncation artefact and says nothing about (N); (R5) is a valid weaker target. The lane's char-0 bases (`lane/runs/*.out`) force-added. Second referee (Opus xhigh, independent Frenet engine; REVIEW.md addendum): P* does not extend to level 5 ACCEPTED (exact); stronger, exact on two engines: every helical-axis germ with W != 0 and W - w(F,G) = O(4) is Killing, at all constants (the x^7 coefficient of the level-5 W-equation is 5760); so at levels <= 5 a solution is Killing iff its axis is helical, and (R5) is equivalent to 'every level-<=5 solution has a helical axis' |
| X76 | The user's question: does the quotient of the toroidal domain by the action of the symmetry field u make sense; its properties; what it says about the main questions and what to pursue (`swarm/X76/BRIEF.md`) | Independent (`~/Code/lanes/X76/`); the user's prompt with a short context and PROBLEM_STATEMENT.md, no known results, no brief writer (the user); Astra (gpt-6.2-astra) effort ultra; cores 12-15, 2 GB | 3 Dec 08:39, no time limit (the user; technical bound 720 h) | ENDED 3 Dec 08:56 by itself after 16 min (2.05M input tokens, 1.97M cached; 27.6k output): the quotient by u is a circle on each regular torus, an annulus on a shell, a disk with an elliptic axis; u Killing iff a Euclidean symmetry once its period is normalised; Landreman's two families fail even weak QS (unrefereed); `swarm/X76/lane/result.md`. Referee (Opus xhigh, 17 min, 255k tokens; `swarm/X76/REVIEW.md`): no errors; mostly known in substance (BKM circle action, graph facts on Killing iff symmetric, A_p); new: an axis dichotomy for a smooth (W) generator (curvature nonzero on the axis is automatic for (N)-pairs), identity (5) tying u's period to the profiles, Landreman's sheared and Issan's complex-phase families have no (W) generator C^1 to the axis; the lane's next step 2 was done by X25/X26. No new lane on the quotient |
| X75 | (R5) with nonconstant curvature: exclude the poles of k at level 5 at all constants (alternative 2, the generic Painleve balance, first; then 1 and 3), and no moving orbit in E_6 (secondary) (`swarm/X75/BRIEF.md`) | In the repository; Astra (gpt-6.2-astra) effort ultra (the user); cores 0-3, 3 GB; cluster; brief writer (Opus; first test: alternative 2 is the principal balance, M and L have poles of order 8 there, unrefereed) | 3 Dec 08:40, 4 h | ENDED 3 Dec 09:47 by itself after 66 min (32.7M input tokens, 32.3M cached; 103k output): (R5) holds for algebraic orbits at every choice of constants (all three pole types of k excluded, exact, internally checked); the principal balance excluded also for transcendental trajectories; a transcendental counterexample confined to orbit closures S of dimension 2-3 in E_6 with upper values of dimension <= 1 (CLAIM, unrefereed); `swarm/X75/result.md`. Referee running (cores 0-3) |
| M136 | Stellarator-symmetric (R5_sigma) at all constants and all W by elimination: M132's ladder with the level-5 W conditions, up to the top rung at two primes (`swarm/M136/BRIEF.md`; the census as given is answered at M132's primes, a corollary) | In the repository; Opus xhigh (Agent); cores 8-11, 3 GB; cluster; brief writer (Opus; changed the problem from a census to the ladder, the orchestrator agreed; first test: rung 1 [1] at both primes in 4.5 s, unrefereed) | 3 Dec 08:45, 4 h | RUNNING: started |
