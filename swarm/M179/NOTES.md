STATUS 00:03 | now: exact (char 0, all constants symbolic) level-4 pullback running (rows built in 17 min; Q3 exact agrees) | since last: lemma.md, system.md, result.md drafts; topweight check (C_r Euler weight <= 7); reduce8.py ready | next: order-8 run (mod p, keep pivot constants), reduce8, final result

# M179 notes

(started 22:51; deadline 01:51)

## Environment blocker (23:00) and workaround
`swarm/sw run` fails: `.venv/bin/python` is a symlink into `~/.local/share/uv/...`, which this session's sandbox hides
("No such file or directory"). Only system Python 3.14 (numpy; no flint, no sympy) is usable. Workaround: a minimal
pure-Python implementation of the flint API subset that M23's engine uses (`shim/flint.py`: sparse dict polynomials,
packed exponents, exact Fraction or mod-p coefficients). Self-test `test_shim.py`: M23's own controls pass (X28 helical
control reproduces the expected R4 baseline; circular pressure control zero at levels 2, 3). Runs go through
`run.sh` (taskset 8-11, ulimit -v 2 GB, timeout), mimicking `sw run`'s fallback path. The shim is not python-flint:
it is a second arithmetic engine; every result below was obtained with it.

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
5. `reduce7.py`, `final_system.py`: information content after lower constraints; `system.json`.

## Results (see result.md for the summary)
- Formal weights in M23 jets: Q2 4, C32 8, C42 14, C43 13, Q3 10, Q4 16, signed num 8 (X87 4, 8, 13, 12, 9, 14,
  C32r 7, C32i 8). The extra leading coefficients vanish identically ("low nonzero []"), so X87's weights are the
  true ones; series run deeper (depth 8 or 9) to cover the margin.
- Exact char 0, all constants symbolic (`exact_low.txt`): Q2, C32, C32r, C32i [0..7], constraints Q2_2, realC_2,
  realC_3, all 17 solved jets: IDENTICAL to X87.
- Mod p (2^31-1, 10^9+7, 998244353) with independent random profile constants, J, nu, jets symbolic (`modp_*.txt`):
  all six raw rows and both signed rows [0..7], constraints, solved jets: identical to X87 at all three.
- K identity holds exactly after Ric1, Ric2 only. First variations agree with X87 (`variation.txt`); new: C32i first
  variation (0, J(d-1)(d-2)(d-6)/(128 nu^2), 0).
- Structure (`reduce7.txt` exact on X87's table; `reduce7_own_modp.txt` on own table mod p with b20,b02,c30,c21,c03
  symbolic): Q2_2 -> b20 (pivot -2nu^2); realC_2 -> c30 (pivot -3J/(16nu^2)); C43[6] == (nu/2) L1 => L1 = 0;
  realC_3 linear in w = c21 - c03 with coefficient (3/8)(X0^2+1)/nu; all entries through order 6 in the ideal; order 7:
  Q3 = -(20/3)nu Omega7, Q4 = -4J X0 Omega7, C43 = (8/9)J nu Omega7 - (1/5)J nu^2 (1+2X0^2) [after aw]; hence
  Omega7 = 0 and X0^2 = -1/2. At X0 = +-J: C43[7] +- (2/9)nu^2 C42[7] = -+nu^3/20: excluded.
- Pilot consistency: X0 = 0, nu = 1 gives C43[7] = -J/5 when Omega7 = 0, as the pilot found.

## Dead ends
- Exact (all 18 constants symbolic) pullback of Q3..Q4 in pure Python exceeds 2 GB (Q3 OOM at first attempt; leaner
  pullback retried in background, see below).
