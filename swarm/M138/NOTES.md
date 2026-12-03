STATUS 13:10 | now: cluster requests registered (PLANE36, HLINE57/23, AFFW, PLANE37, HAFFW, PLANEELIM, HELIM); structure of J while waiting | since last: scripts written and tested locally | next: read the line ideal's structure; wait for PLANE36 and HLINE

# M138 notes

Start 12:41 on 3 Dec 2026; limit 16:41 (cluster pauses do not count).

## Tools (all tested on the workstation, cores 4-7, 2 GB)
- `probe.py`: X69's probe_core.py (dense probe, dixon_abcd.c probe mode) + `--work`, `--json` (K_D basis), `--lin`
  (membership of products of linear forms L_i in K_D: restrictions of h0^a g0^b s0^c kappa^m), gcd/factors of K_D.
  Tested: line (3,5,7) D 36 parity 0: K_36 = the ten t^(36-2j) k^(2j) (27 s, 4 threads); a toy core (t u (3t+u) found).
- `elim.py`: brief/elim_probe.py with `-l 2` and `--expect` (input sha256 prefix).
- `corehash.py`: content hash of a core pickle. `gradings.py`: all Z/2 gradings.
- `cluster/gen.sh`, `cluster/job.sh`, `cluster/README.md`: the requests. Inputs' sha256 pinned (README).

## Findings so far
- Z/2 gradings of every core: exactly two, kappa odd and (s1v, ni*, params) odd. The second plus the first is the
  weighted degree mod 2, so it gives no further split of the Macaulay matrix: the probe's two parity blocks are all.
- `--elim-drl 2` on the line (3,5,7): over 1.9 GB after 113 s (drl 0: 59 s, 1.51 GB). Use drl 0.
