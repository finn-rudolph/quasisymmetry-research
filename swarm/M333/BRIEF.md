# Lean proof lane M333 · the public repository quasisymmetry-lean

**Rules:** `rules/lean/PROOF_LANE.md` for the working routine (status line, commits, limits). This is a lane of texts and
comments, not of proofs.

**Goal.** `~/Code/quasisymmetry-lean/` becomes a repository that a mathematician or a Lean expert who has never heard of
this project can read, build and trust. The user publishes it today or tomorrow, after reading it. It holds the proof of
`QS.Rigidity` from `lean-pressure/` at `swarm` (audited at 19cf36c).

**Where you write.** The public folder, and `swarm/M333/` in your worktree for notes, scripts and result.md. The public
folder is an empty Git repository with a remote. **Do not commit, push or change its remote or configuration**: the
user makes the first commit. Leave `lean-pressure/` in the worktree unchanged; it stays our internal record.

**What goes in**

| From `lean-pressure/` | In the public folder |
|---|---|
| `QS/` without `QS/Tests/`, `QS.lean`, `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`, `.gitignore` | same places; package name `quasisymmetry` |
| `statements/*.md` | `statements/`, rewritten for outsiders |
| `DEPENDENCIES.md`, `CALCULATIONS.md` | one `PROOF.md`: the argument, its diagram, and where the large calculations enter |
| `gen/` | `gen/`, with a short `README.md`: which script writes which table |
| `STATEMENTS.md`, `check.*`, `check_tests`, `interfaces.py`, `test_interfaces.py`, `cert/`, `QS/Tests/` | left out |

Drop a generator whose table no longer exists, and any module that only the left-out tests used.

**What a reader must not meet:** lane names (X313, M279; about 2,650 lines in 1,430 files of `QS/`), links or paths to
`swarm/`, `rounds/`, `knowledge/`, `rules/` or `lean/`, graph IDs such as [fc0f10e6], commit hashes of this project,
"the user", "frozen", "ORCH", review words, bare statement numbers ("29′", "23F", "of 41"), names of people or
machines, e-mail addresses. Where such a reference carried content, say the content (a name of a Lean theorem, a section
of `statements/`, a formula). Where it was only provenance, drop it. Read each sentence you change: a search and replace
that leaves half a sentence is worse than the reference. Keep comments that explain mathematics; don't add new ones
for their own sake.

**The user allows comment changes in all files, the frozen ones included.** One is needed most:
`QS/Statements/Rigidity.lean` says "proved under stronger hypotheses in graph [fc0f10e6]". The theorem is fully proved
in this package. The nine files a reader must trust are `Statements/Rigidity` and `Defs/{Curves, Equilibrium, Filling,
LeafAngles, Marking, QuasisymmetricFilling, Rotation, Space}` (392 lines). Give these the most care: every definition
should be understandable from its docstring.

**The Lean code must not change.** Only comments and docstrings. Write a check that strips comments and compares every
public module with 19cf36c, token by token, and keep its output in `swarm/M333/`. Run it often. Header comments of
generated tables may lose hashes, but should still name their generator. `gen/` scripts may change only in comments and
in the header they write.

**README.md**, for outsiders and in plain language, about one to two pages:
1. the theorem in words and in ordinary mathematical notation, with its hypotheses and what it does not claim;
2. what to read in order to trust it: the nine files, and that Lean checks the rest;
3. how to check it: install, `lake exe cache get`, the build command, the two `#print axioms` lines and their expected
   output. Use the measured time and memory from `lean-pressure/README.md` ("Checking the top theorem");
4. a map of the folders, and why the generated tables need not be trusted;
5. a short pointer to `PROOF.md`.

Do not invent what only the user knows. Leave marked placeholders `TODO(author): …` for the authors, the paper's link
and citation, the license, and one factual sentence that the proof was developed with AI agents, and list them in
result.md.

**Order**, so that a usable state exists early: (1) skeleton, README, the nine files, `statements/Rigidity.md`; (2) the
other statements and definitions, `PROOF.md`; (3) `QS/Lib` and `QS/Proofs`; (4) data headers and `gen/`. Commit your
notes after each, and write `URGENT: stage <n> ready` in the status line after stages 1 and 4.

**Check.** The comparison above; a search for everything in "must not meet" with no hits; all links resolve inside the
folder; `lake build` of the nine files and other light modules there (link Mathlib's packages from the worktree's
`.lake/packages`, and leave no `.lake` content that `.gitignore` misses). Don't build heavy modules: the orchestrator
runs a clean build of the finished folder on the cluster.

**Setup:** Opus xhigh, cores 4-7, memory 4 GB, worktree `~/Code/mhd_wt/M333`, time limit 6 h from the start in
`rounds/R25/LANES.md`. No other lane is running.
