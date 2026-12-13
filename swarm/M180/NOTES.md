STATUS 12:35 | now: done; result.md final, all runs finished, nothing pending | since last: harmonic2.py (second harmonic not marginal at P*, numerical); toroidal count; closed-line no-foliation remark | next: referee Theorem A (see result.md, next lanes)

# M180 notes

Started 10:56, deadline 14:56 (workstation time).

## Skeleton of the analytic proof (details: proof.md)

Notation: F=|B|^2, Bt=B/F (Boozer-time field), Ft_0=F, Ft_{k+1}=Bt(Ft_k), D=span{dFt_k}, waveform W(x)(tau)=F(flow_tau x).

1. rank D <= 2 on the shell (K in kernel) => on U (identity theorem). D and N=ker D are B-invariant.
2. Resonant open sub-band => azimuthal vacuum there [b018fce0] => rotation on U. So assume w_s != 0 on a dense open set.
3. Dichotomy by analyticity of return maps: (I) irrational tori dense in (0,s_*), or (II) iota = p/q on all of U.
4. Rank one (all minors 2x2 vanish): F=phi(theta), Bt(theta)=1, d theta closed analytic on U.
   - constant p: gamma=B^flat-d theta is Bt-invariant, kills B; curvature of lines = -phi'(theta) gamma^sharp/(2 phi).
     A zero of gamma gives a straight complete bounded line: impossible. On the disk {theta=const} inside a shell torus,
     B^flat restricted is nowhere zero and has constant pairing A with the boundary tangent K: Poincare-Hopf contradiction.
   - nonconstant p: (II) impossible because all periods are equal (dT = P' * time * ds); (I): every irrational torus is
     QS directly from theta, so filling theorem => F constant on the axis, contradiction.
5. Rank two, (I): irrational torus not in Z=Z_1 u Z_par is tangent to N or transverse everywhere. Transverse => band of
   conjugate tori with the same image of (Ft_i,Ft_j), open; band cannot end (Sard on the end torus) and cannot reach the
   axis (image of a curve is null). Tangent => K_1 = N/mu(N) has constant Boozer components => QS. Lemma F (finitely many
   tori inside a proper analytic set) => all small tori QS, one helicity => filling theorem [9bf982ee] => rotation.
6. Rank two, (II) or nonconstant p: identity (E): a dbeta = da ^ beta for X=grad Ft_i x grad Ft_j, a=B.X, beta=i_X i_B Omega;
   true on the shell (A, Psi flux functions), hence on U. On analytic invariant tori tangent to N it gives the Boozer form.
   - nonconstant p: tori are p-levels near the axis.
   - constant p, closed lines: circle action of Bt (common period T); invariant polynomials in Fourier coefficients of
     the waveform give an analytic first integral m, constant on shell tori; descent through nested Jordan curves in the
     orbit disk gives a strict extremum = closed line Gamma' with nested analytic tori; filling theorem around Gamma'.
7. Extension: [R,B]=0 on an open set => on U.


## Log

- 11:17 skeleton found; all three stopping points of the brief close (Lemma 2.4; (E) + first integral + elliptic line Gamma'; index argument).
- 11:22 proof.md written. 11:26 first check script (sympy simplify on trig expressions) did not finish in 10 min; it ran under
  `swarm/sw run` and was left to its timeout. Replaced by exact jets over Q at rational sin/cos points (checks/check_E.py).
- 11:39 Theorem A' (accumulation, non-closed-line case) added as proof.md section 9; smooth.md and result.md written.

- 11:41 exact check of (E) by rational jets finished (exit 0): holds on a symmetric Beltrami field, fails on a symmetric
  non-equilibrium (rank condition holds there) and on ABC (2,3,5). Exact at 6 sample points, not symbolic. checks/check_E.txt.
- 11:45 gap found in my own Lemma 2.4: "{r=2} is open" needs r<=2 on the region. Hypothesis added (Theorem A and Prop 2.5 have it).
- 11:52 proof.md section 10 (analyticity only needed on V_{s_c}, s_c>s_1; rest by [22ddbfcd]) and section 11 (Theorem A''':
  with a pressure gradient no interior foliation is needed; outline, one pass).

- 12:00 second adversarial pass over proof.md sections 0-6, 9, 11 and the three black-box facts ([9bf982ee] allows phases
  supplied separately, rational plateaus, singular core label; [5a3f3149] gives constant core strength; [b018fce0] needs the
  open resonant interval). No new gap found.
- 12:08 checks/newcomb.py: first variation of a cylindrical equilibrium, one mode, reduces exactly to Newcomb's equation
  (f xi')' = g xi with Freidberg's f, g; radial row = +(1/r)[...]. My first version had the wrong overall sign in the
  comparison (printed MISMATCH); the coefficient comparison then matched. k = 0 case added. Exit 0.
- 12:10 checks/flat_mode.py (numerical): shearless resonance of mode (1,-1) at r_s = 1 with p0'(r_s) > 0; shooting from the
  axis, bisect on the pressure amplitude P: P* = -1.8637487. Marginal solution follows the flat Liouville-Green branch
  (deviation of xi'/xi about 8.1 t^2, 0.49 % at t = 0.025). First verdict rule (3 % on a fixed window) failed at the
  outermost point (3.47 %); replaced by a convergence test after seeing the output; both printed. Exit 0 with the new rule.
- 12:19 checks/helical_gs.py (exact): helical Grad-Shafranov form for Proposition X2. Exit 0.
- 12:23 checks/flat_mode_ff.py, first family (force-free, k = -1, P >= -60): no sign change, FAIL (kept as
  flat_mode_ff_first.txt). checks/explore_ff.py: zero counts over families; sign changes for k = -0.2, -0.5 and k = -1
  (P between -80 and -160), only with the narrow bump (0.5, 0.12).
- 12:24 flat_mode_ff.py, k = -1/2: P* = -14.828180753; solution decays into r_s, but the pre-set rule (deviation from
  first-order Liouville-Green below 2 % at t = 0.01) is NOT met: 9.9 %, decreasing (26, 17, 10 % at t = 0.02, 0.015, 0.01).
  First-order LG converges like sqrt(t) here. Exit 1.
- 12:25 checks/flat_match.py (rule fixed before the first run): flat branch integrated away from r_s (dominant in that
  direction, two starts) against the axis-regular solution at P*. Agreement of xi'/xi: pressure 1e-13 (t = 0.10),
  4e-11 (0.05); force-free 7e-11, 5e-9. PASS, exit 0.
- 12:35 checks/harmonic2.py (numerical, rule fixed before the run): second harmonic not marginal at P* in both examples. Exit 0.
- smooth.md 4.1: Proposition X1 (no flat one-sided first variation through simple resonances; with shear none at all;
  at order >= 2 with p0' != 0 iff p0' > 0), example, Proposition X2 (one helicity: cylindrical down to the first resonance).

## Dead ends / cautions

- Do not claim h=0 on rational tori from a pressure gradient: transport gives only B(h)=0 (I had written this in smooth.md and removed it).
- (E) on a single QS torus does not hold pointwise (the mixed component contains the normal derivative of ds(X)); it needs an open shell
  or tori accumulating at a regular torus outside Z. That is why Theorem A' is stated only when not all lines are closed.
- Symbolic `simplify` of the E-form for ABC fields is too slow; use jets.

- The cylinder results are first order (X1, example) or need a second symmetry (X2). They say nothing exact about R^3.
  The flat first variation keeps a helical symmetry; do not call it a counterexample.
- A numerical nonlinear solve cannot distinguish flat from tiny; only asymptotics at the singular point count.
- Do not carry the cylinder mechanism to a torus as a one-parameter bifurcation. Count (heuristic, 12:33): flat-at-surface
  solutions form one line (resonant harmonic's flat branch, sidebands slaved by zero Cauchy data); interior regularity is
  one condition per coupled poloidal harmonic. Cylinder: M = 1. Torus: M = infinity, overdetermined (Schiffer type).
- Comparing with the first-order Liouville-Green form is a weak test at a triple zero (expansion parameter about
  3.6 sqrt(t)); integrate the recessive branch away from the singular point and match instead.
- Force-free families with mu between 0 and mu_s (no twist reversal) are Newcomb-stable for m = 1 in the scans: g > 0
  there (g = r^3 Bz^2 (1-mu)(3 + mu + r^2 (1-mu))/K^2 for k = -1). A marginal mode needed strong twist reversal.

## Next steps if time remains

1. Theorem A' with closed lines (needs (E) from discrete tori).
2. Problem X: second and third order of the helical continuation at the shearless resonance (forced Newcomb equations);
   toroidal first order at a shearless q = m/n surface.
3. Seed problem S: a smooth force-free band of closed lines, quasisymmetric with lambda varying along the tori.
