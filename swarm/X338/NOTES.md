STATUS 17:44 | now: URGENT: ready for the cluster at 022611c | since last: Jacobian cutoff, full-speed repair compiled with standard axioms | next: await ORCH confirmation of cached startup without import errors

Send 022611c18aff0e090de547e48bba0f1b0f27d849 (X338) to the cached check.
Base 431c975d402e (merge of int-RX on X338, JOBS unchanged). Retirement
71184db, Jacobian cutoff 5a767e6, private full-speed helper 022611c.
ORCH's 17:42 request is complete. Both no_zero lemmas and regular_tests_excluded
passed the axiom check. No new proof obligations or mathematical GAP.

4,646 QS.* modules, 4,332 in the two guide targets. Removed the 14 specified
statement modules. Kept ProfileForceFree.of_charts unchanged, dropped its angular
specializations. Corrected stale source digests in 11 pressure tables at retirement,
then refreshed exactly eight shape hashes at the cutoff. The replay driver at
71184db matched all 235 outputs (48 generators) and both affected generators
ran again for the cutoff. No coefficient changed.

See audit.txt for steps 1–2 and rebuild counts. In rebuild.txt each line gives
a module and flags for retirement, cutoff and merge repair, including the input
modules themselves. Local logs in lean-pressure/scratch/X338. Waiting for the
cached startup, running additional checks in the meantime.
