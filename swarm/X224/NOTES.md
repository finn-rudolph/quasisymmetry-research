STATUS 14:53 | now: Lean comparison of two fast solutions | since last: X250 checks pass, normalized Q,C,M and algebraic elimination build | next: transfer the model by indicial induction

At d058df9 the only callers of fast_early and fast_pair are fast_tests → fast_of_transcendental_norm → regular_algebraic. X223's fast_branch stays. Frame.expansion.regular gives only negative coefficients of N, horizontal kills L on the constant. The new comparisons use z⁷N only through index 4. X250/fast.md at 23d91c1. Deadline 19:37 EST.

ORCH and X218: the unrestricted residual is the remaining large certificate. On this branch a minimal bridge suffices. Normalize the pilot RowLift.jet_N_0 at oscillator values zero, scale 360. Its difference from 360 z⁷ C₄₃ first occurs at index 3 and is scalar when A is. At index 4 the difference is killed by L. In fact nLeading in ParticularPlaceN accounts for the entire index-3 correction. This does not need the constant coefficient of C₄₃ to vanish. The pilot is only a proxy after this bridge.

Internal exact check in check.py by fresh recurrence, X162 disk and packed pilot comparison. It replays all requested tests, prints the two leading M rows and accounts for the B₀₃ and shear changes of Q,C,M. The algebraic step in AlgFastRowsEliminate combines 7 R² times the first and 6 times the second identity, so R⁴ has an evaluated polynomial representative of degree ≤ 3. Clear (R+b/12)³ without dividing, compare degree 7 to degree ≤ 6. No assumption about the relation between R and H or the dimension of F. 4271d22 builds through AlgFastRowsCompare, Eliminate.

The sandbox read-only index requires approved Git for staging and committing named files. After commits run swarm/sw sync X224 on a copy of the clean index as X199 did.
