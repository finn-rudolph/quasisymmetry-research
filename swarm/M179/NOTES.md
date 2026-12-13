STATUS 01:22 | now: done, final sync | since last: second prime (10^9+7) confirms order 8: one equation fixing L2; jet orders behind the d-degree bound checked (jetorders.py) | next: none (see result.md, next steps)

# M179 notes

(started 22:51; deadline 01:51) Summary in `result.md`; proofs and arguments in `lemma.md`; system in `system.md` and `system.json`.

## Environment blocker (23:00) and workaround
`swarm/sw run` fails: `.venv/bin/python` is a symlink into `~/.local/share/uv/...`, which this session's sandbox hides
("No such file or directory"). Only system Python 3.14 is usable (numpy; no flint, no sympy). Workaround: a minimal
pure-Python implementation of the flint API subset that M23's engine uses (`shim/flint.py`: sparse dict polynomials,
packed exponents, exact Fraction or mod-p coefficients). Self-test `test_shim.py`: M23's own controls pass (the X28 helical
control reproduces the expected R4 baseline; the circular pressure control is zero at levels 2 and 3). Runs go through
`run.sh` (taskset 8-11, ulimit -v 2 GB, timeout), mimicking `sw run`'s fallback path.

## Reproduce (from the repository root)
- `swarm/M179/run.sh swarm/M179/test_shim.py`: stand-in self-test.
- `SW_TIMEOUT=3300 swarm/M179/run.sh swarm/M179/build.py --rows Q2,C32,Q3,C42,C43,Q4 --tag exact_all`: exact table and
  X87 comparison. 51 min, 1.7 GB. Transcript `exact_all.txt`; scratch/exact_all.json sha256 36a09acd...
- `build.py ... --modp P --seed S [--keep b20,b02,c30,c21,c03] [--depth 8]`: mod-p variants (`modp_*.txt`, `keep7.txt`,
  `keep8.txt`).
- `variation.py` (first variations), `topweight.py` (Euler weight of C_r), `reduce7.py [json [p]]` (structure through
  order 7), `final_system.py` (writes system.json), `reduce8.py json p` (order 8).
- Scratch hashes: `scratch_sha256.txt`.

## Route (independent of X87's construction)
1. `m23rows.py`: M23 EngineP (+ EngineG0 cubic beta source), unchanged, on the general jet ring (k0,k1,L,P_j,T_j),
   pmax 10 (7 is exhausted at level 4).
2. `chart.py`: weighted substitution. Weights k0=1,k1=2,L=-1,P_j=j+1,T_j=j; N(P0)=nu(l+t x), N(T0)=nu(z+t^2),
   N(D_s f)=nu l (w N(f) + E N(f)), E=-t d/dt. [t^j]N(f) depends only on jets <= j, so truncation is exact.
   x-derivatives are true series derivatives (not Riccati); Riccati enters only via the pivots X_j <- Ric_j and via
   M23's own D k1.
3. `signed.py`: ring map phi from M23 jets to the signed chart (k,ki,s,R_j,Ri,F_j,Js). Q2 = (4nu^4/3)F2 + rest
   (checked); reduced derivation D''F1 = nu F2sol; phi'' is a differential ring map; Ri power 3; num = R^3 C32red.
4. `build.py`: pivots in X87's order, table in X87's normalization, exact comparison with X87 scratch/fast_7_4.json.

## Results
- Exact char 0, all 18 constants symbolic: all 8 rows [0..7], 3 constraints, 17 solved jets IDENTICAL to X87
  (`exact_all.txt`). Also mod 3 primes.
- K identity exact after Ric1, Ric2 only. First variations as X87; new C32i (0, J(d-1)(d-2)(d-6)/(128nu^2), 0).
  C_r Euler weight <= 7 (`topweight.txt`), so the Puiseux step holds for any data.
- Structure (exact on X87's and own table, identical transcripts): Q2_2->b20, realC_2->c30 (constant pivots);
  C43[6] == (nu/2)L1 => L1=0; realC_3 -> w=c21-c03 (pivot (3/8)(X0^2+1)/nu); order 7: Q3 = -(20/3)nu Om7,
  Q4 = -4J X0 Om7, C43 = (8/9)J nu Om7 - (1/5)J nu^2 (1+2X0^2) aw  =>  Om7=0, X0^2=-1/2. X0^2=-1 excluded
  (C43[7] +- (2/9)nu^2 C42[7] = -+nu^3/20).
- Order 8 (mod 2^31-1, own table, b20,b02,c30,c21,c03 symbolic): C32, C32i vanish; C42, C43, Q3, Q4 linear in L2 and
  pairwise proportional => one equation fixing L2. Second prime 10^9+7, seed 12 (independent random point; 1454 s,
  1.19 GB): orders 0-7 agree with X87 (`keep8b.txt`), and `reduce8b.txt` has the same structure line for line (same term
  counts, the same True/False checks, all six eliminants 0).
- Highest jet orders (`jetorders.py`): Q2 uses P,T jets <= 2 and k1; R^3 C32red uses R_j <= 3 and F0,F1. This gives the d-degree
  bounds (2, 3) used to interpolate the first variations.

## Dead ends
- The first exact attempt at Q3 ran out of memory (2 GB); it was fixed by a leaner pullback (single-jet power cache plus
  prefix cache per pattern). The first level-4 attempt exhausted EngineP's pmax=7; raised to 10.

## Next steps
See result.md: order 9+ (where Z2, Z3 enter), level-5 rows, a referee check of E3/E6.
