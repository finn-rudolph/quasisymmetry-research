# Full check at 64004e6

Use the existing X106 job 32556186 build cache when available. Its source at 6f6098a contained 26 wrong static-band exports, so even an exit-one archive can supply valid artifacts for the unchanged large proofs. X118 preserved the failed original in 5f535a9 and regenerated only the bands from the unmodified M152 charts at 64004e6. After checkout, let Lake validate dependencies.

Run in the Lean 4.36.0 / Mathlib 4.36.0 project directory:

```sh
LEAN_NUM_THREADS=1 ./check.sh
```

Proof modules beyond the workstation share include `QS.Proofs.M152CurveIi{Alt2,Full}SeriesFieldUAccept`, `QS.Proofs.M155Alt1R2SqrtFiniteW0{p1,m1}Series{C3,Cv}Accept`, and `QS.Proofs.M155Elim{G1,G2,H}Accept`. Each had a 4 GiB cgroup OOM. Keep both order-560 minors, M164NormsAccept, M155Alt1R2FiniteClosings and the W2ne1 tree on the cluster. The original full check also covered the still unmeasured M164RAAccept and M164RBAccept. Reuse the previous full-check allocation and return the exit code, failed module names and resource stops. A workstation pilot of the corrected `QS.Proofs.M152StaticM148Prop3Side1W1Weights` passed.

Prioritize the two corrected certificates `QS.Proofs.M152StaticM148Prop2Weights` and `QS.Proofs.M152StaticM14664ScalingWeights` at 64004e6. The workstation Lean processes hit the 4 GiB cgroup after 21 and 24 seconds of proof checking. All six Prop. 3 weight acceptances have now passed on this commit. The other two changed exports passed the separate exact comparison with M152; their direct positive proofs require the larger runner.

The orchestrator submitted job 32568606 at 64004e6 and cancelled job 32556186. At e04c70b, the two multi-part proofs also passed locally. The follow-up changes their proof terms and the proof emitter, and adds `QS.Lib.CertWeightedReplay`. The certificates and the public propositions match the cluster revision byte for byte. Both proof targets from this follow-up were built with a 4 GiB cap.
