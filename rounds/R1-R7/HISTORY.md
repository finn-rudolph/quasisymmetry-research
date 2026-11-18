Last updated 2026-11-18 10:16 by the orchestrator (Claude Opus 5.5)

**Archive.** This is `swarm/README.md` as it stood at the end of round 7 (moved here 18 Nov): the roster and the
round sections of rounds 1-7. Its protocol, shared facts and restart notes are superseded by `rules/` and
`INDEX.md`; do not follow them. Bulletin and cluster log of these rounds: `BULLETIN.md`, `JOBS.md` in this directory;
referee reports: `swarm/ORCH/referee_round2.md`, `swarm/ORCH/referee_round3.md`.

# Swarm: ten agents for and against an exact quasisymmetric equilibrium

Started 2026-11-12 on branch `swarm` (the union of branches `fable` and `codex`).
The problem, the equations and the acceptance tests are in `SEARCH_INSTRUCTIONS.md`. What was already tried is in
`reports/quasisymmetry.tex` and `reports/quasisymmetric_search.tex`. This file is the protocol every agent
follows. The whole swarm can be killed at any moment without warning (usage limit), so everything that
matters must be on disk and committed early and often.

**Current state (16 Nov 2026):** the readable account of the problem and of all results is `reports/guide.tex`;
the orchestrator's state, cluster jobs and next steps are in `swarm/ORCH/HANDOFF.md`.

## Roster

| ID | Lane | Aim |
|---|---|---|
| C1 | Zero-field axis, closed poloidal field lines | construct |
| C2 | Zero parallel current, $\mathbf B=g\nabla h$ (quasisymmetric for free) | construct |
| C3 | $\lvert\mathbf B\rvert$ constant along closed field lines (Schief / Gavrilov class) | construct |
| C4 | Symmetry field $\mathbf u$ first (non-Killing $\mathbf u$ in $\mathbb R^3$) | construct |
| C5 | Ansatz brute force (Lagrangian maps, superintegrable potentials, polynomial fields) | construct |
| C6 | Flat metric first (unknown metric in adapted coordinates, zero curvature imposed) | construct |
| C7 | Vacuum and force-free fields | construct |
| C8 | Non-analytic, glued and weak solutions (loopholes) | construct |
| P1 | Local rigidity by prolongation (Cartan–Kuranishi, exact arithmetic) | prove nonexistence |
| P2 | Global nonexistence (near-axis tower, integral identities, topology) | prove nonexistence |

Each agent has `swarm/<ID>/MISSION.md` (its brief) and keeps `swarm/<ID>/NOTES.md` (its memory).
P1 and P2 also act as referees for every `FOUND` and `CLAIM` line.

## Protocol

1. **Own directory only.** Write only inside `swarm/<ID>/`. Read anything in the repository. Do not edit
   `src/`, `reports/`, `refs/`, another agent's directory or `swarm/BULLETIN.md` (the orchestrator merges
   results into the report). Do not run `git add`, `commit`, `checkout`, `switch`, `stash`, `reset`, `push`
   or `pull`; use `swarm/sw` only. Do not install packages (it is blocked on this machine). Stay inside the
   repository. If a tool call is denied, do not retry it in another form; work around it or note it.
2. **`NOTES.md` is your memory.** Keep it current: a status line, what was done (result, evidence level,
   file), dead ends with the reason, and the next steps. A fresh agent must be able to continue from
   `MISSION.md` and `NOTES.md` alone. Update it before any long computation.
3. **Work in rounds.** A round is one concrete sub-goal, at most about 10 minutes. At the end of each round:
   update `NOTES.md`, then run

   ```
   swarm/sw sync <ID> <TAG> "<one line>"
   ```

   This appends your line to the bulletin, commits your directory, and prints what the other agents posted
   since your last read. Skim it, act on it only if it changes your work (a lemma that kills or helps your
   lane, a claim to check, a question you can answer), and start the next round. Sync at once after any
   notable result, positive or negative, and never go more than 10 minutes without a sync (the first run was cut off after 20 minutes).
4. **Bulletin lines are compact.** One line, at most 300 characters, self-contained: the statement, the
   evidence level (proved / symbolic / numerical to 1e-N / heuristic) and the file. Tags:
   `FOUND` (candidate passes every acceptance test), `CLAIM` (result not yet checked independently),
   `DEAD` (approach excluded, with the reason), `LEMMA` (proved statement others can use, hypotheses
   included), `ASK` (question to the others), `INFO` (plan, pivot, literature), `TOOL` (script others can reuse).
5. **Standards.** A `FOUND` needs all four conditions of `SEARCH_INSTRUCTIONS.md` (exact force balance,
   compact nested tori in $\mathbb R^3$, quasisymmetry with $\lvert\mathbf B\rvert$ varying on the surfaces,
   no Euclidean symmetry) and a script in your directory that reproduces the check: residuals at round-off
   on several surfaces, and either a symbolic identity or an `mpmath` check at 40 digits, because float64
   cannot tell an exact solution from one that is accurate to 1e-12. A `LEMMA` needs a complete written
   proof in your directory. Anything resting on numerics is a `CLAIM` and says so. Report failures as plainly
   as successes; a clean negative result is a result. If your construction meets the letter of the
   conditions but is degenerate (resonant, isodynamic on part of the domain, field-free regions, finite
   smoothness), say exactly which condition is strained.
6. **Running code.** `swarm/sw run <ID> script.py [args]` runs the project Python (`numpy`, `scipy`,
   `sympy`, `mpmath`, `jax`, `matplotlib`) with `src/` and your directory on the path, on your two cores,
   with a 3 GB memory cap and a 15 minute limit (`SW_TIMEOUT=3600 swarm/sw run ...` for longer, in the
   background). One heavy process at a time; the machine has 15 GB for ten agents. Save output as `.txt`
   or `.json` (`*.log` and `*.out` are git-ignored), nothing larger than 2 MB.
7. **Economy.** Your context is finite. Read references by line range (pointers are in
   `SEARCH_INSTRUCTIONS.md`), never whole files; keep script output short; do not print large arrays or
   long symbolic expressions.
8. **Pivot.** When your approach is dead, post `DEAD` with the reason, then move to the most promising
   untried variant in your lane, or to a new idea that is not on the roster (post it as `INFO`). Do not
   repeat another agent's lane without a new angle.
9. **Keep going.** Continue round after round. Return to the orchestrator only when (a) you have a verified
   `FOUND` or a complete proof, (b) your context is nearly used up, or (c) every variant is dead and you have
   no idea left. The final message is at most 12 lines: status, main results, files, suggested next steps.

## Shared facts

Notation as in `SEARCH_INSTRUCTIONS.md`: $\mathbf J=\nabla\times\mathbf B$, $B=\lvert\mathbf B\rvert$, and the
one-system form $\mathbf J=-\mathbf u-D(p)\mathbf B$, $\mathbf u=(C(p)\mathbf B+\nabla p\times\mathbf B)/B^2$.
Items marked (*) were derived by the orchestrator while writing the briefs and are not yet checked;
whoever uses one first verifies it and posts a `LEMMA` or a correction.

- $\mathbf u=-(\mathbf J+D\mathbf B)$, $\nabla\cdot\mathbf u=0$, $[\mathbf u,\mathbf B]=0$,
  $\mathbf B\times\mathbf u=\nabla p$, $\mathbf u\cdot\mathbf B=C$, $\mathbf u\cdot\nabla B=0$.
  Quasisymmetry of an equilibrium is the statement $(\mathbf J+D(p)\mathbf B)\cdot\nabla B=0$ for some $D$.
- (*) With $S$ the symmetric part of $\nabla\mathbf u$: $L_{\mathbf u}\mathbf B^\flat=(C'-D)\,dp$, so
  $S\mathbf B=\tfrac12(C'-D)\nabla p$.
- (*) If the orbits of $\mathbf u$ are closed with period $T(p)$, then $D=(CT)'/T$. For
  $\mathbf u=k(p)\boldsymbol\xi$ with $\boldsymbol\xi$ Killing this holds and $S\ne0$ unless $k'=0$, so
  "Killing" must be read up to a flux-function factor. With the flux label $\psi$ chosen so that the
  period is constant, $S\mathbf B=0$: the strain has eigenvalues $(\sigma,-\sigma,0)$ with $\mathbf B$ in
  its kernel, and the solution is Euclidean-symmetric iff $\sigma\equiv0$.
- (*) Adapted coordinates $(p,s,t)$ with $\mathbf u=\partial_s$, $\mathbf B=\partial_t$ have unit Jacobian,
  and the metric is $g_{tt}=B^2(p,t)$, $g_{st}=C(p)$, $g_{pt}=(C'-D)s+W(p,t)$ with $\partial_tW=\partial_pB^2+1$
  (signs depend on orientation), while $g_{ss},g_{ps},g_{pp}$ are free up to $\det g=1$. The whole problem
  is: such a metric that is flat and depends on $s$ beyond the relabelling effect. See `swarm/C6/MISSION.md`.
- An equilibrium with $\mathbf J\cdot\mathbf B\equiv0$ and $\nabla p\ne0$ satisfies the two-term form with
  $C=D=0$ automatically ($\mathbf u=-\mathbf J$).
- Resonant case: if all field lines are closed, $B=B(\psi,M\vartheta_B-N\varphi_B)$ with $\iota=N/M$ means
  $\mathbf B\cdot\nabla B=0$; the two-term form does not apply ($C$ is infinite).
- Known obstructions assume a regular axis ($\mathbf B\ne0$ there) or formal power series near a symmetric
  solution. They say nothing about a zero-field axis, a toroidal shell, closed-line resonance, or solutions
  that are smooth but not analytic.
- Diagnostics: `from qsdiag import make_diag, force_residual, qs_surface_metrics`;
  `d = make_diag(Bfun, psifun)(points)` with JAX functions of Cartesian `x`, points of shape `[N,3]` on one
  flux surface. Templates: `src/test_landreman_qs.py`, `src/test_nfp_families_qs.py`,
  `src/test_vacuum_closed_line_qs.py`. Euclidean symmetry test: `System.killing_defect` in `src/pjets.py`.

## Restarting the swarm (for the orchestrating session)

For the current state and rules see `swarm/ORCH/HANDOFF.md`; this section is the original 13 Nov text. Status 2026-11-13: the user decided that agents which come to an end are not restarted, and that the
zero-parallel-current step left open by C2 and C6 is not pursued. C1, C2, C3, C4, C6, C7 and C8 have
finished; their final summaries are at the top (C6: the end) of their `NOTES.md`. The rest of this section
applies only if the user asks for a restart.

State lives in git on branch `swarm`: the bulletin, and per agent `MISSION.md`, `NOTES.md` and scripts.
`swarm/sw status` shows the last line and commit count of each agent. To restart an agent, launch a
general-purpose agent with:

> You are agent `<ID>` of the research swarm in this repository (branch `swarm`). Read
> `SEARCH_INSTRUCTIONS.md`, `swarm/README.md` (binding protocol), `swarm/<ID>/MISSION.md` and, if present,
> `swarm/<ID>/NOTES.md` (your earlier progress: continue from it, do not redo it); skim
> `reports/quasisymmetry.tex`, `reports/quasisymmetric_search.tex` and the last 60 lines of
> `swarm/BULLETIN.md`. Then work in rounds as the protocol says.

At the end the orchestrator merges the `FOUND`, `LEMMA` and `DEAD` lines into `reports/quasisymmetry.tex`.

## Round 2: leads 1 to 5 (from 2026-11-13, 23:30)

After both searches ended (see `reports/quasisymmetry.tex`, Section "Leads from the two searches together",
`sec:leads2`), the user asked for one agent per lead, numbered as in the orchestrator's list of 13 Nov:

| ID | Lead | Aim |
|---|---|---|
| L1 | Make the optimised vacuum fields (precise QA/QH) exact far from symmetry, or measure the floor | construct / measure |
| L2 | Closed field lines around a regular axis, weakest (triple-product) definition | construct |
| L3 | Local rigidity at every symmetric seed (A09's factorisation as an identity) | prove |
| L4 | A vacuum theorem from the surface-free test | prove |
| L5 | The chart $(p,\,B^2,\,\lvert\nabla p\rvert^2)$, aimed at the open class $\det O_2=0$ | construct or prove |

Everything above applies, with these changes:
- Directories `swarm/L1` to `swarm/L5`; `swarm/sw` accepts the IDs `L1`..`L5`. `run` gives each lane four cores
  (L1: 0-3, L2: 4-7, L3: 8-11, L4: 12-15, L5: 16-19, four threads); `SW_VENV=desc` runs `.venv-desc`, which has
  DESC. Five lanes share 15 GB: keep the default 3 GB, use `SW_MEM_GB=5` or `6` only for one run at a time.
- `swarm/ORCH/lead1/` holds a script from an earlier, ended session on lead 1. Read it, do not edit it; L1
  copies what it needs into `swarm/L1/`.
- The round-1 agents (C1-C8, P1, P2) are finished; their directories are read-only references.
- Standing user decisions: the zero-parallel-current class ($\mathbf J\cdot\mathbf B=0$) is not pursued; agents
  that come to an end are not restarted.

## Round 3: open items of round 2 and the two leads not yet taken up (from 2026-11-14)

The user asked to continue with four agents and to work on the remaining leads as well. Seven lanes, at most
four running at a time; a queued lane starts when a running one ends. "Open item" refers to
`reports/quasisymmetry.tex`, Section "What is open after round 2"; "lead" to Section `sec:leads2`.

| ID | Topic | Aim | Start |
|---|---|---|---|
| M1 | Vacuum, class (b) near a regular closed axis: rank $M_6$ expanded in near-axis data (open item 1) | prove | now (ended) |
| M2 | The chart at X-degree 8 and 9, exact extension step, the third-order hidden condition (open item 4) | construct or prove | now (ended) |
| M3 | The near-axis obstruction as a quadratic form in the non-circularity (lead 3, not yet taken up) | compute, prove | now (ended) |
| M4 | An integral identity on a flux torus (lead 4, not yet taken up) | prove (speculative) | now (ended) |
| M5 | Near precise QA/QH: weaker anchor, QH with more lines (open item 3; continues L1) | construct / measure | after M1 (cores 0-3), ended |
| M6 | Theorem B without conditions (G1-G3, Corollary B2 on all of Omega) (open item 2; continues L3) | prove | after M4 (cores 12-15), ended |
| M7 | Closed lines: a smooth order-by-order solver; the shell with other seeds (open item 5; continues L2) | construct / prove | after M3 (cores 8-11), ended |

Everything above applies, with these changes:
- Directories `swarm/M1` to `swarm/M7`; `swarm/sw` accepts the IDs `M1`..`M7`. `run` gives each lane four cores
  (M1: 0-3, M2: 4-7, M3: 8-11, M4: 12-15; a queued lane gets the block of the lane it replaces, the orchestrator
  sets it); `SW_VENV=desc` runs `.venv-desc` (DESC). Four lanes share 15 GB: keep the default 3 GB, use
  `SW_MEM_GB=5` or `6` only for one run at a time.
- Round-1 and round-2 directories (C1-C8, P1, P2, L1-L5, ORCH) are read-only references: import from them by path
  or copy into your own directory. `swarm/ORCH/referee_round2.md` says which round-2 statements were accepted and
  with which gaps; build on accepted statements, not on claims.
- Standing user decisions: the zero-parallel-current class ($\mathbf J\cdot\mathbf B=0$) is not pursued; agents
  that come to an end are not restarted.

## Round 3, continued: rolling launches (from 2026-11-14, afternoon)

The user asked to keep agents working on the open problems, with at most five running at a time: whenever a
lane ends, the orchestrator starts a new one on the most promising open problem (refereed results first, see
`swarm/ORCH/referee_round3.md`). New lanes continue the numbering M8, M9, ...; the same rules as above apply. With
five lanes running, every core block 0-3 .. 16-19 is in use; the orchestrator's short runs share 16-17.

| ID | Topic | Aim | Start |
|---|---|---|---|
| M8 | Extract P1's hidden condition O_2 (class (b)): det O_2 per Fourier mode at symmetric backgrounds, its factors, and the direction of ker O_2 (M4's route via C6's Lemma 2) | prove | now (cores 4-7), ended |
| M9 | Class (b) in the chart: are M2's non-symmetric jets in R or in Z? Then jets constrained to Z and extended past X-degree 11 | construct or prove | now (cores 12-15), ended |
| M10 | Near-axis expansion about a closed axis: zeros of o at fourth order with bounded data, a fifth-order seed, the vacuum case (what survives of vacuum class (b) by M1) | compute, prove | now (cores 16-19), ended |
| M11 | Theorem B completed: (A3) as an identity, local regularity at grad P = 0, weak G1 (continues M6) | prove | after M10 (cores 16-19), ended |
| M12 | Class (c), all lines closed with C or D varying: the structural rank bound of P1 R24 ("Theorem C") | prove | after M7 (cores 8-11), ended |
| M13 | The QA / QH floor against the radius: Garren-Boozer scaling rho_max^k or a basin feature (continues M5) | measure | after M5 (cores 0-3), ended |
| M14 | C4's Conjecture T: strong quasisymmetry with twist, curvature and div n all non-zero is Killing (without force balance); by M8, class (b) is this system plus force balance | prove | after M8 (cores 4-7), ended |
| M15 | Class (b) at chart stage 11: global search of the 6-8-dim family pi_6(Z_10) for stage-11 solutions, exact (mod p) forcing and obstruction (continues M2, M9) | prove / construct | after M9 (cores 12-15), ended |
| M16 | Vacuum class (b): formal jets of weakly QS vacuum fields away from symmetry with M2's exact elimination and homotopy (where do they end?), then the near-axis tower about a genuinely 3D closed axis (M10 Sec. 5) | construct or prove | after M11 (cores 16-19), ended |
| M17 | Closed lines (W): the local decision at Taylor degree ~63 in exact or 60-digit arithmetic, and M7's M = 12 periodic runs (continues M7) | prove / compute | queued (goes to the first Codex lane, see below) |

## Round 3, continued: fewer Claude lanes, Codex lanes (from 2026-11-14, evening)

The user asked to bring the number of concurrently running Claude lanes down to three over time: running lanes
are not stopped, but a Claude lane that ends is replaced only while fewer than three Claude lanes run. Freed core
blocks go to Codex lanes X1, X2, ... (total of Claude and Codex lanes at most five, for cores and RAM). A Codex
lane is the same as any other lane: brief in `swarm/X<n>/MISSION.md`, `NOTES.md`, `swarm/sw` with its own ID,
same protocol and standards, refereed by the orchestrator in `swarm/ORCH/referee_round3.md`. Its commits carry a
Codex co-author line. The orchestrator runs it with `swarm/ORCH/codex_lane.sh <ID> <cores>`, which starts a
`codex exec` session (workspace-write sandbox, `.git` writable for `swarm/sw`, reasoning effort xhigh) and resumes it
until `swarm/X<n>/result.md` exists; `touch swarm/.state/X<n>.stop` pauses it after the current turn.

| ID | Topic | Aim | Start |
|---|---|---|---|
| X1 | Closed lines (W) around a regular axis, B0 varying: M7's local decision at Taylor degree ~63 in exact / 60-digit arithmetic (was queued as M17); M7's M = 12 runs ended undecided (still falling) | prove / compute | after M12 (cores 8-11), ended |
| X2 | Theorem C, general form (class (c), C and D per line): M12's Lemma D3 (third block, 6 elements extend two levels at solution jets), by the zeta-computation one level further | prove | after M14 (cores 4-7), ended |
| X3 | Vacuum class (b) at stage 10: turn M16's count (28 conditions on a 23-dim quotient) into a proof, or find the coincidence stratum (deflated high-precision search) | prove / construct | after M16 (cores 16-19), ended |
| X4 | Force balance on M14's translation-invariant strong-QS family (Riccati branch) and on its symmetry-breaking drift deformations | construct / prove | after X2 (cores 4-7), ended |
| X5 | Class (b) MHS at chart stage 11 (continues M15): exact-Hessian valley following; zero, positive infimum, or degeneration | decide | after M15 (cores 12-15), ended |
| X6 | Theorem B: close M11's gaps (curve-independence of the limit image at grad P = 0 and sigma = 0; codimension of G1's deep events) | prove | after X3 (cores 16-19), ended |
| X7 | The locus S_b = {B Euclidean-symmetric, u not Killing} of class (b) (found by X4/X5): classify it (MHS, vacuum, force-free), locate it in the jet spaces, test whether old searches drifted to it, then search with it deflated | classify / search | after X5 (cores 12-15), ended |
| X8 | Vacuum near-axis expansion about a genuinely 3D closed axis (M10 Sec. 5, never run): third-order solutions, the resolved fourth-order floor versus nf and axis amplitude | compute | after X6 (cores 16-19), ended |
| X9 | Writing lane: draft the round-3 section of reports/quasisymmetry.tex from swarm/ORCH/referee_round3.md (the orchestrator reviews and merges) | write | after M13 (cores 0-3), ended |
| X10 | The rank-one stratum dF ^ dG = 0 (where X7 showed every magnetically symmetric class-(b) field lies) cannot carry nested QS tori around a regular axis: prove or refute | prove | after X7 (cores 12-15), ended |
| X11 | MHS class (b) at chart stage 11 on the rank-two stratum (after X10): exact-Hessian Newton with guards for rank two and distance to symmetry; zero, positive minimum, or boundary | decide | after X4 (cores 4-7), ended |
| X12 | Vacuum class (b) at stage 10 on the rank-two stratum (after X10): exact second derivatives, guards, from X3's certified stage-9 point and new starts | decide | after X9 (cores 0-3), ended |
| M17 | Second referee (Claude): independent line-by-line audit of the round-3 results stated as proved (Theorem C, X10, X7, X4 Lemma R, Lemma F, X6, X3's certificate) | audit | 14 Nov evening (cores 12-13), ended |
| M18 | Vacuum stage 10 on the rank-two stratum, exact/structural route (Claude; X12 does the numerics): stellarator-symmetric jet reduction, normal form + exact elimination | prove | 14 Nov evening (cores 14-15), ended |
| M19 | MHS class (b): genuine integrability conditions in closed form (MHS analogue of M18's Delta(u.grad F) lemma), then stage 11 on the rank-two stratum (Claude) | prove | 14 Nov late evening (cores 12-13), ended |
| X13 | Vacuum stage 10 on the rank-two stratum by exact elimination (M18's 28 cubic conditions on a gauge normal form; Singular / msolve over F_p and Q) | decide | 15 Nov early (cores 0-7), ended |
| X14 | Closed lines (W): the planar S5 decision near Taylor degree 30 (continues X1) | decide | 15 Nov early (cores 8-11), ended |

## Round 3, continued: Fable and GPT-6-Astra lanes on vacuum class (b) on U (from 2026-11-15)

All earlier lanes have ended. On the user's request four lanes attack one question from four sides: does a
non-symmetric vacuum class-(b) germ exist at a point of the rank-two stratum U (first open step: stage 10)? Shared
background for them: `swarm/ORCH/vacuum_U_background.md`. Two Claude lanes run on Fable at maximum effort; two Codex
lanes run on `gpt-6-astra` at reasoning effort `ultra` (`CODEX_MODEL=gpt-6-astra CODEX_EFFORT=ultra
swarm/ORCH/codex_lane.sh ...`); ultra may delegate subtasks inside the lane, and those sub-agents follow the lane's
rules. Same protocol and standards as above.

| ID | Topic | Aim | Start |
|---|---|---|---|
| M20 | The intrinsic frame (F, G, chi): u = d/dchi, flat metrics with three fixed entries; formal integrability (Cartan-Kaehler / prolongation): rigidity, existence, or a precise reduction (Claude, Fable) | prove | 15 Nov (cores 16-19), paused ~10:05, resumed ~11:50, ended: normal forms, flow form, closed-form compatibility; no decision |
| M21 | An identity among the 28 stage-10 conditions [Delta(u.grad F)]_6 on Z_9 cap U (second-generation transfer, strain form, weights, real positivity) (Claude, Fable) | prove | 15 Nov (cores 12-15), paused ~10:05, resumed ~11:50, ended: strain form, C2, finite type, Lemma F; stage 10 undecided (core at levels 3-5) |
| X15 | Near the symmetric locus: linearised non-symmetric modes and Lyapunov-Schmidt at Sym cap U; local rigidity or a branch (Codex, gpt-6-astra ultra) | prove / construct | 15 Nov (cores 0-5), ended: rigidity near regular symmetric points |
| X16 | Solutions invariant under non-isometric groups (isometry + chi-scaling, homotheties): reduced systems in 2 variables or ODEs; exact non-symmetric germs on U or obstructions (Codex, gpt-6-astra ultra) | construct / prove | 15 Nov (cores 6-11), ended: restricted exclusions, no candidate |
| X17 | Rigidity near EVERY symmetric point of U: the exceptional symmetric data where X15's rank criterion (R_L) fails for all L; empty (theorem) or a nonlinear analysis there (Codex, gpt-6-astra ultra) | prove / construct | 15 Nov, after X15 (cores 0-5), ended: Exc non-empty; rigidity at the translation exceptions; rotational exception open |
| X18 | MHS class (b): X15's near-symmetry rigidity with pressure (symmetric MHS locus on U, the family N_L, exact rank criterion at axisymmetric / helical MHS seeds) (Codex, gpt-6-astra ultra) | prove | 15 Nov, after X16 (cores 6-11), ended: rigidity near regular symmetric MHS points |
| X19 | Nonlinear rigidity or a branch at X17's axisymmetric exceptional family (chi = phi + asinh(z/R): three all-order modes, second-order obstruction, higher contact open); classify exceptional axisymmetric profiles (Codex, gpt-6-astra ultra) | prove / construct | 15 Nov, after X17 (cores 0-5), ended: k^2=1/11 exception rigid; k^2=1 open in two directions |
| X20 | MHS class (b): exceptional symmetric equilibria where X18's criterion fails (linearised all-order non-symmetric modes at symmetric equilibria with pressure), axisymmetric first; nonlinear analysis there (Codex, gpt-6-astra ultra) | prove / construct | 15 Nov, after X18 (cores 6-11), ended: pressure exceptions exist; second-order obstruction, higher contact open |
| X21 | Second referee of round 4: independent line-by-line audit of X15-X20's proofs (and X16 Thms 5, 9) with an independent re-assembly of the key exact ranks (Codex, gpt-6-astra ultra) | audit | 15 Nov, after X19 (cores 0-5), ended: no errors in proofs; ranks reproduced; report wording fixed |
| X22 | The remaining axisymmetric exceptions: higher-contact branches at the vacuum k^2 = 1 seed (log, P2 directions) and at X20's pressure seeds (Codex, gpt-6-astra ultra) | prove / construct | 15 Nov, after X20 (cores 6-11), ended: k^2=1 log/P2 closed, formal families rigid; Gaussian pressure seed rigid; hyperboloidal pressure seed open |
| X23 | Classify the exceptional symmetric data (V(B) with a non-Killing field), axisymmetric first, vacuum and with pressure, via X17's finite-type reduction (Codex, gpt-6-astra ultra) | classify / prove | 15 Nov, after X21 (cores 0-5), ended: separable and multipole axisymmetric vacuum profiles non-exceptional; separated pressure modes = X20 family |
| X24 | MHS class (b) on U far from symmetry: M21's strain form of the conditions carried to pressure, transfer and finite type, the finite nonlinear core of stage 11 (Codex, gpt-6-astra ultra) | prove / decide | 15 Nov, after X22 (cores 6-11), ended: MHS strain form, finite type on an open patch, 29-parameter core saved (undecided) |
| X25 | Exceptional AXISYMMETRIC equilibria with nested flux tori: do they exist? Plus the global corollary (analytic QS equilibria jet-close to a regular axisymmetric one are axisymmetric) (Codex, gpt-6-astra ultra) | prove / classify | 15 Nov, after X23 (cores 0-5), ended: Solov'ev tokamak family rigid (global modes, all c; jet neighbourhood at c=2); global corollary |
| X26 | Every tokamak-like equilibrium: genericity of X18-regular points (near-axis / profile data), the exceptional-everywhere equilibria, and the clean global no-nearby-QS theorem (Codex, gpt-6-astra ultra) | prove / classify | 15 Nov, after X25 (cores 0-5), ended: generic tokamak-like equilibria rigid (open dense; exceptions inside E113 = 0) |
| X27 | Stellarator-symmetric fields: invariant jets on symmetry lines (vacuum stage 11, MHS stage 12) exactly, then M18's three degenerate cases; aim: no stellarator-symmetric QS field with nested tori, or the surviving case (Codex, gpt-6-astra ultra) | prove / decide | 15 Nov (cores 0-5), ended: one slice excluded mod p; local Arb exclusion; F-constant case excluded; zero-strain-on-line case open |
| X28 | Near-axis expansion, structurally: M10's fourth-order obstruction in closed form (nearly circular axes), and the third-order (Garren-Boozer) solvability conditions about a genuinely 3D axis (Codex, gpt-6-astra ultra) | prove / decide | 15 Nov (cores 6-11), ended: explicit axis hierarchy; eta = -1 near-circular exclusions (generic case unit ideal, see referee) |
| X29 | Stellarator-symmetric vacuum stage 11 over ALL second jets: random-slice sweep (incl. the a = 0, umbilic, zero-strain strata), then parametric elimination over (a, h, k, r, t) (Codex, gpt-6-astra ultra) | decide | 15 Nov, after X27 (cores 0-5), STOPPED 16:32 by the Codex usage limit: one second jet excluded over Q; restarted 19:46, ended 21:22: a = 0 line and 7 slices unit mod 2 primes, umbilic only at W = -2; parameter models built, unsolved (cluster package) |
| X30 | Nearly circular axes, all eta: Q certificate for X28's eta = -1 system (unit ideal mod p, msolve over Q empty), then eta symbolic, other modes, asymmetric bases, resonant branches (Codex, gpt-6-astra ultra) | prove | 15 Nov, after X28 (cores 6-11), STOPPED 16:32 by the Codex usage limit: eta = +-1 mode-2 theorem proved over Q; restarted 19:46, ended 20:59: pure torsion modes 2-4 and all mode-2 divisors (D1-D3, Z, E) excluded over Q for every eta; generic all-eta set open |
| M22 | Stellarator-symmetric vacuum QS: zero strain along the symmetry lines (what X29's pointwise sweep leaves): propagate S_u = 0 from the line (then Lemma C of X27 closes the case), or the surviving structure; the dG = 0 case without the Morse hypothesis (Claude, Fable) | prove | 15 Nov evening (cores 12-15), ended ~22:20: inductive step proved; base case B(9) and dG = 0 case R(9) exact on samples, parametric runs on the cluster |
| M23 | Near-axis about a genuinely 3D closed axis: a global (Fredholm / sign / closure) argument for X28's Theorem A axis conditions; secondary: an integral identity on flux tori from the strain form (Claude, Fable) | prove | 15 Nov evening (cores 16-19), ended 21:30: vacuum 3rd order = flow on 7 numbers; closed axes pass 3rd order with pressure (zero-quadrupole class), 4th iff F4 = D4 = 0, 5th fails (numerics); no sign argument |
| X31 | Near-axis about 3D closed axes after M23: independent cross-check of M23's closed third-order examples (P2/X8 code), the vacuum third-order solution set on closed axes, other third-order MHS families, fifth order on the class (Codex, gpt-6-astra ultra) | verify / decide | 15 Nov, after X30 (cores 6-11), ended 22:11: M23's closed axes certified; both explicit families fail fifth order (Q / certified); vacuum question open |
| X32 | Stellarator-symmetric equilibria WITH PRESSURE: invariant MHS jets on symmetry lines to stage 12 (MHS analogue of X29), slices, strata, parametric lines on the cluster, a Q certificate (Codex, gpt-6-astra ultra) | decide | 15 Nov, after X31 (cores 6-11), ended 23:25: zero-strain jets have symmetric continuations; exact reductions; stage 12 undecided locally, jobs on the cluster |
| X33 | Equilibria with pressure far from symmetry: decide X24's 29-parameter stage-10 core at a generic second jet (export with guards, structure, dimension probes, cluster jobs) (Codex, gpt-6-astra ultra) | decide | 15 Nov, after X29 (cores 0-5), ended 23:59: exact rank stratification (L != 0: 24/26; L = 0: 23/27), two slices unit mod 2 primes; full stage 10 on the cluster |
| M24 | Close the stellarator-symmetric vacuum case after M22 / X29: the theorem (P) + (B) + (R) => symmetric with all hypotheses, a structural proof of (R) for all stages, (B) for all real zero-strain second jets with the cluster, pressure analogue of M22's Lemma 1 (Claude, Fable) | prove | 15 Nov late (cores 16-19), ended ~00:40: Theorems 1, 2 ((P)+(B)[+(R*)] => no stellarator-symmetric vacuum QS field with nested tori); (R*) one stage-9 statement; pressure Lemma 1G |
| X34 | Characteristic-zero certificates for small modular unit ideals: X33's two slices, X30's eta = +-1 modes 3/4, X29's slices and a = 0 line, X27's slice (Codex, gpt-6-astra ultra) | certify | 16 Nov, after X33 (cores 0-5), ended 00:27: X30's eta = +-1 modes 3/4 over Q; M22 B(9) cubic sub-slice over Q; other lifts on the cluster |
| M25 | The stellarator-symmetric vacuum problem as an overdetermined ODE system on the symmetry line (M24's Lemma S'): derive it, decide it by differential elimination, replacing (P), (B), (R*) by one statement on the line (Claude, Fable) | prove | 16 Nov early (cores 16-19), ended ~03:55: line ODE system derived and validated; Theorem L ((P_G)+(U)+(S) => Killing); all branches unit on slices mod p; parametric jobs on the cluster |
| X35 | Q certificate for X30's generic all-eta mode-2 system (unit mod 32003 and 65521 on the cluster): resultant chains / Bezout lift / dual certificate; then the all-eta mode-2 theorem (Codex, gpt-6-astra ultra) | certify | 16 Nov early (cores 6-11), ended 02:40: exact toric reduction (degrees 24 -> 18); Q lifts on the cluster |
| X36 | Stellarator symmetry with pressure along the line: the analogues of (B) and (R*) on X32's invariant MHS model, and the pressure version of M24's Theorems 1-2 (Codex, gpt-6-astra ultra) | decide / prove | 16 Nov early (cores 0-5), ended 03:19: B_p false through stage 8 (exact); vacuum-form R*_p false (stage 14), weaker G = 0 target; conditional pressure theorem (axisymmetry); jobs on the cluster |

## Round 5: three Claude lanes (from 2026-11-16)

The user dropped the three-lane cap for Claude lanes (16 Nov) and asked for these three, Fable, maximum effort. The
orchestrator stays on the workstation; state summary in `swarm/ORCH/HANDOFF.md`.

| ID | Topic | Aim | Start |
|---|---|---|---|
| M26 | The stellarator-symmetric vacuum theorem written out in full (self-contained LaTeX, dependency graph, every proof complete or its gap stated) and audited with independent code (Claude, Fable) | write / audit | 16 Nov (cores 0-3), ended 16 Nov ~11:50: `swarm/M26/stellarator_vacuum.tex` (34 pp); Theorems A, B accepted as implications; correction: (S0) needed for Theorem B |
| M27 | The finite statements (P_G), (U), (S), (R*) of the stellarator-symmetric vacuum case by structure, using M25's line ODE system (Claude, Fable) | prove | 16 Nov (cores 4-11), ended ~15:47: Lemma F + Theorem A: the elliptic-axis case needs only ONE pointwise statement (AX) at the axis crossing; (AX) partly mod p, rest on the cluster |
| M28 | A new route for the general case far from symmetry (restriction to a curve, global identities on flux tori, exterior differential systems, special strata); long shot (Claude, Fable) | prove / construct | 16 Nov (cores 12-15), ended ~15:00: Newton form; Theorem Q (orbits on parallel planes / concentric spheres => axisymmetric); Theorem K2 (orbits of trigonometric degree <= 2 => axisymmetric); general case open |

## Round 6: a human-readable guide (from 2026-11-16, evening)

The owner asked for a clean, human-readable account of the problem and of the results, written for a reader strong in
analysis, PDE and algebraic geometry who has read `refs/stellarators.tex`, with precise references wherever details
are left out. One writer and one test reader who knows only what that reader knows (Fable, maximum effort).

| ID | Topic | Aim | Start |
|---|---|---|---|
| M29 | The guide: problem, landscape, the stellarator-symmetric vacuum theorem as an argument, jets and the finite statements, open questions (`swarm/M29/guide.tex`) | write | 16 Nov (cores 0-3); draft 1 (Fable), drafts 2-3 (Opus, after the Fable limit); FINAL 16 Nov ~21:15: 31 pp, copied to `reports/guide.tex` |
| M30 | Test reader: reads only the draft, `refs/` and `SEARCH_INSTRUCTIONS.md`; writes a question list, then reviews each draft | review | 16 Nov (cores 4-5); `questions.md`, `review_1.md` (Fable), `review_2.md` (fresh Opus reader); ended |

## Round 7: structural lanes on the finite statements (from 2026-11-17)

The cluster is in maintenance on 17 Nov (00:00-21:00 US Eastern); the (AX) Groebner runs start after it. The user chose
four structural lanes (Fable, maximum effort) from the handoff's list. The ID M33 is skipped (it names an M21 export used
by K1).

| ID | Topic | Aim | Start |
|---|---|---|---|
| M31 | (AX) exactly over Q: part (ii-b) with (h, g) symbolic; homotopy-continuation map of the components of (i), (ii-a); exact results on open sets / lines; better cluster formulations | prove / compute | 17 Nov (cores 0-5), ended ~11:00: (AX)(ii-b) exact over Q off the line 16h+g = 0 (certificates, two checkers); (i), (ii-a) mod p on slices; msolve defect (leading coefficient >= 2^31); cluster LD, H9 queued; refereed (`swarm/ORCH/referee_round3.md`) |
| M32 | Why the strain vanishes where the axis crosses the symmetry line: (AX) parts (i), (ii-a) by structure (near-axis translation, hidden normal form / contracting action, reality) | prove | 17 Nov (cores 6-9), ended ~09:55: axis lemma, near-axis dictionary, mechanism (TR_9) of (AX)(i), Theorem G (general vacuum case <= one pointwise statement (AXG'_L) at axis points); refereed (`swarm/ORCH/referee_round3.md`) |
| M34 | Lemma F at a crossing with W = 0 (degenerate axis): one pointwise statement (AX0) in place of the five of Theorem B | prove | 17 Nov (cores 10-12), ended ~10:40: Lemma F0 (simple zero of W on the line at the crossing), F0^(M) for M = 2..5; Theorems A0 / A0^(M): one pointwise statement (AX0_M) instead of five; (AX0) decided at stage 9 on slices mod p; refereed (`swarm/ORCH/referee_round3.md`) |
| M35 | The line system with pressure and its Lemma F: one pointwise statement (AX_p) for the pressure case | prove | 17 Nov (cores 13-15); paused ~10:20 for cluster jobs, resumed 18 Nov 07:25, ended 18 Nov ~08:40: Lemma F_p and Theorem A_p (pressure case rests on one pointwise statement (AX_p)); (AX_p) needs stage 10 for (ii-b), 11 for (i), (ii-a); CLAIM mod p on slices and lines (`swarm/M35/result.md`); review: `swarm/M35/REVIEW.md` |
| M36 | The general vacuum case at an axis point as a question about the components of one variety: is every component of M32's stage-9 axis-type variety (5 parameters + 9 unknowns) inside the symmetric-type locus? Witness sets by slicing the total space | AG / compute | 17 Nov (cores 6-9), ended ~13:05: (AXG'_9) FALSE (computer-assisted: two real stage-9 jets with strain off the symmetric type, one elliptic); new real 3-fold Y'; none of 186 sampled real points extends to stage 10; refereed (`swarm/ORCH/referee_round3.md`) |
| M37 | (AXG'_L), the pointwise statement of Theorem G, by structure: invariance of the exceptional second jets under the motion along an axis (generalised (TR)), local statement near the invariant jets, the axis to higher order, reality | prove | 17 Nov (cores 10-12), ended ~13:15: Lemma H (second jet at an axis point as a point of the hyperbolic plane, strain = half its velocity), Lemma C, Prop T / F, Theorem G*; numerical: Y' fails the tangency test at 44 real jets; exact stage-10 slices TS10e/h on the cluster; refereed (`swarm/ORCH/referee_round3.md`) |
| M38 | A real search for stage-10 jets with strain at GENERIC points of U (guide Question 5, the general case far from symmetry), with M36's coefficient-space engine and Krawczyk certification; near-miss map; push anything found to stages 11, 12 | search / certify | 17 Nov (cores 6-9; user's choice), ended ~15:35: no real stage-10 jet with strain at a point of U in ~900 walled multistart runs + 257 on the umbilic stratum (numerical; an isolated zero would be missed: planted isolated zero 0/86); M18's stellarator-symmetric stage-10 jets found with no symmetry imposed (control); near misses next to W0 = 0 positive in mixed precision; cluster MS10a/u/w running or queued (MS10b replaced by a calibration job); refereed (engine accepted; "positive minimum" not shown); short follow-up running (corrections, coverage script, calibration job) |
