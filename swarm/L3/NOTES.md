# L3 NOTES (lead 3: local rigidity at every symmetric seed)

STATUS (13 Nov, final for this instance): theorem_all_seeds.md: Theorem B (open-closed with exceptional set, proved),
Cor B1/B2 (no gluing / no branching off the non-regular set), Prop C (accident jets locally regular under 2
checkable conditions, proved), evidence table, gaps G1-G3. Main findings: in P1's 3D formulation A09's exceptional
factors (turning points, J.B=0) are NOT exceptional; the only rank drops at symmetric jets (C != 0) are a real
sub-principal 'accident' hypersurface (xi_P mode, affine in the 2-jet of B) and grad(p+B^2/2) = 0 (codim 2); P holds
at all of them. Open: G1 universality (evidence only), G2(i) syzygy structure on solution jets.
A09's per-mode factor itself was NOT reproduced (not needed: P1's criterion does not see it; A09's turning-point
rank loss is truncation freedom of the per-mode strain truncation).
Machinery = P1's (imported from swarm/P1 by path, read-only) + gs_seed.py (general GS jets) + fser.py (float).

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

R6 (accident_vec.py, mod 101): the accident vector's leading part is r (xi.x)^(N-1) with xi = the REAL characteristic
  covector xi_P = proj of dP (P = p + b/2 total pressure) on the annihilator of B: in adapted coordinates
  xi_P ~ (2 b p' + b b_psi - b_t w) dpsi - b_t C ds (no dt part). Seen at all 5 accidents analysed (seed A f0=48;
  GS seed 1 f0=6,14,26,29). At 2 of them xi_P is also isotropic (|xi_P|^2 = 0, complex only: real points need
  xi_P = 0, i.e. grad P = 0 for a symmetric equilibrium with C != 0, since grad P is orthogonal to K and B.K = C);
  the other 3 are not isotropic: a sub-principal resonance of the xi_P mode (Lemma S's chi = (a.x)^(N+2) mode,
  in V(B) language zeta ~ phi(n.x) binormal). Accidents are N-independent (dim ker Q_N = 6 for N = 4..8 at
  GS seed 1, f0 = 6, 14, 26, 29; topblock_gs.py).
R7 (fser.py float versions of Ser/gs_seed/build_matrix; real_accident.py): REAL accidents exist. Random real GS data,
  f0 scanned: family 2 has s6/s7 of the top block Q_4 = 2e-12 at f0 = +-4.040334 (gap 5 orders), families 0, 1, 3:
  minima 0.2-0.5 (no real accident in f0). So the accident set has real codim-1 points in Sym; at a real
  symmetric equilibrium it is (generically) a surface. Float sanity: Q_4 has exactly 5 zero s.v. (1e-16 vs 7e-5).
R8 (gs_random.py mode crit, mod 67108859): at grad P = 0 (P = p + B^2/2; there xi_P = 0, the real points of the
  isotropic accident), rank drops a lot (N=6: 157, kernel 11) but P STILL holds: proj [0,0,0,0,0,2,11]; same for
  N = 5..8. For a symmetric equilibrium with C != 0, grad P = 0 <=> a_perp = 0 (grad P = B.grad B is orthogonal to
  K, and B.K = C != 0), generically isolated points of the orbit plane = circles: codim 2, cannot separate.
R9 (g2check.py, exact mod 67108859; output g2check_s5.txt): Q_4 is affine in the third-order Cauchy data (g_2 =
  Psi_{Z sigma sigma}-coefficient, f_3, p'') and independent of fourth-order data. Along g_2 a fixed 45-minor of Q_4 is
  of DEGREE 1: exactly one accident value (t* = 26984797), so on Sym the accident set is a graph (smooth hypersurface,
  real). At t*: rank M_6 = 162, dim ker [[M0,0],[M1,M0]] = 11 = 6 + 5, i.e. m = 1 (Prop C (ii) holds there).
  Prop C (i) (A smooth hypersurface of Sol, not just of Sym) remains open: needs the square/syzygy structure on Sol.
SUMMARY of exceptional behaviour at symmetric jets (C != 0, b, E != 0): rank 163 except on the accident
  hypersurface A (mu_P = 0: sub-principal resonance of the xi_P mode) and at grad P = 0; P (zero 0-jet) holds at
  EVERY jet tested (about 600 seeds incl. P1's). Turning points and J.B = 0 are not exceptional.

## Next (for a successor)
- G2(i): prove the 68 left-kernel vectors of Q_6 / M_6 are uniform syzygies on Sol (linearised Bianchi identity in
  P1's normal form; count 3 C(N,3) + 8 C(N-4,2) = 30, 68, 129 at N = 5, 6, 7 fits the data); then A within Sol is
  {det of a square matrix = 0}, smooth (affine in the 2-jet of B), and Prop C applies at every accident with m = 1.
- G2(ii) universally: m = 1 at every accident (here: one exact sample).
- G1: helical and translation seeds (P1 seed_helical.py, transl_seed.py), scans of Z0 and Cauchy data; isodynamic-type
  points (b_t = b_tt = 0 at x0).
- A closed form of the accident scalar mu_P (affine in the 2-jet of B, coefficient from the 1-jet): sub-principal
  transport coefficient of the xi_P mode; would make G1 for the top block a hand proof.
