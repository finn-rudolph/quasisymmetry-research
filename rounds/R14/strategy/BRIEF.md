# Strategy panel, round 14: where should the project go next?

Three panelists, astra, fable and opus, each write a proposal independently. The user asked for this panel on 2 Dec.
You are one of them.

## The question

The project's goal (`PROBLEM_STATEMENT.md`): an exact quasisymmetric MHD equilibrium on nested tori, or a proof that
none exists. After thirteen rounds there are:
- a jet route that produced Theorem 1 with open inputs;
- a turn to geometric arguments in rounds 12-13;
- the conjecture (N) and its stellarator-symmetric form (N_sigma).

**Propose where the project should go next, and why.** You may propose continuing a route, changing it, or changing
the target. Be concrete enough that the orchestrator can turn your first proposal into a lane brief.

## Required reading

- **`rounds/R14/critic.md`.** The user's critique of how the project chooses its subproblems. Engage with it: every
  proposal must answer its test. "Suppose it succeeds exactly as hoped. Where could a counterexample still live, and
  what did we learn about that place?"
- `PROBLEM_STATEMENT.md`.
- `rounds/R13/RESULTS.md`, the refereed record "what we understand now", with its review in `RESULTS_REVIEW.md`.

## Further reading (read what you need)

- **The knowledge graph.** Read its index with `swarm/sw facts render --index`, and single facts with
  `swarm/sw facts show <id>`. Do not read the files of `knowledge/graph/` in bulk.
- `statements/`: clean statements of the open questions (start at `README.md`).
- `reports/guide.tex`: the main write-up, with Theorem 1 and its inputs. `reports/geometric.tex`: the geometric partial
  results, with the referees' grades.
- `rounds/R13/LANES.md` and `rounds/R14/LANES.md`: the recent lanes and what is running now.
- The recent lanes' `result.md` and `REVIEW.md`: `swarm/X59`-`swarm/X65` (independent lanes keep their result in
  `lane/result.md`), `swarm/M126`, `swarm/M127`.
- `IDEAS.md`: parked long-range ideas.

## The user's preferences

- **Geometric and structural reasoning over computer algebra.** The user prefers ideas that constrain every
  hypothetical solution: invariants, monotone quantities, rigidity, convexity, maximum principles, symmetry and
  integrability. They do not want calculations that exclude generic data or handle neighbourhoods of special shapes.
  Computer algebra is a tool for exact checks, not the strategy. "Geometry and beauty first; no patchwork; no Taylor
  patchwork."
- **Lanes last about 4 hours.** Longer runs drift into patchwork. A route may take several lanes, but each lane needs
  a question it can answer.

## Resources

- **Agents:** astra (GPT-6.2-Astra, independent lanes outside the repository) and Claude lanes (Opus, Fable) inside
  it.
- **Workstation:** 20 cores.
- **Cluster:** MIT Engaging, up to 32 cores, 380 GB and 48 h per job. Note that CERT21D is still running.
- **Referee:** every lane is refereed.

## What to write

**One Markdown file of at most about 2500 words**, for the user and the orchestrator:

1. **Diagnosis.** Where the project really stands, in your own words, and what the critic gets right or wrong. Do not
   recap everything.
2. **Two to four proposals, ranked.** For each one give:
   - the question;
   - why it matters for the original problem, for Theorem 1 or for (N);
   - the mechanism, i.e. the geometric or structural reason it could work;
   - the critic's test: if it succeeds exactly as hoped, where could a counterexample still live?
   - a first lane of about 4 hours: what it attempts, and what success and failure would each teach;
   - the main risk.
3. **What to stop or deprioritise,** and why.
4. **Optional: the target.** Should the project aim at the original problem, at Theorem 1, at (N) or at something
   else (the pressure branch, the extension of a four-level trajectory to an exact field)?

## Rules for the panel

- **Work independently.** Do not read the other panelists' files in `rounds/R14/strategy/`; only this brief.
- **Change nothing else in the repository.**
  - Write only your own file, `rounds/R14/strategy/<your name>.md`.
  - Do not commit; the orchestrator commits.
  - Do not touch running lanes or cluster jobs.
- **Small checks only.** Exact checks of a few minutes, pinned to your cores (astra 8-11, fable 12-15, opus 16-19, e.g.
  `taskset -c 12-15`), under 2 GB. No long computations.
- **Time:** about 1.5 hours, at most 2.
- **Mark evidence levels.** Say what you checked, what you read, and what you only expect. Cite files and fact IDs.
