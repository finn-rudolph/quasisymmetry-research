STATUS 21:12 | now: writing n0.tex | since last: verify.py runs every rows-0-8 certificate (108 s, part 1 identical to M160 verify9.txt) + boundary factorization in X89's lane engine: identical numbers to the brief writer's engine (exact by two) | next: n0.tex, PDF, result.md

# M165 notes (N = 0 as a readable text)

Start 2026-12-07 20:38, limit 23:38.

## Plan
- `verify.py`: one command rerunning every rows-0-8 certificate (M160's verify9 from my own scratch path) plus the
  boundary factorization F(z,0) = r_0 r_U in X89's lane engine (second implementation of the brief's vertex test).
- `n0.tex` / `n0.pdf`: statement, map, lemmas with proofs, certificate table, (T_3), notation table, what remains
  computational.

## Done
- `verify.py` (transcript `verify.txt`, 108 s, SW_MEM_GB=2): part 1 = M160 verify9 with rows in my scratch; output
  identical to `swarm/M160/n0/verify9.txt` (diff: only the final line). Part 2 = vertex test in X89's lane engine
  (`radial.py`, rows from X89 `generators.py`): s0(z,0)=0, s1(z,0)=g z^3/(12 C0 D0); F(z,0)=r0 rU; [z^5]=-9k/4 on both
  lines; k=0: (43g+42),(47g-6) on (3,5), (22g+15),(164g-15) on (2,3); g=k=0: B_j(z,0)=(c_j/c_1)B_1(z,0) exactly,
  B_1(z,0)=18z^3+(27/2)w_GG z^4 on (3,5); [h z^9]D_* = -2592/25, -405/8 = sum of second-layer x boundary products.
  Same numbers as the brief writer's `brief/vertex_*.txt` (X89 referee's engine, other exporter): exact, two
  implementations (internally checked; no referee).
