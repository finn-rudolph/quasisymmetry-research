# Quasisymmetry research

This repository documents the research process that led to the following theorem: Quasisymmetric MHD equilibria
with nested flux surfaces are axisymmetric. The proofs and Lean code were written by a swarm of AI agents, which I directed, from November 12 to December 23, 2026. Since this repository is quite big, the easiest way to interact with it is probably to clone it and have an AI agent navigate you through.

You can follow the work from the first search for counterexamples to the proof in Lean. The repository contains the agents' instructions, tasks, notes, results and reviews, including the dead ends, and the
Git history shows how they changed over time.

- **Paper:** [Quasisymmetric MHD equilibria with nested flux surfaces are axisymmetric](https://arxiv.org/abs/2612.38852)
- **Lean proof, cleaned up:** [quasisymmetry-lean](https://github.com/finn-rudolph/quasisymmetry-lean)
- **Blog post on the method:** [Two principles for research with agent swarms](https://rudolph.fi/blog/agent-swarms/)

## The question

A magnetic field is quasisymmetric if, on each flux surface, its strength depends on the Boozer angles only through one
combination $M\vartheta-N\varphi$. Every axisymmetric equilibrium has this property. Stellarator designs approximate it
without being axisymmetric, because it confines particles well. I asked the agents to find an equilibrium that is
*exactly* quasisymmetric but not axisymmetric, or to prove that none exists ([problem statement](PROBLEM_STATEMENT.md)).

## The process

This describes the process in its final form. I set the aim of each round, chose between directions and approved
changes to the rules. An orchestrator agent ran the rest. The unit of work was a **lane**: one agent on one focused
question.

    brief writer  →  research agent  →  referee    →  round record  →  knowledge graph
    BRIEF.md         result.md          REVIEW.md     RESULTS.md       one file per fact

- The **brief writer** checked whether the question was already answered or badly posed, and ran a cheap first test. Some
  lanes were dropped at this point.
- The **referee** was a fresh agent. It reran or rederived the decisive steps and graded every claim: ACCEPTED, accepted
  in outline, CLAIM (not independently checked) or rejected.
- The **knowledge graph** changed only when a round closed, based on the reviews. It holds 960 facts, both proved and
  open.

The project ran in 25 rounds, each with its own aim:

| Rounds | Dates | What happened |
|---|---|---|
| R1–R7 | 12–18 Nov | Search for non-axisymmetric examples and for obstructions |
| R8–R12 | 18–28 Nov | Attempt to settle the vacuum case by large computations with Taylor coefficients, a dead end |
| R13–R16 | 28 Nov – 5 Dec | Change of direction on 30 Nov, vacuum case proved on 5 Dec |
| R17–R20 | 5–11 Dec | Vacuum proof simplified and formalized in Lean |
| R21–R22 | 12–13 Dec | Examples with one quasisymmetric surface, then the proof for any pressure |
| R23–R25 | 13–23 Dec | Intervals of surfaces and single surfaces, Lean proof of the general theorem |

## Where to start

**If you are interested in the method**
1. [rules/](rules/): the instructions for the agents. Begin with [COMMON.md](rules/COMMON.md),
   [ORCH.md](rules/ORCH.md) and [REFEREE.md](rules/REFEREE.md).
2. Round 22 from start to finish, one night's work: [aim](rounds/R22/aim.md),
   [prompt for the strategy agent](rounds/R22/strategy/PROMPT.md), [lanes](rounds/R22/LANES.md),
   [results](rounds/R22/RESULTS.md). One of its lanes, X161: [brief](swarm/X161/BRIEF.md),
   [result](swarm/X161/result.md), [review](swarm/X161/REVIEW.md).
3. The change of direction: the [critique of 2 December](rounds/R14/critic.md) and the
   [brief of M126](swarm/M126/BRIEF.md), a lane that was asked to avoid large Taylor expansions.

**If you are interested in the physics or mathematics**
1. [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md): precise questions, what is known about each, and what is still open.
2. [Results of round 22](rounds/R22/RESULTS.md): how the proof for any pressure works, with links to its parts.
3. [KNOWN_THEOREMS.md](statements/KNOWN_THEOREMS.md): a dense list of all main results, including near-axis expansions.

## What came out

If every flux surface is quasisymmetric, the equilibrium must be axisymmetric. The agents also studied what happens if
only some of the surfaces are:

| Quasisymmetric on | Can the equilibrium be non-axisymmetric? | Source |
|---|---|---|
| every flux surface | **No** | [X162](swarm/X162/proof.md), [X186](swarm/X186/proof.md) |
| an interval of surfaces, $\mathbf B$ analytic | **No** | [M180](swarm/M180/proof.md) |
| an interval of surfaces, $\mathbf B$ only smooth | **Yes.** The known example is axisymmetric on the interval and loses the symmetry farther out. | [X167](swarm/X167/REVIEW.md) |
| one surface | **Yes**, even with $\mathbf B$ analytic and $\nabla p\neq0$. The known analytic examples have no magnetic shear. | [X148](swarm/X148/REVIEW.md), [M187](swarm/M187/REVIEW.md) |
| two separate surfaces, $\mathbf B$ analytic | **Open** | [Question 2.b](OPEN_QUESTIONS.md) |

This assumes a smooth, nowhere vanishing field in force balance, $(\nabla\times\mathbf B)\times\mathbf B=\nabla p$, with
nested flux surfaces around a magnetic axis. The pressure may be constant. The theorem does not say how closely a
stellarator can approximate quasisymmetry.

Near the magnetic axis, Garren and Boozer (1991) found that the equations for quasisymmetry become overdetermined at
third order in the distance from the axis. They still have a solution there with a closed, non-circular axis
([example](https://github.com/finn-rudolph/third-order-qs-example), from lane [M23](swarm/M23/theorem.md)). At fifth
order the axis must be a circle.

**How far to trust this.** The first two rows of the table are checked in Lean, in the repository linked above. The other
answers rest on proofs that AI agents wrote and other AI agents reviewed. I have not personally checked the
complete proof. G. Zhang ([arXiv:2612.23286](https://arxiv.org/abs/2612.23286)) and H. Li
([arXiv:2612.27180](https://arxiv.org/abs/2612.27180)) independently posted similar theorems in December 2026.

## What is where

| Path | Contents |
|---|---|
| `swarm/<ID>/` | one directory per lane, 665 in total. `M` lanes ran on Claude, `X` lanes on GPT models in Codex |
| [swarm/ORCH/](swarm/ORCH/) | the orchestrator's memory, commands and scripts |
| `rounds/R<n>/` | lanes, cluster jobs and results of each round |
| [knowledge/graph/](knowledge/graph/README.md) | the knowledge graph. `swarm/sw facts render --index` prints an overview |
| [lean-pressure/](lean-pressure/README.md), [lean/](lean/README.md) | Lean proofs of the general theorem and of the vacuum case |
| [qslib/](qslib/README.md) | shared Python code for computer algebra and for testing candidate fields |
| [PROBLEM_STATEMENT.md](PROBLEM_STATEMENT.md) | the problem as given to the agents |
| [INDEX.md](INDEX.md) | the agents' own, more detailed guide to the files |

Some names you will meet: "the user" is me, **(N)** is the theorem in the vacuum case, and **(AX)** is the
statement about Taylor coefficients that rounds 8 to 12 tried to prove.

## Before you rely on something

- **Almost everything here was written by AI agents, for AI agents.** Many notes are wrong, superseded or were never
  reviewed. A lane's `result.md` is only its own claim, so read the `REVIEW.md` next to it.
- **The history was edited for publication.** The LaTeX sources of other authors' papers ([list](refs/README.md)), a
  cluster user name and links to private agent sessions were removed. This changed all commit hashes, but the files
  still cite the old ones. To translate one, run `grep ^783b764 COMMIT_MAP.txt`. The second hash is the new one.

## Cloning

A full checkout has 50,000 files and takes 2.5 GB, plus 1.3 GB of history. To get only the most readable parts, about
120 MB of files:

    git clone --filter=blob:none --sparse https://github.com/finn-rudolph/quasisymmetry-research
    cd quasisymmetry-research
    git sparse-checkout set rules rounds statements knowledge swarm/ORCH

Add a lane with `git sparse-checkout add swarm/X162`, or get everything with `git sparse-checkout disable`.

## License

Licensed under the [Apache License 2.0](LICENSE), to the extent that this mostly AI-generated material is subject to
copyright.
