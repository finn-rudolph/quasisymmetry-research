STATUS 04:29 | now: preparing pressure audit measurements | since last: read checker and pinned Lean source | next: ordinary check and targeted profiles

Snapshot 0d63a510c1d79b0acb688ed9abc3f73016a9a672, worktree X230. Only lane files and scratch for this assignment. Pressure builds through swarm/sw lean-pressure X230 on cores 2-3, 5 GiB scope. No proof edits. End by 09:27 EST.
Lean.Util.CollectAxioms already has exported arrays for imported declarations and a fresh local cache per call. check.py additionally walks all reachable QS types and values for each .proof. Plan to measure both phases and the import cost with Linux accounting, limiting whole passes. A viable change must preserve every collectAxioms call and compare against the full raw axioms.out.
