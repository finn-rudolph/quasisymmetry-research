Last updated 2026-11-22 15:36 by the orchestrator (Claude Opus 5.5)

# The fact graph: schema and conventions

One file per fact: what is proved, claimed or open, with its evidence. The overview is rendered from these files,
never written by hand: `swarm/sw facts render`. Proofs and details
stay in the lanes' `theorem.md`, `result.md`, `REVIEW.md`; job IDs and running states stay in `rounds/R*/JOBS.md`.

## Commands (`swarm/facts.py`, standard library only)

    swarm/sw facts render --index             # one line per fact: the start read of every agent
    swarm/sw facts render [--topic T] [--group G] [--tag T] [--open] [--tools] [--out FILE]   # full entries
    swarm/sw facts check                      # before every commit that touches knowledge/graph/
    swarm/sw facts show <id | id prefix | title or a unique part of it>
    swarm/sw facts search <word> [<word> ...]
    swarm/sw facts revoke <id> --dry-run      # what rests on <id> (see "Revoke")
    swarm/sw facts id "<statement>"           # the id of a statement; without an argument it reads stdin

- `--index`: one line per fact under the section and group headings, "title [id]: status (best evidence: level |
  grade)", "on part" when that evidence covers only part of the statement; implications with their hypotheses and
  their status, parts indented under their whole. Orientation only: before relying on a fact, read its entry.
- Filters (they combine, also with `--index`): `--topic` keeps facts whose group contains T or that carry tag T,
  `--group` matches a substring of the group name, `--tag` one tag (all case-insensitive), `--open` keeps facts with
  status open or partial.
- The full render nests a part under its whole and shows, next to each evidence entry, the tools it rests on
  (python-flint, Singular and msolve only in `show`) and its cross-checks; tools themselves are printed briefly unless
  `--tools`; files and verdict references are left to `show`.
- `--out` writes a snapshot whose first line says "Generated; do not edit"; it refuses when a fact file cannot be
  read, and a plain `render` then starts with a warning and exits 1.
- `check` also checks the references `[[id|title]]` in the knowledge base files next to the graph
  (`knowledge/*.md`).

## Files

- `<id>.md`: one fact. TOML front matter between two `+++` lines, then a short body (notes and pointers, markdown).
- `layout.toml`: how the overview is rendered: header text (conventions such as "mod p"), sections and the order of
  their groups, group headings, and the order of the facts inside a group (`[order]`, ids with the title as a
  comment). A group the layout does not name is rendered at the end of the section for its facts' kind.

## Who writes facts

- Lanes never edit the graph (their results are unrefereed, and parallel lanes would collide on shared facts). They
  state results in `result.md` / `theorem.md`.
- Referees, the fresh agents that check cluster results and the agents of a round's close write the facts directly, each
  within its review's scope: new facts (title, kind, group, statement with hypotheses, evidence entries quoting their
  verdict with its number), and evidence entries or statuses to add or change in existing facts, by id. They run
  `swarm/sw facts check` until it passes and list the changed facts in their `REVIEW.md`. Every changed file gets a new
  `updated`.
- The orchestrator reviews the diff, sends the writer back for anything it objects to, and commits.

## A fact

```
+++
id = "dc3f3ff7"                         # sha256(normalised statement)[:8]; the file is <id>.md
title = "(AX)(ii-a) second target"      # short name, unique, may change; no square brackets (check)
kind = "finite statement"               # see Kinds
group = "(AX)(ii-a)"                    # rendered under this heading
tags = ["AX", "vacuum", "cert"]         # for --tag; reuse the tags of knowledge/INDEX.md where they fit
status = "proved"                       # open | partial | proved | refuted | superseded
part_of = "1ca0e753|(AX)"               # optional: the whole this fact is a part (sub-case, region, chart) of
assumes = []                            # optional, implications: their hypotheses ("id|title")
supersedes = []                         # optional: the facts this one restates ("id|title")
external = false                        # optional, tools only: an external program (trust base, unrefereed)
updated = "2026-11-20 13:24 by <agent>" # instead of the usual first line "Last updated ..."
statement = """..."""                   # with its hypotheses; frozen (see Ids)
missing = "none"                        # optional: what is open, with request names (M52/IIA10)

[[evidence]]                            # zero or more entries
level = "exact"                         # proved | exact | CLAIM | numerical | heuristic (rules/COMMON.md)
grade = "ACCEPTED"                      # ACCEPTED | accepted in outline | CLAIM | rejected | unrefereed | none
verdict = "Exact over Q, all of it: M57 Theorem 2, ACCEPTED (exact, computer-assisted) (M57 REVIEW, verdict 4)"
verdict_refs = ["swarm/M57/REVIEW.md#4"]  # file#label, checked; required for the four referee grades
covers = ""                             # optional: the part of the statement it covers, if not all of it
stage = "10"                            # optional scope: stage, primes, engines (text)
primes = "65521, 65519"
engines = "CORE10, M50's core"
note = "..."                            # optional: method, controls, as the verdict's context needs
files = ["swarm/M57/theorem.md (Sec. 2)"]  # evidence files ("path (pointer)"), checked to exist
requests = ["M52/IIA10"]                # optional: cluster requests; their state is in JOBS.md only
depends_on = ["ec334c80|(AX)(ii-a) second target on h0 = 0 (X37)"]   # what the evidence computes with or rests on
checked_by = ["388e24d8|M40's engine"]  # optional: second engines, comparisons (shown, never propagated)
+++
Short notes and pointers; references read [[ec334c80|(AX)(ii-a) second target on h0 = 0 (X37)]].
```

Every edge (`part_of`, `assumes`, `supersedes`, `depends_on`, `checked_by`) is a string "id|title": the id is what
counts, the title makes the file readable, and `check` requires it to be the target's current title. After a retitle,
`check` lists every edge and reference to update.

## Ids and references

- The id is the first 8 hex digits of SHA-256 of the statement with its whitespace collapsed and every reference
  `[[id|title]]` reduced to `[[id]]` (so a title can change without changing ids). `check` recomputes it: the
  statement is frozen. To restate a statement (another stage, a wider range), write a new fact with
  `supersedes = ["<old id>|<old title>"]` and set the old one's status to `superseded`; title, status and evidence
  change in place.
- A reference in the text is `[[<id>|<title>]]`. The overview prints it as `title [id, status]`, so a fact never
  restates another fact's state: it points to it.

## Kinds

- implication: a theorem "hypotheses -> conclusion" whose hypotheses are facts (`assumes`); it is proved as an
  implication whatever its hypotheses' status, and the overview prints them with their status (and says "needs no
  further finite input" when all are proved). To use an implication's conclusion as evidence, depend on it and on
  its hypotheses; depending on it alone uses its proof.
- finite statement: a pointwise or finite computation statement ((AX), its parts and pieces); a "stage 9 is not
  enough" result is its own finite statement (status open while it is a CLAIM).
- lemma: a proved step that other facts use; side result: a result off the main line; open question; goal.
- tool: an exporter, engine, checker or external program that results rest on (see Evidence).

## Evidence, levels, grades, status

- `level` is the evidence word of `rules/COMMON.md` as the source states it, in the order proved > exact > CLAIM >
  numerical > heuristic. `grade` is the referee's grade; `unrefereed` for results that exist only in a job log; `none`
  where the source names no grade of the four (a lane's claim, a referee's own finding or word such as "Correct", "no
  verdict", literature). `verdict` is quoted verbatim from the REVIEW, with its number; `verdict_refs` point to it:
  `path` alone, or `path#label` with label `4`, `1-3`, `R4b` (top-level items of the `## Verdicts` section), `Errors 1`
  (the errors section), or the text a heading starts with (`swarm/ORCH/referee_round3.md#M31`, `#Cluster addendum 3 to
  M34`, `swarm/M55/REVIEW.md#Addendum`).
- Quote check: the grade words of the quote ("ACCEPTED", "in outline", "rejected") and of `grade` must occur in the
  cited verdicts (whitespace-normalised). It catches an edited grade, not every edited word.
- An entry's grade is no stronger than its footing: when a result's proof applies a fact that is accepted only in
  outline (or that fact's conclusion is the result's conclusion), the entry is "accepted in outline", even if the
  verdict accepts the new argument in full; the note says which footing limits it. The same holds for a step the
  referee read only in outline: a verdict "ACCEPTED (step X read in outline)" gives "accepted in outline" when the
  statement needs step X, and ACCEPTED when it does not (the user, 1 Dec 2026).
- An entry without `covers` supports the whole statement. Results on samples (slices, points, a census at small
  primes) are entries with `covers`; a region with its own verdict (a line, a plane, a guard locus, a chart) is a
  part fact (`part_of`) with the restricted statement. A census or a slice never makes a statement more than CLAIM.
- `status` (checked): proved / refuted needs an entry without `covers` at level proved or exact with grade ACCEPTED
  or accepted in outline (a referee's grade; `rules/COMMON.md`); grade none is allowed only with a `note` that says
  why (literature, a referee's own finding), else `check` warns; grade CLAIM is an error. partial needs a part that
  is proved or partial, or such an entry with `covers`. open must have neither (checked: an open fact with such an
  entry, grade none included, is an error). superseded needs a fact that names it
  in `supersedes`. A refuted part refutes its whole (error for a partial or proved whole).
- Level propagation (`check`): no evidence entry may be at a higher level than a fact it depends on. A fact counts
  with its best whole-statement evidence if proved or refuted, and at most CLAIM if open or partial. Tools
  (`kind = "tool"`) are the trust base and cap no level: an exact result is exact relative to the exporters and
  checkers it names (as the referees write it, e.g. "ACCEPTED (exact, relative to qexp and M25)"); their own evidence
  says how far they are validated. So a result its referee grades "proved | ACCEPTED" is entered at level exact when
  it rests on a fact whose best evidence is exact (a computation): the level records the weakest footing, not the
  verdict's word, and the entry's note says so.
- `depends_on` lists what the entry computes with or rests on: the facts it uses and the tools it ran. A second
  engine, a comparison or any other cross-check goes into `checked_by`, never into `depends_on`; it is shown but
  neither caps levels nor propagates in `revoke`. Depending on a refuted fact is an error, on a superseded one a
  warning.
- Tools: status proved = a referee accepted the program as a tool (level exact) or its mathematics (level proved), or
  read or reran it as part of an ACCEPTED result (grade none, with that verdict quoted and the reason in `note`);
  partial = part of it accepted (`covers`); open = only cross-checked at samples (CLAIM) or external
  (`external = true`).

## Revoke

`swarm/sw facts revoke <id> --dry-run` withdraws the fact and lists (1) the facts whose status or level would drop:
their evidence entries that depend on a withdrawn fact are removed and their status and level recomputed with the
rules above, transitively; a whole counts only if its status or level drops without the withdrawn parts; (2) the
facts that would lose an entry or a part but keep their status and level; (3) the facts it cross-checks and the
implications that assume it (neither is affected).

## Writing and changing facts

- New fact: compute the id (`swarm/sw facts id "<statement>"`, or write any id and copy the hash `check` reports),
  write `<id>.md`, give it its edges (`part_of`, `assumes`, `depends_on`, `checked_by`) and, if its group is new, a
  place in `layout.toml`; run `swarm/sw facts check`.
- A referee's verdict changes `status` and the evidence in place, quoting the verdict with its file and number;
  update `updated`. A restated statement is a new fact (Ids).
- One home per fact: a fact's state lives in its own file only. Wholes, implications and open questions point to
  their parts and inputs; the overview renders their statuses (`Parts:`, `Assumes:`, references).
- Terse, for agents: lines at most about 120 characters (`check` warns above 120); details stay in the lanes' files.
