# X2: Theorem C in the general form (class (c), C and D both varying from line to line): Lemma D3

Codex lane (round 3, continued; continues M12). Protocol: `swarm/README.md`, all sections, with your ID X2. Your
cores are 4-7 (`swarm/sw run X2 ...` pins them). Memory up to `SW_MEM_GB=6`; single runs at most 3 h.

## Where things stand

Class (c) = quasisymmetric MHS equilibria (grad p != 0) all of whose field lines are closed, with the symmetry-field
quantities C = u.B or D (J.B = -C - D B^2) varying from line to line (they are flux functions in the symmetric case).

- M12 (`swarm/M12/theorem.md`, `swarm/M12/NOTES.md`; refereed in `swarm/ORCH/referee_round3.md` section M12,
  ACCEPTED for the Boozer form) proved **Theorem C, Boozer form** (C a flux function, D per line): a solution whose
  adapted 9-jet at a point is close to Solov'ev seed A, C or D is Euclidean-symmetric there. The proof: P1's
  extended matrix M_N(J) (`swarm/M12/m12lib.py`, `build`), the relabelling family Rel(J) in its kernel, and the rank
  hypothesis (H_k): the kernel of the top k degree blocks does not drop at solution jets near the seed. In the
  Boozer form k = 2, and (H_2) follows from Lemma S_ext (top block >= 7), Lemma X and Lemma D2 (theorem.md
  Sections 3, 5): every t-independent element of the degree-(N-1) symbol kernel extends one level, by a
  zeta-computation (vector fields zeta with L_zeta g allowed; the forced z^2 coefficient has Raychaudhuri image
  (b.grad)(level-1 Raychaudhuri expression) = 0).
- **General form** (C(psi, s) also varying): k = 3, N = 9. Section 5b proves the top two blocks for all
  t-independent elements (f-type included). Missing: **Lemma D3**: at solution jets J near the seed, 6 elements
  with leading degree N-2 (the relabelling element alpha' = psi^{N-2} and 5 more) extend TWO levels, so that the
  kernel of the top three blocks is >= its seed value (37 at N = 9; [17, 30, 36, 37] for the top 1..4 blocks).
  Evidence (exact mod p, three primes for the seeds): `certify_p*.txt` (seeds A, C, D and truncated non-symmetric
  solution jets from `soljets.py` give the seed values); `depth3.py`: the 6 depth-3 leading parts are
  t-independent, have (dLambda, dc) = grad phi with phi in a 6-dimensional subspace (a hyperplane for N = 7) of the
  degree-(N-1) potentials containing psi^{N-1}; the annihilator looks background-dependent.

## Task

1. Prove Lemma D3. Suggested route (M12): carry the zeta-computation of theorem.md 5b one level further:
   zeta_{N+1} acquires z^3 and z^4 terms, which brings in the 2-jet Q of B; show the forced terms have Raychaudhuri
   images that vanish or are absorbed (by the frozen second-order kernel, whose Raychaudhuri image is all t-affine
   polynomials, Lemma S_ext), and identify which potentials phi survive two levels (compare with depth3.py's
   6-dimensional subspace exactly). Check every intermediate identity exactly (mod p, two primes) at the seeds and at
   truncated solution jets (`soljets.py`; note which background orders the third block depends on, so that the
   truncation is enough).
2. If D3 is proved: write Theorem C (general form) as `swarm/X2/theorem.md`, self-contained but citing M12's sections
   for what is unchanged, with the exact hypotheses (smoothness, which seeds / which Zariski-open set of symmetric
   jets, C != 0 at the seed), and the over-Q argument at the seed (rank_Q >= rank_p gives only one inequality).
3. If D3 fails (an element does not extend at some solution jet near the seed), that is a result too: it means the
   general form near the seeds is NOT rigid at this truncation; find the smallest exact witness and say what it
   implies.
4. Only if 1-3 are finished: the global statement (an analytic solution with one jet near a seed is symmetric
   everywhere) as M12 Section 6 sketches.

## Output

`swarm/X2/NOTES.md` (status line at the top), scripts and exact outputs in `swarm/X2/`, and at the end
`swarm/X2/result.md` with each claim's evidence level. Import M12's code by path (`PYTHONPATH` already includes your
own directory only; add `swarm/M12` and `swarm/P1` with `sys.path.insert`); set M12_PRIME and P1_PRIME to the same
prime. Do not edit M12's or P1's directories.
