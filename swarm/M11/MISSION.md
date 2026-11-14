# M11: Theorem B completed

Follows M6 (`swarm/M6/theorem.md`, `NOTES.md`) and its referee note (`swarm/ORCH/referee_round3.md`, section M6).
Aim: remove the remaining conditions of Theorem B'. Protocol: `swarm/README.md` (sections "Round 2", "Round 3",
"Round 3, continued").

## What is open
1. (A3) as an identity: on SymFlat5 the root g_2 = g*(rest) of the degree-1 maximal minor of the top block is a
   true accident for all data (Monte Carlo 12/12 so far). Route: a closed form of the accident scalar, or a uniform
   left kernel of the top block Q_4 as a function of the low part.
2. Local regularity at grad P = 0 (P = p + |B|^2/2): rank 157 there, P holds, but the top-block kernel is
   multi-dimensional and the symbol kernel jumps.
3. G1 in the weak form: G = Z cap Sym minus (A u {grad P = 0}) contains no hypersurface of Sym (an exact
   elimination / degree argument that makes sampling a proof).
4. Hypothesis (b) of Corollary B2' near non-degenerate critical orbits.
Output: `swarm/M11/NOTES.md` (summary at the top), `theorem.md`, scripts, exact outputs (two primes).
