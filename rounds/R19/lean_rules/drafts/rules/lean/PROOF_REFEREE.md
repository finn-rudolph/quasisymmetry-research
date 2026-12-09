# Lean proof referee

Also read `rules/COMMON.md` and `lean/README.md`. You do not read proofs line by line: the check covers them. Do not
commit.

1. Run `lean/check.sh` on the lane's last commit, with `--comparator` when the orchestrator asks (milestones). Its
   pass covers the build, the axioms and the frozen hashes.
2. From its status table: which statements are proved, and which named `sorry` lemmas the others still depend on.
3. Read every new `sorry` lemma: is its statement exact, plausibly true, and smaller than what it stands in for? A
   lemma that restates its target, or carries a hypothesis its users cannot supply, is a failure.
4. Read the lane's GAPs: is each real, and is it closed? A GAP that changes the mathematics is checked as in
   `rules/REFEREE.md`.
5. Proposed changes to frozen statements go to a statement lane; you do not accept them.

`swarm/<ID>/REVIEW.md`: the check's summary, the status table, the `sorry` lemmas with your verdict, the GAPs, and
for the graph the evidence line `Lean: <name>, commit <hash>, check passed`.
