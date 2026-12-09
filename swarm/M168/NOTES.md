STATUS 10:07 | now: witness proofs (shared lemmas first) | since last: N.md committed first; Defs/{Space,Curves,Pairs}.lean and the four statements written, check PASS, committed | next: prove N_witness_pair, then the two elliptic witnesses; result.md

# M168 notes

- Started 09:54 (limit 12:54). Worktree `~/Code/mhd_wt/M168`, branch `M168`.
- The worktree has no `.venv`: Python runs from the main checkout,
  `cd ~/Code/mhd && swarm/sw run M168 ~/Code/mhd_wt/M168/swarm/M168/check_witnesses.py`.
- Design (fixed in `lean/statements/N.md`):
  - a closed curve is a parametrization `γ : ℝ → E3` with a period `L`; tangent line and normal plane at the
    parameter `t`;
  - a pair is `(N, B, u)` with B C^k (k ≥ 1 required), u C^1 and the eight conditions of (eq:pair);
  - ellipticity at `γ t`: β(v, v) > 0 on the nonzero normal vectors, or < 0 on all of them;
  - witnesses on the unit circle, N = complement of the z-axis: pair (B = K/s, u = K); elliptic without
    curl B = 0 (u = K, B = ((-y - xz)/s, (x - yz)/s, s - 1), elliptic at every point); elliptic vacuum without
    [u, B] = 0 (the brief's candidate, at one point).
