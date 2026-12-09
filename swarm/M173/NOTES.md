STATUS 17:32 | URGENT (kernel checks with big integers): the kernel's caches hash a Nat literal by its low 64 bits (Hashable Nat = UInt64.ofNat); literals that agree mod 2^64 (e.g. multiples of 2^64) collide, and kernel reduction becomes quadratic: Bareiss on a 32x32 matrix 1.8 s, the same matrix times 2^8 131 s; M152's Sylvester matrices (pivots divisible by 2^45k) 272 s at order 47 | now: P3 by fraction-free elimination mod an odd M | next: P2 ladder

# M173 notes

Brief: `swarm/M173/BRIEF.md`. Time limit 20:10.

**Memory cap (orchestrator, 17:38):** every local run at `SW_MEM_GB=3` or less from now on; runs that need more go
to the cluster (`swarm/M173/cluster/README.md`). The runs before 17:38 used 6 GB caps (none above 1.1 GB peak).

## Files
- `pilot/export_minors.py`: the N = 0 C3 minors (orders 560, 161, 203; two directions) from M160's row set into
  `scratch/M173/minors/*.json`; residues mod 65521 equal M160 `verify9.txt` (11206, 1036, 4856, 30122, 1885, 54693).
- `pilot/export_sylv.py`: M152 alt. 2's B_3P, B_34, B_45 and the exact resultants (flint: degree 413, 516; order 5, 7;
  4678, 5945 bits; row-max bounds 533, 666) into `scratch/M173/sylv/inputs.json`.
- `pilot/fill.py`: elimination work mod p, dense vs sparse Markowitz: 161: 1.4e6 vs 1.0e5; 203: 2.8e6 vs 1.2e5;
  560: 5.8e7 vs 3.4e6 (fill: nnz(L+U) 84 952 from 50 485).
- `pilot/core_det.lean`: kernel cores (List.rec style): `nonsingModP` (dense elimination mod p, pivot search, no
  inverses), `bareiss` (no pivoting), `sylv`, `sylvAll` (det Syl(w) = R(w) at listed points).
- `pilot/gen.py`: writes the Lean files into `scratch/M173/gen/`; `pilot/run.sh`: runs one with time -v, log in
  `pilot/logs/`.

## Findings so far
- **Hash pitfall (measured).** `pilot/logs/diag2_scaled6.txt` (random 24/32/40, entries < 2^6: 0.97/1.84/4.4 s),
  `diag2_scaled150.txt` (150-bit entries: the same), `diag2_scaled6_8.txt` (the 16/24/32 matrices of entries < 2^6
  times 2^8: 0.37/13.3/131 s), `diag2_full.txt` (M152 Sylvester order 47 at w = 1: 272 s, then heartbeat timeout).
  Cause: `instance : Hashable Nat := ⟨fun n => UInt64.ofNat n⟩` (Init/Data/Hashable.lean), and `Expr.lit` hashes by
  it (Lean/Expr.lean l. 513); the kernel's whnf/infer caches key on expression hashes. The B's leading U-coefficient
  has 2-adic valuation 45 at every w tried (1, 2, 3, 5, 7, 101, 102), so 98 % of the Bareiss intermediates are
  0 mod 2^64 (`scratch/M173/v2.py`). Forcing strict evaluation (`forceI`) does not help.
- Kernel cost per Bareiss entry update (no collisions): about 0.2 ms, whatever the entry size (6 or 150 bits).
