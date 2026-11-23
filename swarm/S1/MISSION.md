Last updated 2026-11-23 09:25 by the orchestrator (Claude Opus 5.5)

# S1: is there physics behind the structure of the (AX) systems?

You are lane S1 (Claude Opus, effort xhigh). Rules: `rules/COMMON.md`, `rules/LANE.md`, with the special rules below,
which override them where they differ.

Cores 12-15 (`swarm/.state/S1.cores`), 3 GB per process; `SW_MEM_GB` up to 6 for one run at a time. Kind: **exploration
lane**: no required result; `result.md` records what you tried, observed and suggest, with evidence words. **Time
budget: 150 minutes, until 11:55** (`rules/LANE.md` item 7): at the budget, or when the orchestrator sends you a
checkpoint request, finish the current step, start no new long run, write `result.md` with "Next steps", commit and
stop. The orchestrator then decides what follows.

## Special rules for S1 (the user's, 11-23)

- **No prior-art check was run**: this brief was written by the orchestrator directly. Do the search yourself, as far
  as the question needs it.
- **No bulletin**: never run `swarm/sw sync`, `swarm/sw post` or `swarm/sw ask`. Save your work with
  `swarm/sw commit S1 "<message>"` (commits `swarm/S1/` only). Reading the bulletin is allowed but not needed.
- **You may submit cluster jobs yourself** (MIT Engaging; read `rules/CLUSTER.md`, sections Access, Partitions and
  limits, Submitting). How:
  - ssh: always `timeout 60 ssh -o BatchMode=yes engaging '...'` (`timeout 200` for slow commands). If ssh says
    "Permission denied" (the login needs Duo), do not retry: send one line to the orchestrator (SendMessage to
    `main`) and go on without the cluster.
  - Getting your scripts there: `swarm/sw commit S1 "..."`, then `git push -q origin swarm` (the only git command you
    may run), then on the cluster `cd ~/orcd/scratch/orch/mhd && git pull -q --ff-only origin swarm`. Never edit
    files in that checkout by hand: running jobs read it.
  - Submit through `swarm/ORCH/cluster/shell_job.sbatch S1 '<one quoted command line>'` or
    `qslib/cluster/gen_solve.sh` (usage at the top of each), on `mit_preemptable` with `--exclude=node1305` (or
    `mit_normal`). Job names `S1-<tag>`; outputs under `~/orcd/scratch/orch/out/S1/`. At most 30 of your jobs queued
    or running at once. Touch only jobs named `S1-...` (never cancel, hold or modify others).
  - Log every job in `swarm/S1/cluster/JOBS.md` (one row per submission and per outcome: time from
    `date '+%m-%d %H:%M'`, job IDs, command, resources, outcome, peak memory) and say in `result.md` which are still
    running when you stop.
  - Before anything from the cluster enters the repository, strip user names and home paths (`rules/CLUSTER.md`,
    Access, the `sed` line). Never commit a cluster user name, a home path or an e-mail address.

## The question (the user's words)

"Can some of the structural insights about the systems of polynomial equations be explained by physics intuition?
Fundamentally, the problem is still governed by Maxwell's and hydrostatic equations. Or is (AX) just a 'mathematical'
question, without any underlying physical intuition? Would it be useful to explore more from a physics perspective?"

Context. The project reduced "no quasisymmetric, stellarator-symmetric vacuum field with an elliptic axis" (Theorem 1,
ACCEPTED as an implication) to a pointwise algebraic statement (AX) about jets at the point where the magnetic axis
crosses a stellarator-symmetry line. (AX) is a family of large polynomial systems (stages 9-11 of M25's line system,
parameters (h0, g0, s0) of a normal form). (ii-b) is proved, (ii-a) is nearly done, (i) on D_ell is the open core.
Many lanes found algebraic structure in these systems: exceptional lines and conics, resonances, a symmetric family
that is rigid, a curve E_T containing every failure of (i), Galois orbits, a stage at which a condition first bites.
Almost none of it has been explained. The ledger of unexplained regularities (`rounds/R10/IDEAS.md`, U2-U24) lists
them. The user's aim is understanding the structure of the problem, aimed at (AX)(i).

## Sub-questions (a map; follow a better lead if you see one and say why in `NOTES.md`)

1. **A dictionary.** For each object of the (AX) systems, what is it physically, if anything? The crossing point and
   the symmetry line; the parameters (h0, g0, s0) and the normal form (k0 = 1); the region D_ell and its boundary
   v = g - 4h + 4s = 0 (the flux Hessian at the crossing); the stages (which order of which field quantity); which
   equations the conditions come from (div B = 0, curl B = 0, |B| constant along the symmetry direction, the flux
   function); the symmetric family L (axisymmetric or helical fields?); s0 = 0, h0 = 0; the parts (i), (ii-a),
   (ii-b). Derive each entry from the project's definitions (`swarm/M27/theorem.md` Sec. 1-3, M25's line system as
   read in `swarm/M71/theorem.md`, `reports/guide.tex` Sec. 4-5), not from analogy, and grade it.
2. **Mechanisms.** Which known physics arguments act here, and on which part? Candidates: the Garren-Boozer count
   (quasisymmetry overdetermined at third order near the axis; `refs/near_axis_quasisymmetry.tex`); quasisymmetry as a
   hidden symmetry of guiding-centre motion (`refs/quasisymmetry_mathematics.tex`,
   `refs/generalized_grad_shafranov.tex`); Grad's conjecture and the near-symmetry rigidity the project proved
   (X15, X18, X25, X26); the vacuum structure (B = grad Phi, Phi harmonic). Does one of them predict or explain an
   entry of the ledger: why stage 9 fails on exceptional sets and stage 10 repairs it (U2, K5); why the
   symmetric family is rigid; why the failure set of (i) lies on a curve E_T; the resonances at stage 10; the special
   ratios g0/h0 = -16, -8, -6, 2, 8; the conics (U13, U24)? A physical quantity (rotational transform on axis,
   ellipticity, axis curvature and torsion, the mirror ratio) that the special loci single out would be a strong
   finding; check it at the level of formulas, not words. Note that some quantities (the rotational transform) are
   global along the axis and cannot be functions of a jet at one point: say where such a reading fails.
3. **Is (AX) "just mathematics"?** Where in the chain field -> Theorem 1 -> (AX) -> polynomial systems does physics
   still carry information, and where is it lost (the reduction to one point, the complexification, the choice of
   coordinates, the normal form)? Is there a physically different formulation of (AX)(i) (in Boozer coordinates, as
   a variational or conservation statement, a statement about a model field) that is equivalent or stronger and easier
   to see?
4. **Would a physics perspective help?** Concrete proposals, each with a first test you ran or a plan with cost:
   for example a physical reading that predicts where (i) could fail (and a computation that checks it on E_T or on
   a known exceptional locus); a near-axis (Garren-Boozer style) count at the crossing compared with the project's
   stage counts; a reduced model field (two parameters, closed form) that shows the obstruction by hand.

## What is wanted

- `NOTES.md` from the start (status line, ideas with reasons for and against, results with files and evidence
  words); `swarm/sw commit S1 "..."` after each notable result.
- `result.md`: the dictionary (a table: object, physical meaning or "none found", derivation pointer, evidence word);
  which structural findings have a physical explanation, which might, which have none that you could find, with
  reasons; an answer to sub-question 3; proposals for sub-question 4 with cost and first tests; a section "What this
  says about the structure"; new ideas and observations you could not explain; Next steps.

## Standards

- Evidence words of `rules/COMMON.md`. A physical reading is a CLAIM until it is derived from the project's
  definitions or checked by computation; an analogy is "heuristic" and must be marked so. A formula check (sympy,
  exact) beats a numerical one; a point mod p is a CLAIM about that point; slices do not speak for all parameters
  (K20).
- Keep "near the axis" and "for the field" apart: (AX) is about jets at one point; physical statements are often
  global. Say which one each claim is about.
- Tool pitfalls: `knowledge/INDEX.md` (msolve through `qslib.msolve`; `OMP_NUM_THREADS` under `ulimit -v`; kill only
  your own processes, by PID).

## Limits

- Write only inside `swarm/S1/`. No git commands except the push above. Regenerable outputs go into `swarm/S1/scratch/`
  (git-ignored); logs as `.txt`, nothing over 2 MB.
- One heavy local process at a time. Cluster as above.
- Not in this lane: new proofs of (AX)'s parts by Gröbner campaigns, re-deriving lanes' graded results, editing the
  knowledge graph or `knowledge/` (the referee does that).
- Stop at the time budget, when the question is answered, or when your context is nearly used.

## Required reading

- `PROBLEM_STATEMENT.md`; `reports/guide.tex` Sec. 1 (the answer on one page), 2 (the problem: forms, known solutions,
  why one expects no others, vacuum fields), 4 (jets: where the overdetermination comes from), 5 (Theorem 1 as an
  argument), 7 (what is open), read by line range (`grep -n section reports/guide.tex`).
- `rounds/R9/RESULTS.md` (all; Sec. 2 "Mechanisms"); `rounds/R10/IDEAS.md`, the ledger U2-U24 and I43-I52.
- `swarm/sw facts render --index`; facts 71997388 ((AX) at finite stages), 6394de0d (D_ell), c288533e (Theorem 1),
  795c032a (near-symmetry rigidity), dd5bb762 (the container E_T), f785685f ((i) at finite stages).
- `swarm/M27/theorem.md` Sec. 1-3 (the variables, Lemma F, Theorem A); `swarm/M71/theorem.md` (M25's line system read
  to proof level).
- `knowledge/INDEX.md`; K5, K7, K66 in full.
- Physics references (by the line numbers in `PROBLEM_STATEMENT.md`): `refs/near_axis_quasisymmetry.tex`,
  `refs/quasisymmetry_mathematics.tex`, `refs/generalized_grad_shafranov.tex`, `refs/quasisymmetry_small_force.tex`,
  `refs/vacuum_nested_surfaces.tex`; `refs/stellarators.tex` (near-axis l. 3610, quasisymmetry l. 4241-4473).
