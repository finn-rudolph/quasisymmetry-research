STATUS 23:19 | now: mod-p run of Q3,C42,C43,Q4 vs X87 | since last: exact char-0 agreement with X87 for Q2,C32,C32r,C32i, constraints, all solved jets; K identity holds after Riccati; first variations agree | next: level-4 rows, second prime, structure of the residual system

# M179 notes

(started 22:51; deadline 01:51)

## Environment blocker (23:00) and workaround
`swarm/sw run` fails: `.venv/bin/python` is a symlink into `~/.local/share/uv/...`, which this session's sandbox hides
("No such file or directory"). Only system Python 3.14 (numpy; no flint, no sympy) is usable. Workaround: a minimal
pure-Python implementation of the flint API subset that M23's engine uses (`shim/flint.py`: sparse dict polynomials,
packed exponents, exact Fraction or mod-p coefficients). Self-test `test_shim.py`: M23's own controls pass (X28 helical
control reproduces the expected R4 baseline; circular pressure control zero at levels 2, 3). Runs go through
`run.sh` (taskset 8-11, ulimit -v 2 GB, timeout), mimicking `sw run`'s fallback path.

## Route (independent of X87's construction)
1. `m23rows.py`: M23 EngineP (+ EngineG0 cubic beta source), unchanged, on the general jet ring (k0,k1,L,P_j,T_j),
   pmax 10 (7 is exhausted at level 4).
2. `chart.py`: weighted substitution. Weights k0=1,k1=2,L=-1,P_j=j+1,T_j=j; N(P0)=nu(l+t x), N(T0)=nu(z+t^2),
   N(D_s f)=nu l (w N(f) + E N(f)), E=-t d/dt. [t^j]N(f) depends only on jets <= j: truncation exact (precision).
   x-derivatives are true series derivatives (not Riccati); Riccati enters only via the pivots X_j <- Ric_j and via
   M23's own D k1. So comparisons are meaningful after Ric pivots.
3. `signed.py`: ring map phi from M23 jets to the signed chart (k,ki,s,R_j,Ri,F_j,Js); Q2 = (4nu^4/3)F2 + rest
   (checked); reduced derivation D''F1 = nu F2sol; phi'' is a differential ring map so phi''(C32) is C32 computed with
   the reduced derivation; Ri power 3; num = R^3 C32red (279 terms; dC32red/dR3 = nu^5 Js Ri F0, as X87).
4. `build.py`: pivots in X87's order (Ric_j->X_j, Q2_j->L_j, C32r_j->Z_j; unit-monomial coefficients), table in X87's
   normalization [t^j](t^w R), exact comparison with X87 scratch/fast_7_4.json (sha256 c9035484... verified).

## Results so far
- Formal weights in M23 jets: Q2 4, C32 8 (= X87); Q3 10 (X87 9), signed num 8 (X87 C32r 7, C32i 8). The extra
  leading coefficient vanishes identically (checked: "low nonzero []"), so X87's weights are the true ones; my series
  run one order deeper (depth 8) to cover the margin. Pivots solved through order 8 where available (X8, L8).
- **Exact (Fractions, char 0), all profile constants symbolic** (`scratch/exact_low.log`, json sha256 b149f800...):
  Q2[0..7], C32[0..7], C32r[0..7], C32i[0..7], constraints Q2_2, realC_2, realC_3 and all 17 solved jets X1..X7,
  L3..L7, Z1, Z4..Z7 are IDENTICAL as polynomials to X87's table. Pivot sequence identical.
  Term counts: Q2 [2]:11; C32 11,20,45,129,296,565 (orders 2-7); C32r [2]:49,[3]:103; C32i 11,20,94,197,569,1238.
- K identity: -(6/nu^2)[t^2](t^4 Q2) = (8-4X^2)K - 12 b11 X + 12 b20 - 4 L1^2 - 18 L1 X + 6 pp - 12 X^2 - 1 holds
  exactly after Ric1, Ric2 only (no Z1 needed). [t^0], [t^1] of t^4 Q2 vanish after Ric1 (identically).
- First variations (`variation.py`, `variation.txt`), read from the symbolic-jet series at d = 1..8, interpolated:
  Ric (-dJ/(2nu),0,0); Q2 (0, -J nu (d-2)(d-1)/3, 0); C32r (0, -Z0 (d-2)(d^2-8d+4)/(32 nu), -J d(d-3)(d-2)/(128 nu^2));
  all agree with X87 at every d. New: C32i (0, J (d-1)(d-2)(d-6)/(128 nu^2), 0).
  Both signed denominators: N(R)[t^0] = N(q)[t^0] = L0 = J/(2 nu), units.
