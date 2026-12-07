STATUS 00:56 | now: finished. result.md final: Theorem proved for all constants with delta!=0 (Props 1-4 with (K3) and rows R0,R1,R3,R5; Prop 6 field-only via the boundary t=infinity); `cd work && sh run_all.sh`: 26 scripts, 0 failures; appendices A, B = two older rows-based proofs of the last step; section 9 = leads (parabola-bundle normal form for types (b),(c); delta=0 open) | since last: stored output of explore_tinf.sing; wording fixes | next: nothing owed (INBOX empty at every check)

## Log
- 22:50 five families from invariance of boundary components (Prop 1).
- 23:05 second-order analysis at a!=0 directions: B = {Phi=0}, constants special.
- 23:20 family (a): leading forms of R3,R5 in weights (a,s,m,e)=(1,1,2,3) give c+d=0 on B: contradiction.
- 23:25 families (b),(c): coordinates r2 resp. s2; leading form v^j*Lam; second order gives Theta; ODE with no algebraic solutions; sub-regimes v^2~a^3, v^3~a^4 give 96u^2+104u-81=0; lambda=-1/2 via a in L and delta!=0.
- 23:30 omF=4: second order gives only lFG=-2omG.
- 23:41 result.md v1 (statement proved outside an exceptional set E of constants).
- 23:52 tangency of zeta (order a^0 of D on K_B) to B: dir_tan.sing -> unit ideal for (E1), (E2), both directions; sanity checks (rows 3, 6 on B) OK.
- 23:54 dir_tan_gen.sing (general k): tangency fails unless X(y)==0 (k=1/32, omG=lGG=0), an artefact of the parametrisation; consistent.
- 23:55 omF=4 by hand: m0 = -2 sig - r s0 from tangency, xi m0 = m0 + n0 => 4 dl = -2 dl; or (beta=gamma) s0=0 => c+d, cd constant.
- 00:02 result.md v2 (complete proof for delta!=0).
- 00:03 check_point.sing: direct substitution at one rational point of B, constants (E1): rows 3..7 hold at 2nd order, zeta(Phi_1) != 0.
- 00:05 check_branch.sing / check_branch2.sing: (3.1),(3.2), Theta, the quadratic, and the type-(a) identity re-derived by direct substitution of branches: all 0.
- 00:07 check_misc.sing: Lemma 2 (beta_m) and the omF=4 formulas s0, n0 by direct substitution: all 0.
- 00:08 dir_tan_deg.sing: degenerate case X==0 (k=1/32, omG=lGG=0, B={Y=2}): unit ideal. Second route for 64k!=1 complete.
- 00:09 check_point2.sing: m5 = minor of rows 1,2,3,6; vanishes on Phi_1=0 (generic constants), not elsewhere.
- 00:11 check_point3.sing ((E2) point check), 00:13 check_point_dir2.sing (direction 2, (E1)): pass.
- 00:14 check_branch_c.sing (type (c) by direct substitution): pass.
- 00:18 check_tinf.sing: Cramer solution (u0,v0,e1) regular at 1/t=0; limits dl*omG/(2c)+2d, -dl*omG/(2d)+2c, k*dl/(2cd). Hand proof: tangency at t=inf => B={d*x=k1}; with Phi_i=0 => kappa=1/32, contradiction with Prop 5.

- 00:22 result.md restructured: main line = Lemma 5 (Cramer solution of rows 0,1,2, regular at t=inf) + Prop 6 (Step A by hand: delta*(x F_x - d F_d)=0 => B=B_k1; Step B exact). Old Prop 5 (minors, (E1)/(E2)) is now Appendix A (Props A1, A2).
- 00:23 dir_tan_Bk.sing: 29 conditions on B_k1 generate (k1*dl, k1^2); saturated by k1: 1 (both directions). dir_tan_B0.sing: B_0={Y=2}: unit ideal (both directions).
- 00:24 check_point4.sing: direct substitution at points of B_k1 (k1=2/7) and B_0: tangency expressions non-zero.
- 00:26 run_all.sh: all 22 scripts, 0 lines with FAIL/NOT. INBOX.md empty.

- 00:30 Step B (k1!=0) by hand from the limit values of u0,v0 at t=inf (check_tinf.sing; confirmed by check_point5.sing): constant term kappa*delta = 0. B_0: coefficient -2286144*delta.
- 00:36 Better: tangency on B_k1 gives s0 = -(Y/2) tau0; the a^1-coefficient of Du+Dv = 2A-u^2-v^2 (field only) gives xi s0 = -(1/2+Y) s0 + Y tau0 + 2 alpha_a + 2 Y alpha_u; inserting: Xi = 0 on B_k1; limit at t=inf => dl*omG = 4k1 = -4k1; on B_0 the t^1-coefficient is -+dl/2. check_s0.sing confirms.
- 00:38 check_ode.sing: a^2-coefficient of D(eta)=E on the line: linear part as computed by hand from D_v(eta); b_E has t-degree 0. So (s0,m0,e1) satisfy xi w = M w + b with M0 eigenvalues -1/2, 1, 5/2 => exponents 1/4, -1/2, -5/4 at t=inf => u0,v0 = O(t^(1/4)) (Lemma 6) => Step A without rows. The limits predicted by this system agree with the rows-based limits (check_tinf.sing) in both directions.
- 00:43 result.md v5: sections 5-6 field-only; old sections 5-6 -> Appendix A; old Appendix A -> Appendix B. Earlier versions of result.md: work/out/old_versions/ (superseded; not part of the result).

- 00:45 check_lemma5.sing: (5.1) verified mechanically from rows/field.txt with symbolic xi g, zeta g: all differences 0, both directions. check_s0.sing (3): derivation of Xi: 0. run_all.sh: 26 scripts, 0 FAIL/NOT. INBOX.md empty.

- 00:47 Remark after Prop 6: for omF=4 the field equation xi s0 = -s0/2 + 2 alpha_a reproduces exactly the rows-based s_00, s_-1 and the compatibility lFG=-2omG (s_-2=0).
- 00:49 explore_typeb.sing (exploration): on type (b), D(eta)=E with eta=rho-A gives a field-only relation G(a,v)=0, deg 3 in a, 2 in v; top part -(1/4) v (Lam2 a^2 - 8d(1+2lam) v).
- 00:51 explore_typeb2/3.sing: remainder of DG mod G in v; conditions for invariance of {G=0} generate (2*lam+1), also with symbolic constants. Recorded in result.md section 9 as a lead (parabola bundle); not part of the proof.

- 00:55 explore_delta0.sing / explore_delta0b.sing (delta=0, exploration): Z={c=d,u=v,eta=0} is D-invariant; candidate u=v=u0(t,c) rational, omF=4: a^1-coefficient vanishes (confirms (5.1) line 1 once more), a^0-coefficient never vanishes => not a counterexample. Status of delta=0 unknown.

## Reduction (hand proof, to be written in result.md)
hD extends to the velocity compactification, tangent to {h=0}; restricted to boundary it is D_v of (K3)(2).
Each component Sigma of closure(S) at h=0 that dominates B is D_v-invariant and finite over B =>
 (a) Sigma at (a:u:v)=(0:1:-1), eta=0  => B = {F(t,cd)=0}
 (b) Sigma at (0:0:1), eta=0 (conic 1)  => B = {F(t,c)=0}
 (c) Sigma at (0:1:0), eta=0 (conic 2)  => B = {F(t,d)=0}
 (d) Sigma at (1:Y:0)                   => B = {F(d, c-k/(2td))=0}, k=(omF-4)/12
 (e) Sigma at (1:0:Y)                   => B = {F(c, d-k/(2tc))=0}
