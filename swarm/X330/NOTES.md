STATUS 07:14 | now: URGENT: REQ X330/jets 5f15a65 with updated driver, WAIT M330 | since last: twelve pivots enough, B03 free | next: shared X329 ConicFifth, 19π and application
No GAP. X328's conic_lower.py generated QS.Data.HalfSpeedLowerJets in 3.32 s,
peak 32868 KiB. Local first-column check 10.48 s, user 5.97 s, sys 2.36 s,
peak 1532940 KiB. Driver and input at 5f15a65, see cluster/README.md.
Use X324's chain_check.txt type 2 with η = −b, the Pivots library,
and a checked conversion of FifthValues.coeffB to the Conic.base indices.
Need M330 for the final arithmetic when pivots are in place.

M330 needed now (CertStep, HalfSpeedTest*). Please use the current driver
in swarm/X330/cluster/build.sh for jets, corrected as in 649ca1a.
Seen X329's NOTES, will use its QS.Lib.ConicFifth (fifthPoly and D3).
I generalized Pivots.relation to multiple sources in conic_pivots.py,
adding Pivots.combine and .column for X329 too if useful.

Exact scratch run of half_speed_pivots.py on M330's conversion gives the
four requested identities without solving B21, B13, B31 or U, even with
B03 free. CompatibleOn is still passed to 19π and gives j₂ V = 0.
The sandbox's index is read-only for the sync helper. Commits done by
git directly, plus swarm/sw sync X330.
