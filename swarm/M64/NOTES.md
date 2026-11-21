Last updated 2026-11-21 15:36 by M64 (Claude Fable 5.2)

# M64 notes (exploration lane: U3 monomial pivots, U2 why stage 10)

Status: FINISHING. Both parts explored; `result.md` is complete (Sec. 0-11). All runs are finished, nothing is
running, no cluster request. A successor has nothing to resume; open ends and ideas are in `result.md` Sec. 7, 9, 10.
Time stamps in this file before 14:56 were guessed and ran ahead of the clock.

## Picture so far (hand derivations; evidence per item)

1. **The line model is the jet model in the gauge u := N / W** (N = grad F x grad G, W = N.B). Exact identities for
   every harmonic chi (`syz.py`, `runs/syz_d4.txt`, random chi of degree 4 without symmetry; exact):
   u.B = 1, u.grad F = 0;  W^2 [u, B] = T (B x grad F);  W^2 div u = -D;
   syzygy  (B x grad F).grad(T / W^2) = B.grad(D / W^2)   (M18's div[u,B] = -B.grad div u in this gauge).
   So T, D ARE the residuals of the witness system for the slaved u. New (not in the repository before).
2. **Unknowns** (from M25/M27's definitions m = u_c on the line, c_1 = conj(B_c) on the line, s = strain):
   nr_n = [x^n] u_z, ni_n = -[x^n] u_y, a_n + ni_n = -[x^n y] chi (M40 frame: x = symmetry line, z = axis;
   M31's (x, y, z) = M40's (x, z, -y)), s_(n-1) = [x^(n-1)] of the xy-strain = p_2 - n(n+1) p_0 / 2 for a stream
   psi = sum p_b x^(n+1-b) y^b. Hence, at level n+1 (stage w = n+3), with M63's G = g(Im zeta^(n+1)),
   SH = s(Re zeta^(n+1)), SB = s(x^(n+1)), K = kk(Re zeta^n) + stream:
       d/da_n = -G/(n+1),   d/dni_n = (2 SB - SH - G)/(n+1),   d/ds_(n-1) = -2 (SH - SB)/(n(n+1)),   d/dnr_n = -K + ...
   a CONSTANT (parameter-free) change of basis. Invisible direction: (2h+s) G - s SH = (n+1) [n s d/ds_(n-1)
   - 2h d/da_n - s d/dni_n]: exactly the prior check's dependent column (w-3) s0 [s_(w-4)] = 2 h0 [a] + s0 [ni].
   Check on `prior/stageblocks.txt` (stage 10): with G = 2688 s R, SH = 2688 (2h+s) R, SB = -336 g X the three
   line columns a, ni, s6 are reproduced with R -> -u/336, X -> -v/336 (u = (-12,4,1), v = (-4,2,1) on
   D[1,0,5], D[3,0,3], D[5,0,1]): 3 non-trivial checks pass. Script to assert this for w = 5..10: `dict.py` (todo).
3. **Rows.** In the witness gauge (e_br = e_div = 0, u.B = 1 + eps) with E := d_z^2 eps: Delta E = d_z Phi_(w-4),
   T_(w-4) = W0 d_z E, D_(w-4) = 2 W0 d_y E (hand derivation). So T-rows of axis exponent j <-> Phi rows with
   z-exponent j+2, D-rows of axis exponent j <-> z-exponent j+1 (the shift seen in the prior check). For a column
   P(x,y) z of the jet model (G, SH, SB): D-rows D[i,0,l] = [x^i y^l] 2 W0 d_y E, Delta_2 E = P, E = 0 on the line
   (Dirichlet; because the dictionary matches u on the line). With E(x^N) = (x^(N+2) - Re zeta^(N+2))/((N+1)(N+2)),
   E(Re zeta^N) = y Im zeta^(N+1)/(2(N+1)): ratio of the level-l entries = (l+1)/2 = m for ALL N, l. This derives
   the factors 8m(h0+s0) + g0 (ni) and 8m(2h0+s0) + g0 (s) and 4m s0 (a) of the j = 0 D-rows for all stages.
4. **Redundant rows = the syzygy** (item 1). At stage w: #raw rows = 2 #P_(w-4)^odd - #c-jets; the syzygy gives
   #P_(w-5)^even relations modulo lower stages; the rest = number of z-type rows of Phi_(w-4):
   stage 5: 1, 6: 2-1 = 1, 7: 8-4 = 4, 8: 8-4 = 4, 9: 18-9 = 9, 10: 18-9 = 9, 11: 32-16 = 16. Matches M63's z-type
   row counts (1, 1, 4, 4, 9, 9, 16) and M51's "7 of 14 in I_9 + rank 5" (14 - 9 = 5). U6 (D[1,1,0] = h0 D[0,0,1])
   is the degree-1 part of the syzygy: the h0 comes from B_1 = grad(xy - h0 xz). To verify exactly (todo: `u6.py`).
5. Count check of CORE10's 14 + 4 pivots against the jet side: per stage the pivots are (stage 5: 1, 6: 1, 7: 4,
   8: 4, 9: 4, 10: 4) = min(z-type rows, 4): matches core10.log exactly (a2 | a3 | a4 ni4 nr4 ni3 | a5 ni5 nr5 s3 |
   a6 ni6 nr6 s4 | a7 ni7 nr7 s5).

## Done since (all exact over Q, (h0,g0,s0) symbolic; logs in runs/)
6. `dict.py` -> `runs/dict_L10.txt`: items 2-3 hold EXACTLY at stages 5-10 with NO fitted constant (W0 = 2 g0 read
   from the engine): a_(w-3), ni_(w-3), s_(w-4) occur only in the rows D[i,0,l], with coefficient
   (-1)^l 2 W0 [x^i y^l] d_y E(P), P = jet-side column under the constant dictionary; dependent column confirmed.
7. `dict2.py` -> `runs/dict2_L10.txt`: the row rule for all rows: Delta E = d_z Phi-column, E = 0 at the labels of the
   c-jet pivot rows and on the line; T[i,j,k] = (-1)^k (j+1) W0 [x^i y^k z^(j+1)] E, D[i,j,k] = (-1)^k 2 W0 (k+1)
   [x^i y^(k+1) z^j] E. The harmonic freedom of E has dimension #c-jets + 1 at every stage (the c-jets ARE the
   first-generation harmonic freedom). Checked: (K) d/dnr_n = -K - (n+1)(h+s)(d/dni - d/da) + (h+s) sig_n d/ds,
   sig_n = C(n-1,2) - 1 + n(n+1)/2: at w = 10 all 18 rows agree with M63's full K column (incl. alpha and q = 2 nr2);
   at w = 7..9 the c = 2 rows agree with the pivot 8h(w-3)(w-4)(w-5) Im zeta^(w-6). (X) the combination
   X0 = (w-3)[(w-4) s d/ds_(w-5) - 2h d/da_(w-4) - s d/dni_(w-4)] on the rows T[.,1,.], D[.,2,.] equals the E-rule
   image of (8/3) h s f_xxxy at stages 7, 8, 9, 10: M63's third-generation pivot is now exact over Q, second engine.
   In line coordinates the c = 3 rows carry s_(w-5) and ni_(w-4) with const h g (e.g. T[5,1,0]: 128 hg, 384 hg), so
   the line-model pivot of s_(w-5) is h0 g0^k and M63's h s is the normalisation X0 = 42 s d/ds5 + ... (lead of
   the brief confirmed).
8. `piv18.py`, `piv18_table.py` -> `runs/piv18_L10.txt`, `runs/piv18_table.txt`, `runs/piv18_L10.json`: instrumented
   replay of M43's elimination reproduces the 18 pivots, and every exponent vector equals
   (block entry or 2x2 minor) + sum_e d_e exp(pivot_e) - (stripped guard content): all 18 OK. Block entries used:
   a: s0 g0^k; ni: minor s0 g0^k / (s0 g0) -> g0^k; nr: h0 g0^k; s_(w-5) (and ni3 at stage 7): h0 g0^k on a T[.,1,.]
   row. E.g. a7v: (0,2,1) + (16,30,16) - (10,29,11) = (6,3,6).
9. U6 by hand from the syzygy (degree 1 and 2 parts): D[1,1,0] = h0 D[0,0,1] (h0 from B_1 = grad(xy - h0 xz)),
   D[0,3,0] = -(h0 + [y^2 z]chi_3)/3 D[0,0,1] = -(8h0 - g0)/12 D[0,0,1] ([y^2 z]chi_3 = h0 - g0/4). `u6.py` checks
   both on the un-normalised rows and the relation count per stage (running).
10. X39 (finished, resumed) has the jet-side image for all stages 9-19 in closed form (CF): A = z R_(m+2),
   B = z x^(m+2), C = -2H z r2 R_m + z^2 S_(m+1), D = z(...) - 6H z^2 y R_m + z^3 R_m, H = h+2s, m = L-7. With the
   dictionary this gives the line block at every stage (conditional on CF beyond 19).

11. **Count model tested on strata** (`strata.py`: M43's elimination rule on M31's export with parameters fixed, then
   Krull dimensions mod 32003 at random parameters; `runs/strata_*.txt`). z-type rows per stage: 1, 1, 4, 4, 9, 9.
   - h g s != 0 (CORE10): unit pivots 1, 1, 4, 4, 4; functions 0, 0, 0, 0, 5 on 5 unknowns: finite cover (536).
   - s0 = 0, nr2 != 0: unit pivots 1, 1, 4, 3, 3 (ni2 | ni3 | ni4 nr4 s3 s2 | ni5 nr5 s4 | ni6 nr6 s5); ONE function
     already at stage 8 (the c = 3 row T[3,1,0]: its carriers s3, ni4 were both pivoted at stage 7 because the a
     column is gone); dims of the left system in (a2..a5, nr2, nr3, s1): 7, 7, 7, 6, 0. PREDICTED before the run.
     So (ii-a)'s cover is finite because 1 + 6 = 7 functions meet 7 unknowns (M52 pivots a4, a5 with nr2: 5 in 5).
   - h0 = 0 (g0, s0 generic): unit pivots 1, 1, 2, 2, 2 (K and X0 lose the pivot h); functions 0, 0, 2, 2, 7 = 11
     on 10 unknowns: dims 10, 10, 8, 6, -1: empty over a generic point, i.e. V9 lives over a curve of the (g0, s0)
     plane: K7's "(AX)(i) on h0 = 0: apparently a curve".
   - h0 = s0 = 0, nr2 != 0: unit pivots 1, 1, 1, 1, 1 (as M31's iia_h0 log: ni2..ni6); functions 0, 0, 3, 3, 8 = 14
     on 13 unknowns (a2..a5, nr2..nr6, s1..s4): finitely many g0: K7's degree-2632 set. (Dimension run in progress.)
   - guards met on s0 = 0 with this rule: 8h0+g0 (ni2, ni3) and 16h0+g0 (ni4, ni5, ni6 taken on LEVEL-3 rows
     D[.,0,3]): the linear forms depend on the row chosen, as predicted; a level-5 row would give 24h0+g0.

12. Stage 11 (out of sample; `runs/dict_L11.txt`, `runs/dict2_L11.txt`, 165 s each, 1.4 GB): 32 raw rows as
   predicted; (C1)-(C3) hold (level-7 row D[0,0,7]: ni8 with g0 + 32(h0+s0), s7 with g0 + 32(2h0+s0)); nr8 on the 7
   c = 2 rows; X0 on the 6 rows T[.,1,.], D[.,2,.] = E-rule of (8/3) h s f_xxxy. Exact.
13. `runs/u6_L11.txt`: 32 raw rows, 16 non-trivial relations at stage 11 (as predicted).
14. `runs/strata_iib16_L9.txt` ((ii-b) on 16h0 + g0 = 0, s1 != 0): pivots 0, 1, 4, 3, 3; functions 1 + 6 = 7 on 6
   unknowns; dims 6, 6, 6, 5, -1 at a random point: finitely many h0 at stage 9 (K7: <= 248). A parameter-only pivot
   188 h0^2 - 1 occurs there (not traced).
15. N17 = Omega_0: with [x^2]u_y = -ni2, [xy]u_x = 2 s1 + 2 ni2, q = 2 nr2 and the stage-5 condition,
   Omega_0 = 26880 h0/(8h0+g0) [-(4h0+g0) s1 + (96h0^2 + 2h0 g0 - 2) nr2 - 16 nr2^2]; the bracket is M52's N17 (all
   printed terms; complete on h0 = 1 in the ratio chart). L not identified (`e0.py`: the stage-8 function on s0 = 0
   is linear in a3v with a different s1-linear factor).
16. General axis jets: the same bookkeeping gives 3 + 8 = 11 functions on 9 unknowns + 5 parameters: 3-folds over a
   codimension-2 image; this is M36's count 14 - 11 = 3 and the observed dimension of Y_inv and Y' (K20).
17. 24h0 + g0 = 0 tested directly (`runs/strata_s0_line*_L9.txt`, `runs/strata_s0_line-24_L10.txt`): on g0 = -24 h0,
   -23 h0, -8 h0 at s0 = 0 the pivots, dimensions and the 338 stage-9 jets are those of a random plane point; at a
   random point of g0 = -24 h0 stage 10 is empty (CLAIM, one point, one prime). Not special.
18. Third-generation rows in line terms: T[i,1,0] = 32 floor(i/2) h0 g0 (2 s_i + (i+1) ni_(i+1)) + lower = h g times
   d_y u_x on the line (2 s_(n-1) + n ni_n = 2 p_2).
19. `result.md` written and proofread (Sec. 0-11).

## Predictions worked out (to be written up / tested)
- s0 = 0: a column gone (G = tangent of the symmetric family, free function a(X)); (ni_n, s_(n-1)) have 2x2
  minors 8 h g (m' - m) v_l v_l' (monomial) on any two D-levels; single entries 8m h0 + g0 (ni), 16m h0 + g0 (s).
  Only stages 5, 6 have a single D-row, so only 8h0 + g0 (ni2, ni3) and 16h0 + g0 (s1, s2) are forced; 24h0 + g0
  (ni on a level-5 row) is avoidable -> predicted NOT special. Consistent: M52's guards h0, g0, 8h0+g0; 338 jets
  also on 8h0 + g0 = 0; (ii-b) special only on 16h0 + g0 = 0 (stage-5 condition reduces to (16h0+g0) s1 = 0).
- N17: Omega_0 = -6720 h (2[x^2]u_y + 3[xy]u_x - 20 h q) in line coordinates is affine in (s1, ni2, nr2) with
  s1 : ni2 = 6 : 4; eliminating ni2 by the stage-5 condition gives the s1-coefficient 4(4h+g)/(8h+g): M52's
  "-(4h0 + g0)" for N17. L (a3 at stage 7) is NOT explained by the top-level structure (at stages 7, 8 the
  third-generation column of a lies in the image of the second-generation columns).

## Plan
- s0 = 0 script (optional): top-block ranks on strata; third-generation coefficient of a at s0 = 0, stages 9, 10.
- Symmetry statement (item 5 of the brief). U7: only via X39's (CF) (H = h+2s); not derived.
- P2: count table (z-type rows floor((L-3)/2)^2 minus 4 pivots: 0, 0, 0, 0, 5, 5, 12 new functions at stages
  5..11; stage 10 is the first stage where the cumulative count 10 exceeds 5 fibre unknowns + d parameters).
- result.md.

## Dead ends
- A symmetry behind the invisible direction F = (2h+s) G - s SH: none found. In line coordinates
  F = n s0 d/ds_(n-1) - 2 h0 d/da_n - s0 d/dni_n, i.e. (da, d Im m, ds) = (-2h0 phi, -s0 phi, s0 phi'); it is not the
  top part of a reparametrisation of the line (that would move Re m) nor of the dilation. It is the kernel of a
  rank-1 map on the 2-dim space of z-independent gradient perturbations (dB, du) = (alpha grad f, beta grad f)
  (SH = s(Re zeta^n) is du = -grad f): column = 8 f_xxy (alpha s - beta (2h+s)).
