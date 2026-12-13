STATUS 11:56 | now: adversarial second pass over proof.md (sections 4.2, 5.3, 9, 11) | since last: exact check of (E) passed (checks/check_E.txt); Lemma 2.4 hypothesis fixed; Theorem A''' and smooth-outer remark added | next: fix what the pass finds; final result.md; sync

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

## Dead ends / cautions

- Do not claim h=0 on rational tori from a pressure gradient: transport gives only B(h)=0 (I had written this in smooth.md and removed it).
- (E) on a single QS torus does not hold pointwise (the mixed component contains the normal derivative of ds(X)); it needs an open shell
  or tori accumulating at a regular torus outside Z. That is why Theorem A' is stated only when not all lines are closed.
- Symbolic `simplify` of the E-form for ABC fields is too slow; use jets.

## Next steps if time remains

1. Second pass over proof.md: Lemma 2.4, section 4.2, section 5.3, Lemma 3.4.
2. Theorem A' with closed lines (needs (E) from discrete tori).
3. Smooth extension problem X: nothing proved.
