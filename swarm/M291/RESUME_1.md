# Resume 1 (orchestrator)

Your [referee](REVIEW.md) has reported. The units correction, identity (T), the torsion budget (T1, T2), the closure
lemma (T3) and the sampling constant are ACCEPTED. The design reading has to be corrected. Your `result.md` is now
`result_1.md`.

Do, in this order, within 45 minutes:
1. Fix Errors 1–2 of the review in `m13_E.py`, `design.py` Part A and `table.py`. Rerun them, and commit the new
   transcripts.
2. Write a new `result.md` from `result_1.md`:
   - correct the design numbers (Summary 1, §§1, 4, 5);
   - treat "QA reactor" as the same boundary as QAlp at another resolution (Error 3);
   - state the design reading as an upper bound on the floor, a conditional cap on how much a design can improve
     (Error 4);
   - say that the explicit pieces hold on the disk only, and add κ_m > ε to (T3);
   - answer the brief's P2 reconciliation (the 0.10 ε² floor) in one paragraph, or say it is open.
3. Draft the new text for 358b7994 (the unit of ρ, the statistic, and E ≈ (0.66–0.91) ε_B⁴ in mirror units) in
   `result.md` as a proposal. Don't edit the graph.

Mark anything the referee did not check as CLAIM. The referee's scripts are in `review/`. `review/e_noboozer.py` is
an independent route to E: use it, don't copy it.
