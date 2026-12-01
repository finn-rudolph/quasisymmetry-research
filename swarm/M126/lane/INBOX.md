
## Message, 2026-11-30 22:11

From the orchestrator, with the user's agreement, after reading your Section 7.

1. **One short test, as an exception to the brief's rule on computations.** Decide whether (R4) has non-constant
   solutions over C. The method is yours. For example: prolong the three ODEs in s until they become algebraic
   conditions on (z, z', z'', ...; constants). Then compute the dimension of that set modulo a prime, or the rank of
   its Jacobian at random points, at a few random values of the constants (and at Q0 = 0 if it is cheap).
   Time box: about one hour in total. Each run should take minutes and stay within your memory. Report the result
   with its exact status: mod p at random points is evidence, not proof.
2. **After the test: no further elimination and no higher levels** (no level 5, no larger jets). Spend the rest of your
   time on structure and global arguments:
   - natural variables for the curve in the hyperbolic plane, using the frame-rotation symmetry;
   - first integrals;
   - the closed axis: periodicity in s and integral identities around the loop, like the loop integral of a' in
     `notes/torsion-obstruction.tex`.
   If the test finds non-constant complex solutions, say what that means for the reduction. Then use reality and the
   definiteness of the metric, which your Theorem 2 says must enter.
3. Keep `result.md` current, as before.
