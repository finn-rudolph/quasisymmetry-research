STATUS 21:18 | now: done; final sync and hand-back | since last: sub-agent fresh read of n0.tex: 6 errors (none in the main chain) and 15 minor points, all fixed; PDF 9 pp incl. notation | next: none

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
- `n0.tex`, `n0.pdf` (8 pages): statement (rows 0-8), map, Lemmas 3-13, Prop. 14, Remark 15, (T_3), certificate
  table C1-C8 + V, what remains computational, CLAIM boxes, notation table. Every step labelled [H]/[A]/[C].
- Structural additions over X89 (all [H] from accepted facts):
  - Lemma 12: Phi(z,0) = r_0 r_U (norm in the split boundary algebra); ord_z = 10 / 12 / infinity from Q1, A2, A3
    and the depth rule; the face weights (4,5), (2,3) are forced by the two vertices (h^8 profile-free, z^nu).
  - Remark 15: at g=k=0 the z^9 vertex of Delta_*/h is the visible second layer (Q2 at g=0, depth 6) times the
    boundary series beta (A3: B_i(z,0) = c_i beta at g=k=0); Delta_* kills the h_FGG, w_GGG plane.
  - Remark 7: at (3,5) the corrected closed fibre is V(I_0 : h), 42 = 72 - 30 (X88's Hilbert polynomials).
  - Lemma 10: the h=0 restriction via the free-rank-2 comparison with the boundary ideal b (X89 REVIEW error 2).
  - Lemma 13: one abstract Newton-polygon lemma used three times.
- Sub-agent fresh read (internally checked): 6 errors + 15 minor, fixed in n0.tex (see result.md §1).
- Scratch check `scratch/b1_check.py` (not in git): B_1(z,0) = (18 - 147g/5) z^3 + ... on (3,5), (9 - 147g/10) z^3 on
  (2,3); A_1(z,0) = -9k/4 z^5 - g(43g+42)/600 z^6: consistent with r_0 r_U and [z^6]At_1 = -g(23g+3)/150.
