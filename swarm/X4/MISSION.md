# X4: force balance on M14's strong-QS family and on its symmetry-breaking deformations

Codex lane (round 3, continued; continues M14). Protocol: `swarm/README.md`, all sections, with your ID X4. Your
cores are 4-7 (`swarm/sw run X4 ...` pins them). The machine has little free RAM: prefer jobs under 3 GB
(`SW_MEM_GB` at most 6); single runs at most 3 h.

## Background (read `swarm/M14/result.md`, `counterexample.md`, `lemma_tori.md`, `NOTES.md`, and
## `swarm/ORCH/referee_round3.md` sections M8, M9, M14)

- Class (b) (M8): every quasisymmetric MHS equilibrium without Euclidean symmetry and with C = u.B a non-zero flux
  function lies in class (b), and class (b) is the whole non-symmetric problem. Without force balance, strong QS for
  the direction field n = B/|B| is the system F1 = {|n| = 1, S_u n = 0, div u = 0, [u, n] = 0}.
- M14 (refereed): C4's Conjecture T is false. There are z-independent pairs (n, u) with twist, curvature, div n and
  n(u.n) all non-zero and u not Killing: a Riccati family (F' = c2 F^2 + c1 F + c0 plus three regular ODEs for
  h, G, b; `zfam.py`, `zjet.py`) and a sub-family with an arbitrary function F(s) (`zfam2.py`). B = Phi(psi) n / j(t)
  is then strong QS with J.B != 0 and |B| varying on the surfaces. These are translation-invariant (non-toroidal).
  Force balance: on the arbitrary-F sub-family it is impossible (B.grad C != 0 for C = u.B); on the Riccati family
  it adds the constraint G = const * b (from B.grad C = 0) and was not pursued.
- M14 (CLAIM, exact mod p, formal, truncated at levels 11-12): at a point of the Riccati family, 3 of the 17
  tangent directions of the truncated solution variety (z-linear "drift modes": family parameters varying along z)
  break every symmetry of n except u, the invariants tau and div n become functionally independent along them, and
  the second-order obstruction vanishes identically. Lemma F (refereed) shows that on nested tori no Killing symmetry
  of n can occur, so only such symmetry-breaking deformations matter for class (b).
- M2, M9, M15 (MHS with force balance, the chart (p, B^2, |grad p|^2)): generic class-(b) jets continue to chart
  stage 10 and are overdetermined at stage 11 (local; M15 is testing it globally). The family above lies in a
  different region of jet space (near translation-invariant strong-QS fields), where coincidences could occur.

## Tasks

1. **Force balance on the Riccati family.** Work out the full MHS conditions (J x B = grad p with B = Phi(psi) n / j,
   or more generally B = beta n with beta to be determined from div B = 0 and the QS conditions) for the
   translation-invariant family, by hand and exactly (sympy / exact series mod p). Is there a translation-invariant
   MHS equilibrium (grad p != 0, J.B != 0) whose QS symmetry u is NOT Killing? Determine the solution set (dimension,
   explicit members if possible). Note that such an equilibrium is Euclidean-symmetric (d_z), so by itself it is not
   an answer; it is a base point for task 2.
2. **Deformations with force balance.** If task 1 has solutions: at such a base point, compute the formal tangent
   space of the full MHS + strong-QS system (exact mod p, two primes, to as high a jet level as the cost allows) and
   ask whether directions survive that break the d_z symmetry (M14's drift modes, now with force balance). Test any
   surviving direction at second order and deeper, as M14 did. A positive answer (non-symmetric MHS jets near a
   translation-invariant base, to high order) would be important; cross-check it in the chart of M9/M15
   (`swarm/M15/`, `swarm/M9/`): such jets must appear there as class-(b) jets, and the stage-11 count must be
   escaped somehow.
3. If task 1 has no solution, or force balance kills every symmetry-breaking direction, state it as a lemma with
   exact hypotheses and evidence. Optionally, M14's step (b): the admissible drift space and a modulation ansatz
   without force balance, to decide T'' near the family at higher order.

## Output

`swarm/X4/NOTES.md` (status line at the top), scripts and exact outputs in `swarm/X4/`, and at the end
`swarm/X4/result.md` with each claim's evidence level (proved / exact mod p / numerical) and what remains open.
Import M14's code by path (`sys.path.insert(0, 'swarm/M14')`); do not edit other lanes' directories.
