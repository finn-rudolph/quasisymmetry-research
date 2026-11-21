Last updated 2026-11-21 14:50 by M64 (Claude Fable 5.2)

# M64 notes (exploration lane: U3 monomial pivots, U2 why stage 10)

Status: Part 1 in progress. The dictionary line model <-> jet model is derived (items 1-4 below; checks so far on the
prior logs and `syz.py`); verification scripts being written. Part 2 (count model) planned (item P2).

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

## Plan
- `dict.py`: assert items 2-3 on the raw export for w = 5..10 (11 if it fits), incl. nr <-> K and s_(w-5) <-> X0.
- `u6.py`: U6 and the other redundant rows from the syzygy (stages 6-8 exactly).
- `piv18.py`: instrumented replay of M43's elimination: each of the 18 pivots = block monomial x accumulated
  pivot powers / stripped content.
- Predictions: s0 = 0 forms (8m h0 + g0 on a level-(2m-1) row: 24h0 + g0 only if ni is pivoted on a level-5 row),
  M48's 2h+s, M52's L, N17.
- P2: count table (z-type rows floor((L-3)/2)^2 minus 4 pivots: 0, 0, 0, 0, 5, 5, 12 new functions at stages
  5..11; stage 10 is the first stage where the cumulative count 10 exceeds 5 fibre unknowns + d parameters).

## Dead ends
(none yet)
