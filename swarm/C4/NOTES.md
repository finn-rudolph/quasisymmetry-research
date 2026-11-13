# C4 NOTES (symmetry field first)

## FINAL SUMMARY (11-12 23:50; lane closed by the orchestrator, nothing running)

Outcome: no non-Killing symmetry field u on a toroidal shell was found, with or without force balance. No proof of
nonexistence either. What is established, by evidence level:

PROVED BY HAND (proofs in `lemmas.md`)
- L1  S B = (C'-D)/2 grad p  (README starred fact is true).
- L2  u~ = k(p) u with k'/k = (D-C')/C gives S~ B = 0: weak QS + force balance + C != 0 is Burby's strong QS
      (L_u B^flat = 0) plus ONE scalar condition (lambda in J = lambda u - C' B is a flux function).
- L6  closed u-orbits: u~ = T(p) u is a circle action preserving volume, B and B^flat, also for C = 0 (then D = 0).
- L7  if J.B != 0: B^flat is a contact form, Reeb field J/(J.B), and u = (C J + B x grad C)/(J.B) (strict contact
      field of the Hamiltonian C). u is algebraic in the 1-jets of (B, C).
- D1/D4  u = Omega(psi) x (Killing on each leaf) and u = xi + w zeta (two Killing fields) are never toroidal:
      only u = k(psi) xi, or spheres / coaxial cylinders / open lines.
- D2  straight field lines + force balance: isodynamic or grad p = 0.
- D3  Killing shears exp(k zeta) preserve force balance, but every admissible seed is vacuum or has straight lines.

SYMBOLIC, EXACT (`verify_families.py`): explicit NON-KILLING strong quasisymmetries without force balance
(div B = div u = 0, [u,B] = 0, S_u B = 0, S_u != 0, |B| varying on the surfaces, no Euclidean symmetry of B):
  P1'  chi = x - Gam(y), psi = z - f(chi), B = k(psi)(Gam'(y),1,0),            u = (1,0,f'(chi))
  P1   chi = Phi(r) - theta, psi = z - f(chi), B = k(psi) zhat x grad chi,     u = (-y,x,-f'(chi))
  P2   eta = z - Lam(r), psi = theta - K(eta), B = F(psi)(e_r + Lam'(r) zhat)/r, u = zhat + K'(eta)(-y,x,0)
  So Burby et al.'s local question (does a non-Killing admissible u exist?) has the answer yes; refereed by P1.
  Why force balance removes each: P1' has (J x B) x grad psi = -k^2 Gam''(Gam',1,0) (symbolic), so Gam'' = 0,
  straight lines; P1: J x B = -k k'|grad chi|^2 grad psi - k^2 Lap(chi) grad chi needs chi harmonic and |grad chi|^2
  a function of psi = z - f(chi), hence constant: a uniform direction (by hand); P2: C = u.B = F Lam'/r is a flux function only for
  Lam' = c r, and then the z-symmetric seed needs A''(theta) = 0, vacuum (by hand). None is toroidal: field lines
  are planar translates, spirals or meridional curves, flux surfaces are graphs or helicoids. All have J.B = 0.

EXACT MOD p (two primes, `linV_exact.py` + `linV_modp.py`) and float SVD (`linV.py`): rigidity of strong QS
WITHOUT force balance at Killing seeds. V(b) = {v : div v = 0, S_v b = 0} (the linearisation in u; every strong-QS
u lies in V(b) of its own field) has d(K) = 6 = Killing for K = 1..6 at prolongation order N = 8 for generic
axisymmetric (C(s,z) generic or constant), helical and translation seeds; N = 7 still gives 8. C = 0 (poloidal
seed): 7,9,10,11,12,13 = k(psi) xi plus one extra. Since the rank condition is open in the jet of b, any strong-QS
field whose direction field is jet-close to such a seed at a point is Killing there (nonlinear, no force balance;
same mechanism as P1's Theorem A, which has force balance). NOT rigorous over Q: the exact rational reduction
agreed at N = 5 but did not finish at N = 8.

NUMERICAL ONLY
- R4  toroidal strong QS without force balance (Burby's admissibility problem on a shell), doubly periodic maps,
      Fourier modes |j|,|k| <= 2, 799 mode subsets, Taylor degree 2 in r: 984 converged solutions, all Killing
      (`dp_strong.py`, `dps_J2K2_n2_flux.txt`). Variant with C not a flux function: stopped after 71 subsets,
      53 converged, all Killing (`dps_J2K2_n2_free.txt`).
- R3  linearised strong QS (unknowns dB, du; `lin_strongqs.py`): Killing component = two functions of two
      variables (d = K^2+4K+9, N = 10, clean); at P1' growth linear in K (thin component), N = 10 not converged.
- R5  flexible-locus map below (`linV_special.py`, N = 8 floats).
- `lin_pinch.py` (poor SVD gap) and `burby_search.py` (LM does not converge) are inconclusive.

FLEXIBLE LOCUS = fields b with a non-Killing v, div v = 0, S_v b = 0 (P1's case (b) for a counterexample)
  rigid (V = Killing):   generic Killing-symmetric b with C != 0; random quadratic field; b(r) spiral with b_r != 0
  flexible, by formula:  b perp a Killing zeta and tangent to zeta-invariant surfaces k = const   -> v = k zeta
                         b = const (v = (-z grad h + grad^perp chi, h), h harmonic); b radial (v = r w, w on S^2)
                         b tangent to coaxial cylinders, b = b(r)  -> v = f(r) xi_rot + h(r) zhat, f' r b_th + h' b_z = 0
                         b = meridians of concentric spheres with axis n(r)  -> v = omega(r) x x, omega' || n
                         b = (0, sin a(x), cos a(x))  -> contact fields u_c (a'' = 0: a function of two variables)
  flexible, numerically: screw-pinch direction d = 8,10,11,12,13,14; sheared straight d = 8,13,18,24,31,39 (a''=0)
                         and 8,12,15,18,21 (a''!=0); poloidal axisymmetric d = 7,9,10,11,12,13
  A QS solution needs more: a non-Killing v COMMUTING with b. Every known case has b.curl b = 0 (P1, P2, poloidal),
  or kappa = 0 (pinch), or div b = 0 (screw pinch, isodynamic).

OPEN, and the first step for whoever resumes
- Conjecture T: strong QS with b.curl b != 0, kappa != 0 and div b != 0 (the generic class of the target) is
  Killing. First step: in that class (b, nu = (b x kappa)/(b.curl b), u) is a u-invariant frame and only
  P = |nu|^2, Q = nu.u depend on s; write the six flatness equations for (P,Q) in this frame and eliminate
  (the same tower P1 runs in coordinates). Alternatively compute the structure functions of the metric-free frame
  (b, nu, [b,nu]): u exists iff they have rank <= 2.
- Classify the flexible Killing seeds per toroidal mode n (4 first-order PDEs in (R,Z) for 3 unknowns); known:
  C = 0 and b0(r). This is the complete list of possible bifurcation points of the symmetric family.
- A statement rigorous over Q for the N = 8 rank needs rational kernel certificates (17 kernel vectors with zero
  1-jet), or P1's symbol-lemma argument transplanted to Cartesian jets.

Files: lemmas.md (proofs), verify_families.py, linV.py, linV_exact.py, linV_modp.py, linV_special.py,
lin_strongqs.py (+ lin_strongqs_N10.txt), lin_pinch.py, dp_strong.py, dp_full.py (written, never run),
dp_solver_c5.py (snapshot of C5's solver), burby_search.py, dps_J2K2_n2_*.txt.

---- chronological notes below ----

Status (11-12 23:30, after 2nd restart): lemmas L1-L7 by hand; R1 confirmed exact mod p; non-Killing local families
P1/P2 (symbolic) but none toroidal and none with force balance; toroidal strong-QS enumeration without force balance
finished: only Killing. Next steps at the bottom.

## Conventions
u = (C B + grad p x B)/B^2, J = curl B = -u - D B, S = sym(grad u), B x u = grad p.

## Lemmas (proved by hand, short)
L1. L_u B^flat = i_u dB^flat + d(u.B) = (J x u) + grad C = (C' - D) grad p ; and L_u B^flat = 2 S B + [u,B]^flat
    with [u,B] = 0. Hence S B = (C'-D)/2 grad p.   (README starred fact: TRUE.)
    Check on axisymmetric GS field: u = -p'(psi) xi, C = -F p', D = -F' (per unit psi), both sides = -F p''/2 grad psi.
L2. (relabelling) For any k(p), u~ = k u is again a symmetry field (div-free, commutes with B, u~.grad|B| = 0),
    and S~ B = [k (C'-D) + k' C]/2 grad p. So if C != 0, k = exp(int (D-C')/C dp) gives S~ B = 0:
    weak QS + MHS  ==>  strong QS (Burby et al. definition) for the rescaled field u~, flux label psi with
    dpsi = k dp, C~ = k C, and J = lambda u~ + C~'(psi) B with lambda = -dp/dpsi a FLUX FUNCTION.
    If the u-orbits are closed with period T(p), k = T (README: D = (C T)'/T).
L3. Strong QS alone (no force balance), with C = u.B a flux function: J = lambda u + C'(psi) B with lambda
    u-invariant; J x B = -lambda grad psi. MHS is exactly the ONE extra scalar condition B.grad(lambda) = 0.
    (Lagrangian form: x(psi,s,t), x_s = u, x_t = B, det = 1, x_t.x_t = E(psi,t), x_t.x_s = C(psi),
    x_t.x_psi = W(psi,t); lambda = W_t - E_psi. Four equations for three unknowns already without MHS.)
L4. Consequences of strong QS: the flow Phi_s of u preserves B, B^flat, volume, hence b, b^flat, curl b,
    div b, b.curl b, the curvature one-form kappa^flat = i_b d b^flat (not |kappa|: u.grad|kappa|^2 = -2 kappa.S.kappa),
    and J. S restricted to the surface normal n: S_nn = -u.grad ln|grad psi| = -S_tautau (tau = b x n).
    So u is Killing iff |grad psi| is u-invariant AND S_ntau = 0.
L5. If u and a Killing field xi are both symmetries (independent on a surface) then |B| is constant on the
    surface (isodynamic). So a non-isodynamic non-Killing solution has no Euclidean symmetry at all.

## Dead ends
D1. u = Omega(psi) x  (Killing on each flux surface, generator depending on the surface: differential
    rotation about varying axes / varying pitch). div u = 0 needs each surface invariant under Omega(psi) and
    Omega'(psi): Omega' prop Omega (then u = k(psi) xi, trivial) or the surfaces are spheres / circular cylinders /
    planes. On spheres the kernel of S is the tangential part of omega'(r), invariant under rotation about
    omega(r) only if omega' || omega. Dead (by hand).
D2. Straight field lines: force balance gives grad(p + B^2/2) || b. Either b.grad B = 0 (isodynamic, the sheared
    pinch class) or b is a normal congruence of parallel surfaces with P - p = A/((1-k1 d)^2 (1-k2 d)^2), which
    needs constant principal curvatures and then grad p = 0. Dead (by hand).

## Result R1 (numerical, N = 8; file linV.py)
Linearisation of strong QS (div B = div u = 0, [u,B] = 0, S_u B = 0; NO force balance) at a Killing seed (B0, xi):
delta u = v must lie in V(B0) = { v : div v = 0, S_v B0 = 0 } (4 linear first-order equations, 3 unknowns; only
the direction of B0 matters), and conversely every such v extends. Formal solution counts d(K) (K-jets, prolonged
to N = 8, SVD gaps 1e-5 vs 1e-15):
  axisymmetric B0 ~ xi x grad Psi + C xi, generic Psi(s,z), C(s,z):  d = 6 for K = 1..6  (Killing only)
  same with C const:                                                d = 6
  same with C = 0 (poloidal field):                                 d = 7, 9, 10, 11, 12, 13 (K=1..6): the
        k(psi) xi family (one function of one variable) plus ONE extra (cf. ppoloidal.py)
  helical generic, translation generic:                             d = 6
So: strong quasisymmetry is infinitesimally rigid at generic Killing-symmetric fields even WITHOUT force
balance. Non-Killing admissible u cannot be reached by first-order perturbation of a Killing one (C != 0).

## Result R2 (SYMBOLIC, exact; file verify_families.py): explicit NON-KILLING strong quasisymmetries
(admissible u in the sense of Burby et al. 2024; no force balance), |B| varying on the surfaces, arbitrary functions:
  P1' : chi = x - Gam(y), psi = z - f(chi), B = k(psi)(Gam'(y),1,0), u = (1,0,f'(chi)).
  P1  : chi = Phi(r) - theta, psi = z - f(chi), B = k(psi) zhat x grad chi, u = (-y, x, -f'(chi)).
  P2  : eta = z - Lam(r), psi = theta - K(eta), B = F(psi)(e_r + Lam'(r) zhat)/r, u = zhat + K'(eta)(-y,x,0).
All of div B, div u, [u,B], S_u B, u.grad psi, B.grad psi, u.grad|B|^2 vanish identically; S_u != 0.
(Flag bug fixed 23:50: the script now prints "all zero: True" for P1', P1, P2.)
Mechanism ("Killing shear"): Psi = exp(k zeta), zeta Killing, k zeta-invariant, preserves (volume, B0, B0^flat)
iff zeta.B0 = 0 and B0.grad k = 0; apply to a xi-symmetric B0, u = Psi_* xi. Needs the DIRECTION field b0 invariant
under two Killing fields xi, zeta with zeta perp b0: b0 = b0(r) (rotation+translation about one axis) or b0(x).
Not toroidal: field lines are helices/spirals/planar translates; flux surfaces are graphs or helicoids.
Force balance: P1' has (J x B) x grad psi = -k^2 Gam''(Gam',1,0): needs Gam''=0, straight lines. Dead for MHS.

## Result R3 (numerical; lin_strongqs.py, outputs lin_strongqs_N10.txt): linearised strong QS (unknowns dB, du)
Killing axisymmetric control, N=10: d(K) = K^2+4K+9 for K=2..8 (21,30,41,54,69,86,105): two functions of two
variables (psi(R,Z), C(R,Z)), clean.
P1' generic, N=10: d(K) = 6,16,28,36,39,43,49,57,65; low-K values still falling with N (N=7 gave 40,51,60 at
K=3,4,5), first differences 3,4 at K=3..5: looks like a few functions of ONE variable, i.e. the non-Killing
family P1' is a thin exceptional component, not part of a two-variable family. N=13 ran out of memory (jacfwd);
rerun chunked at N=12.

## Dead end D3 (by hand + symbolic): Killing shear applied to MHS seeds.
Psi = exp(k zeta) preserves (mu, B0, B0^flat), hence force balance, so a xi-symmetric MHS seed with b0 perp zeta,
B0.grad k = 0 would give non-Killing QS-MHS. But the seed must be B0 = B3 b0(r) (or b0(x)) and:
 zeta = zhat, xi = rotation: B0 = alpha(z)(e_r/r + gamma(r) e_theta): J x B has a grad chi component unless
   Lap chi = 0 and |grad chi| = fn(z): no.   Toroidal-field seeds B_theta(r,z) e_theta: shear Z0(r) is axisymmetric.
 zeta = rotation, xi = zhat or helical: B0 = beta(theta)(e_r + Lam'(r) zhat)/r, MHS only if vacuum (A'' = 0).
 two translations (P1'): (J x B) x grad psi = -k^2 Gam''(Gam',1,0) != 0 unless straight lines.
So no non-Killing QS-MHS from Killing shears; locally the only known non-Killing QS-MHS remains the isodynamic pinch.

## Lemma L6 (closed orbits => strong QS, also for C = 0)
If the u-orbits are closed with period T(p), u~ = T u has flow Phi_1 = id, and L_{u~} B^flat = [(C T)' - D T] dp;
integrating Phi_s^* over one period gives (C T)' = D T. So for toroidal QS (u-orbits closed) the rescaled field is
always strong: a CIRCLE ACTION preserving volume, B and B^flat. In particular C = 0 forces D = 0 (J.B = 0).

## Dead end D4 (by hand): u = xi + w zeta ("Killing shear", xi, zeta Killing, w a function).
S_u B = 0 iff zeta.B = 0 and B.grad w = 0; div u = 0 iff zeta.grad w = 0; then b || zeta x grad w is zeta-invariant
and [u,B] = 0 forces the line field of B to be xi-invariant too. So the line field is invariant under the Lie
algebra generated by xi, zeta: commuting pair about one axis (b = b(r): P1, P2, not toroidal; two rotations about
the same axis: u = (c+w) zeta, trivial) or so(3) (radial, straight lines). Nothing toroidal.

## Result R4 (numerical, finished 23:11; dp_strong.py, dps_J2K2_n2_flux.txt/.stdout.txt)
Toroidal strong QS WITHOUT force balance (Burby et al.'s admissibility problem on a toroidal shell): doubly
periodic maps x(r,s,c), u = x_s a circle action, conditions det=1, |bh|^2=beta(r,c), x_s.bh=chat(r), x_r.bh
s-independent; all 799 mode subsets with |j|,|k|<=2 and 3-5 mode pairs, Taylor degree 2 in r, 8 LM starts each:
262 subsets converge (984 converged starts, res<1e-10), ALL Killing (defect<1e-6); 0 non-Killing. Best residual of
non-converged subsets >= 1e-7. So dropping force balance does not create toroidal non-Killing solutions in this class.
(The junk C5 warns about, symmetric vacuum field + free surfaces, is my P1 with k'=0; it is not doubly periodic.)

## Result R1' (exact mod p; linV_exact.py builds the rational matrix, linV_modp.py reduces mod 2147483647 and
2147483629): at N=8 the axisymmetric seeds give d(K) = 6 for K=1..6 (generic C(s,z) and C const), and
d = 7,9,10,11,12,13 for C = 0, rank 472 resp. 465 of 480x495: identical to the float SVD. N=7 gives d=8 (rank 336
of 336x360), so N=8 is the first order at which the Killing count is reached. Exact rref over Q agrees at N=5
(16 s) but did not finish at N=8 in 55 min (stopped); a statement rigorous over Q would need rational kernel
certificates. Evidence level: exact mod two primes + float SVD with gap 1e-5/1e-15.

## Side results (numerical, weak)
- lin_pinch.py: linearised strong QS at the sheared pinch, N=9: d = 6,16,22,28,35,44,55,69 but the SVD gap is poor
  (2e-9/5e-11); second differences 0,1,2,2,3. Inconclusive (consistent with f(x,w) = one function of two variables).
- burby_search.py (LM on the strong-QS jet system from random starts, N=6): no convergence in 400 iterations
  (res 7e-7, 2e-6, crawling). Not pursued.
- By hand: for the straight sheared field e(x) = (0, sin a, cos a), u_c = c e - (c_w/a') xhat + (c_x/a' - l c_w) e_perp
  (contact field of c(x,w)) has [u_c, e] = 0 always and div u_c = c_w a''/a'^2: strong QS iff a'' = 0 (or c_w = 0).

## Lemma L7 (contact form; by hand, checked against J = lambda u - C' B)
Strong QS with twist J.B != 0: B^flat is a contact form with Reeb field J/(J.B), and L_u B^flat = 0 says that u is
the strict contact vector field of the Hamiltonian C = u.B:
      u = ( C J + B x grad C ) / (J.B),      J.grad C = 0.
Same for the unit field: u = ( c curl b + b x grad c ) / (b.curl b), c = C/|B|, (curl b).grad c = 0.
So in the twisted case u is ALGEBRAIC in the 1-jets of (b, c); Burby's system becomes: (curl b).grad c = 0,
[u_c, b] = 0, u_c.grad(b.curl b) = 0  (4 equations for the 3 functions b, c).
For ANY MHS equilibrium with J.B != 0 and any F(psi), u_F = (F J + F' B x grad psi)/(J.B) preserves B^flat;
QS is the statement that for F = C it also preserves B and the volume (iff u_F.grad(J.B) = 0 and [u_F,B] = 0).
Invariant frame in the generic twisted case: b, nu = (b x kappa)/(b.curl b) (= Reeb - b), u; all commute with u;
g(b,b)=1, g(b,nu)=0, g(b,u)=c invariant; only P = |nu|^2, Q = nu.u (and |u|^2 from the volume) depend on s.
All known non-Killing examples are degenerate here: P1, P2 are untwisted (J.B = 0, b perp a Killing field), the
sheared pinch is twisted but straight (kappa = 0, b = Reeb).
CONJECTURE T: strong QS with b.curl b != 0 and kappa != 0 (and b.grad(C/|B|) != 0) is Killing. Test: burby_search.py.

## Remark (nonlinear local rigidity from R1; P1 has the same idea in adapted coordinates)
For ANY strong-QS pair (B,u), u itself lies in V(b) = {v: div v = 0, S_v b = 0}. "V(b) = Killing at prolongation
order N" is an open condition on the N-jet of b (a rank condition) and it holds at generic Killing seeds (R1).
Hence: any C^8 strong-QS field whose direction field has an 8-jet (at some point) close to that of a generic
Killing-symmetric field has S_u = 0 there. No bifurcation of non-Killing solutions from generic symmetric ones,
fully nonlinear and without force balance (rigorous once linV_exact.py confirms the rank over Q).

## Result R5 (numerical N=8, linV_special.py): map of the flexible locus {b : V(b) larger than Killing}
  random quadratic field (no symmetry)                         d = 6            rigid
  b(r) spiral with radial part (rot + transl. invariant)      d = 6            rigid
  screw-pinch direction (0, b_theta(r), b_z(r)): twisted, curved   d = 8,10,11,12,13,14  flexible: v = f(r) xi_rot + h(r) zhat
        with f' r b_theta + h' b_z = 0 (one function of one variable) + 2 extra; v commutes with b, but then B is the
        isodynamic screw pinch (div b = 0)
  sheared straight e(x), a'' = 0                               d = 8,13,18,24,31,39  (one function of two variables)
  sheared straight e(x), a'' != 0                              d = 8,12,15,18,21     (functions of one variable)
P1's Theorem A leaves as possible counterexamples exactly the fields whose jets are all in this locus; for a QS
solution one needs moreover a non-Killing element COMMUTING with b. All known examples of that have one of:
b.curl b = 0 (P1, P2), kappa = 0 (pinch), div b = 0 (screw pinch). Target class: twist, curvature and div b all
nonzero; there (b, nu = (b x kappa)/(b.curl b), [b,nu]) is a canonical frame built without the metric, so the
symmetry algebra is at most 3-dimensional and u exists iff all structure functions of that frame have rank <= 2.
Proofs of L1, L2, L6, L7, D1, D4 are written out in lemmas.md.

## Next
- Conjecture T (twisted + curved strong QS is Killing): no evidence either way beyond R1/R4. A proof would settle
  the main problem for J.B != 0 without using force balance. P1/C6 work on the same statement with force balance.
- Variant runs of dp_strong.py: `free` (C not a flux function), |j|,|k|<=3 small subsets, Taylor degree 3.
- Classify the flexible Killing seeds (V(b0) larger than Killing): per toroidal mode n the system is 4 first-order
  PDEs in (R,Z) for 3 unknowns; known flexible ones: C = 0 and direction fields b0(r).
