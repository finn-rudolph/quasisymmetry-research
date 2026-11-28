# The shape of the process (draft for discussion)

The swarm is good at keeping an honest account of what is true. It is bad at fresh ideas, because lanes inherit its
history: its formulations, its tools, its sense of what is hard. So we separate the two. Thinking happens in lanes
with little context and a lot of freedom; deciding what is true (referees, graph) stays strict.

## Lanes

A lane is one agent on one focused problem. There are no lane types. For each lane the user and the orchestrator
agree on:
- the problem, the model, the time limit, cores and memory;
- where it runs: outside the repository (no history) or inside (with the knowledge graph);
- which known results the brief contains, which it withholds, and from which angle the lane should start;
- whether it may use the cluster.

Typical setups:
- **Independent lane:** outside the repository, a self-contained brief, short. For fresh approaches.
- **Development lane:** inside the repository, with the graph. It takes a fresh approach that did not reach a full
  proof and develops it to its full potential.
- **Review lane:** inside the repository, from a brief template: results that are standard, simpler arguments, gaps.

Every lane:
- keeps a status line at the top of `NOTES.md`: what it is doing now, what changed since the last update, what is
  next; updated at least every hour;
- knows its time limit and start time, wraps up by itself, and is stopped at the limit plus a grace period;
- ends with `result.md`, including the ideas it did not pursue;
- reformulates the mathematics to make a computation small, but never engineers the same computation to squeeze
  into its memory; if it does not fit, it writes down what it would need and moves on.

Independent lanes, Claude and Codex alike, run as separate processes in their own directories (Claude: `claude -p`),
so they do not depend on the orchestrator's session.

Messages to a running lane: an inbox file (`INBOX.md`) the lane reads at every status update, for every lane. A
lane can also be interrupted and resumed with the message (`codex queue` delivers only at the next resume; tested).

Ideas: a lane or a referee that finds something really important says so in its final message, and the
orchestrator brings it to the user at once; we either do it (as the next lane) or let it go. There is no list of
ideas to maintain.

## Problem book

`problems/`: one file per open question, plus `problems/INDEX.md` with one line per entry. An entry is precise
enough that "write a brief for an independent lane on entry P7" is a complete instruction to a brief writer:
- **Statement:** the precise, self-contained question (a checked statement file where one exists).
- **Why it matters:** what it would decide (theorem, facts of the graph).
- **Known:** facts, partial results and failures, with pointers; the brief writer chooses what to pass on.
- **Status:** open, or settled (by which fact).

Brief writers add the clean statements they write. The merge at a round's close removes settled entries and adds
the open questions the round's reviews raised.

## Brief writer (replaces the prior-art check)

- Gets the problem in a few lines and our choices (where the lane runs, results to include or withhold, the angle,
  the cluster).
- First checks whether we have solved it already; if so, it says so and writes no brief.
- Writes the **brief** for the lane (for an independent lane self-contained, definitions checked exactly against the
  code) and a **dictionary** for the referee (the brief's notation and conventions against the graph's).
- Says so when writing the brief needs research first (for example, an exceptional set that is not yet explicit).

## Referee

Checks that the mathematics is sound, nothing else; reruns the decisive computations (on the cluster if needed);
writes `REVIEW.md`. It does not touch the graph.

## Rounds

- A round ends at a merge point. Either of us proposes it; we agree. No schedule; rounds will be short.
- During a round: agents append lessons to the round's `KNOWLEDGE.md`; brief writers read the round's reviews, since
  the graph is not yet updated.
- Closing:
  1. A merge agent brings the reviews into the graph, `KNOWLEDGE.md` into the knowledge base, and the open
     questions into the problem book.
  2. A drafter writes `RESULTS.md`, what we understand now.
  3. A referee checks the record and the merge.

## The orchestrator

- `rules/ORCH.md` holds the steps of a fresh session. `swarm/ORCH/HOWTO.md` (kept by the orchestrator) holds the
  commands. `WORKING_MEM.md` holds only the current state.
- Reads the status lines every hour or two; reports a lane that stalls.
- Checks every diff's scope, not its content.

## Removed

- The bulletin. Cluster requests go to `JOBS.md` (lanes in the repository: `swarm/sw ask`; independent lanes: a
  request file the orchestrator watches).
- Lane types and their rules; required reading beyond a short list of pitfalls that silently falsify results.
- `IDEAS.md` and its ledger of unexplained regularities (a precise one becomes a problem-book entry).
- The round-to-round process comparison; notes of who proposed something and when.
