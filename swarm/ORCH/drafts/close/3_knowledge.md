# Round close: knowledge

You merge the lessons of round R<n> of the quasisymmetry swarm (`~/Code/mhd`, branch `swarm`) into the knowledge
base. Read `rules/COMMON.md`. Cores <a-b>.

Input: `rounds/R<n>/KNOWLEDGE.md`, where agents appended lessons and attempt lines during the round without cleaning
up. The knowledge base: `knowledge/INDEX.md` (one line per entry), the topic files `mathematics.md`, `methods.md`,
`process.md`, and `knowledge/attempts.md` (attempts per open statement).

For each entry of the round's file, decide:
- **merge** into an existing entry: rewrite that entry so it reads as one current statement (no "update" bullets);
- **new** entry, only if none fits: in the topic file, with its line in `INDEX.md`;
- **attempt** line: into `attempts.md`, under its statement;
- **drop**: it is a result (those live in the graph), a one-off, or already known.

Then remove what the round made stale in the base: superseded lessons, attempts a result has closed. Each removal
gets a row in `knowledge/review_log.md` (reason, the commit that holds the text). A tool pitfall that can silently
falsify a result is stated in full in `INDEX.md`.

Do not commit. End with a table: entry -> merged into / new / attempt / dropped / removed, with the reason.
