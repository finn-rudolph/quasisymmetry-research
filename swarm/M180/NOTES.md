STATUS 11:17 | now: writing proof.md for Theorem A (real-analytic filling + angular shell => rotation; no exceptional case found) | since last: found arguments for all three stopping points of the brief (transverse bands, closed-line core, rank<=1) | next: exact checks of identity (E) and of the rank-one formulas, then smooth case (B), result.md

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
