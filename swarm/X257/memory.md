# Cluster assessment, 17 Dec

**Decision for ORCH.** Try the six actual coefficients of each fifth degree correction individually, with the same shared table. In FiveCompare postpone the two normalizations of Pu and Pv until the signed curl has been formed. Keep 33394723 at 36ff150 running as the fallback.

The one-thread staged trial reached 352753092 KiB (336.4 GiB, 361.2 GB) while building ClockDiskInputFiveShape. This is a lower bound for the job peak, with no attribution to a specific one of the four reductions. The 800 GiB reservation is a different number. FiveCompare in this version has no separate measurement yet. In the previous unbroken reduction at c684289, job 33352105 exhausted 1 TiB at 1071138364 KiB, wall 12111.49 s, user 6634.03 s, system 5266.14 s.

Shape currently reduces the Euler, longitudinal and Jacobian identities over entire homogeneous tables of 79767, 191040 and 154989 terms. The outer products need only one coefficient at a time. Eager guard reduction and common denominator cancellation inside each product force the others. Use the existing single-coefficient product theorem and leave the final guard reduction to the equality check. The quartic pivot is already one coefficient. The shared shape increments remain necessary to avoid recomputing the full shape inside each curl.

FiveCompare already has one kernel reduction per C row and selects only two coefficients in each. It still reduces and divides two large dot products separately before their signed difference. The two derivative terms can cancel before a single guard reduction. This avoids extra literal profiles or contributions. The 84364 and 33493 term unrestricted input rows remain intact. No change to the four generated inputs, shape table, variables, scales or final theorem.
