Last updated 2026-11-27 18:55 by the batched short referee of R12 (Claude Opus 5.5)

# Review of M109 (offline Stacks Project mirror), short referee

Batched short referee (`rules/ORCH.md`, "A lane's life" 5), with M93, M107, M108 and X43's check. M109 left no
`result.md`; its claims are in its LANES row (R11) and commit b1870ec. Read: `MISSION.md`, `qslib/stacks.py`
(module docstring, lookup, `find_tags`, command line), `qslib/README.md` ("Stacks Project (offline)"),
`qslib/stacks_version.txt`, `.gitignore`, `swarm/sw` (the `stacks` subcommand).

## Verdicts

1. **Mirror and its record:** `external/stacks-project`, depth-1 clone of commit a04446e5 (2026-07-28), git-ignored
   (`/external/` in `.gitignore`), commit recorded in `qslib/stacks_version.txt`; `swarm/sw stacks info` agrees
   (115 chapters, 21446 tags, 21425 tagged entries; the 21 untagged-label tags are book parts, 9 labels lack a tag).
   **ACCEPTED.**
2. **Tag lookup (`stacks tag`): the mirror's statement, number, section and the tags it refers to.** Four random tags
   compared with the website (stacks.math.columbia.edu, 27 Nov): 0AW3 (Lemma 15.111.2), 0CNU (Lemma 32.22.7, with a
   \ref listed as 0CNR), 07YA (Remark 98.21.3 [Functoriality]), 04QZ (Definition 35.32.3): number, section and first
   sentence identical (the website resolves \ref to a number, the mirror prints the label and lists its tag). With
   the orchestrator's 00IA, 01KE, 00DV: seven of seven. **ACCEPTED** (a lookup is the mirror's text at its commit).
3. **Search (BM25 with stemming and prefixes).** "generic flatness", "Nakayama lemma", "Hilbert Nullstellensatz",
   "Krull intersection theorem": the intended statement (052A, 00DV, 00FV, 00IP) in the first two hits. **Accepted**
   as a finding aid, as the docstring says (a hit is a suggestion; read the hypotheses).
4. **`stacks check FILE`.** Resolves the tags it finds and exits 1 on an unknown tag (fault test: 0ZZZ flagged).
   It finds a tag only within 80 characters after "Stacks" or "Tag" on the same line: a citation wrapped after the cue
   word, one further away, or one before the cue is not seen, and the exit status is 0 (fault test, see Errors 1).
   **Accepted with that limit.**
5. **Tests:** `qslib/tests/test_stacks.py`, 15 passed in 0.9 s (rerun, cores 0-3). The full qslib suite (400) not
   rerun. **Accepted.**

## Errors and overstatements

1. `qslib/README.md` ("every tag cited in a file, resolved") and `rules/COMMON.md` ("`swarm/sw stacks check <file>`
   resolves every tag cited in a file") overstate `check`. Our files are hard-wrapped near 120 characters, so
   "(Stacks\n01KE)" is a likely form; `check` passes such a file silently (exit 0, no line printed). Correct: "resolves
   the tags it finds within 80 characters after the word Stacks or Tag on the same line". Proposed fix (shared code:
   the orchestrator's decision, in a worktree, K87): let a cue reach into the next line, print a count of the
   citations found (a referee then sees "0 found"), and add an `--all` mode listing every 0XXX token of a file.
   Until then, referees should also grep for `0[0-9A-Z]{3}` in the files they check.

## Graph changes

None: no result rests on the mirror yet (a tool fact when one does).

## Knowledge changes

None (the rule lives in `rules/COMMON.md`; the limit of `check` is Errors 1, to be fixed in code).

## Ideas and unexplained observations

None.

## Open ends

- The `check` fix of Errors 1 and the matching sentence in `rules/COMMON.md` (the orchestrator).
