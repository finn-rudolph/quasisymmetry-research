# L3 NOTES (lead 3: local rigidity at every symmetric seed)

STATUS (round 1, 13 Nov): started. Machinery = P1's (imported from swarm/P1 by path, read-only).

## Key reformulation (from P1 R11, theoremA.md)
P1's criterion P_N(J): every kernel vector of M_N(J) has zero 0-jet (rank M_N = rank M'_N + 2).
Generic rank at N=6 is 163/168 (kernel = 5 top-degree symbol vectors, Lemma S). ker L = V(B)/Killing,
V(B) = {zeta: div zeta = 0, (sym grad zeta) B = 0}; A09's per-mode "strain system" is the same V(B) per Fourier mode.
Rigid motions are invisible in P1's formulation (metric in adapted coordinates is isometry invariant).

## Results
R1 (turning.py, exact mod 67108859). Seed A at Z0 = 0 (b_t = B.grad|B|^2 = 0, up-down symmetric turning point):
  N=5 proj [1,3,3,3,3,8] (vs generic [2,2,2,2,2,7]); N=6 rank 163 (generic), proj 0 below degree 6; N=7 same.
  So A09's turning-point factor (I^2-I*^2, strain per-mode, degree 6) does NOT show in P1's 3D rank at N=6.
R2 (scan_inv.py, f0 over all of F_101, seed A, N=6): generic rank 163; J.B = 0 points (f0=19,82) have GENERIC
  rank (so J.B=0 with C!=0 is not exceptional here); rank 162 at f0=48,53 with one extra kernel vector at degree
  N-1=5 (P still holds); no simple invariant (b,b_t,b_tt,E,F,derivs,C,C_p,p',J.B) vanishes there.

R3 (gs_seed.py: GENERAL axisymmetric jets, arbitrary p(Psi), F(Psi), Cauchy data f(sigma), g(sigma) at Z=Z0,
  GS solved as Phi_ZZ = -4 sigma Phi_ss - sigma p' - FF' in sigma=R^2; checks: reproduces P1 seed A exactly, Ricci
  numerators vanish at random data). gs_random.py (mod 67108859): random GS jets, random jets forced to b_t = 0
  (turning point WITHOUT reflection symmetry) and to J.B = 0 (C != 0): all generic, N=5 [2,2,2,2,2,7], N=6 rank 163,
  N=7 rank 235, kernel only at top degree. => In P1's 3D formulation A09's factors I^2-I*^2 (turning) and J.B=0 are
  NOT exceptional; only C = 0 is (P1 R11).
R4 (topblock.py): the accident is a SUB-PRINCIPAL phenomenon: the top block Q_N (cols of degree N-1, N; rows of the
  two top degrees) has kernel 6 instead of 5 for every N = 4..7 at the accident (f0=48 mod 101, seed A), 5 at
  f0=47. Q_4 is 61x50, depends only on the 3-jet of the background. Accident vector: degree N-1 for every N.
R5 (gs_scan.py, f0 over F_101, two random GS jets): accidents at 4 resp. 1 pairs +-f0 (rank 162, extra at degree 5,
  P holds); b = 0 mod p artefact (rank 41) still has zero 0-jet projection. No P failure anywhere.

## Next
- identify the rank-162 "accident" locus (degree N-1 extra vector); check P and N=7 there.
- generic (non up-down symmetric) turning points: need a general GS seed builder (gs_seed.py).
