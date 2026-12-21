# X324 · brief notes

**Closest earlier work.**
- X313 derived 19π in its metric frame, ACCEPTED ([evaluation.md](../X313/evaluation.md),
  [projection.py](../X313/projection.py)). Its referee rederived 19 independently in the basis (N_f/k, kL_f, T_f)
  ([review/disk.py](../X313/review/disk.py)) and matched every weight and the raw 388-, 496- and 90-term tests.
- M279 built route (a)'s bridge as far as the terminals. It also built the contractions for regular L and B, after
  X312's pivots and in X312's frame, and the chains that consume H, L₈₃ and B (copies in [m279/](../M330/m279/)).
- 23 has `Expansion` and `Orbit.independent`.
- Nobody has written 19π against Lean's own definitions.

**What is new.** 19π stated and planned in Lean's frame, its normalization and its definitions; and its interface to
X325's statements and to T2 and T3.

**First test** ([lean_rows.py](brief/lean_rows.py), [log](brief/lean_rows.txt); exact, flint, about one minute).
- I transcribed `PressureSources`, `PressureShape` and `PressureRows` line by line, in Lean's orthonormal frame with k
  as a variable. The data: a conic of type 1 or 2 with its wave and both quartic oscillators, every constant
  symbolic.
- All ten rows equal the referee's. Lean's shapes are (x/k, ky, t) of the referee's.
- H, L and B have 388, 496 and 90 terms with no P5 assumed, and they depend on b₀₃.
- The K-range of Q₅ reaches K⁻¹⁰, which is `Expansion`'s shift.
- [frame_sizes.txt](brief/frame_sizes.txt) and [forcing_sizes.txt](brief/forcing_sizes.txt) give the table sizes.
- So NL1a's normalization is settled before the lane starts. The test does not touch NL1b's difficulty.

**Likely failure point: NL1b's linearization in Lean's terms.**
- `Poly` is `MvPolynomial` over functions of l, and `D` is `deriv` on each coefficient. So every product rule needs
  differentiability on the subarc.
- The shapes are cumulative, and the free solve is a separate step.
- X313's weights belong to its metric frame and must be regenerated.
- The generic lower reconstruction with waves is shared with T1–T3, and its Lean price is unknown. Without waves, 23
  paid 249 s / 21.5 GB and 877 s / 88 GB.

On NL1a's side, the open point is where generated polynomials may live: statements import `QS/Defs` only, and no
Defs file holds generated data.

**Recommendation: launch.** NL1a is now low risk and unblocks X325. NL1b is the planned route to an ending without
general level six. Against the problem as given, the brief makes these changes:
- It says that 19π's identity needs no P5. P5 remains a choice, because route (a)'s fallback costs about 442 s /
  62 GiB with P5 (pivot-substituted) and about 2,557 s / 238 GiB without it (generic, before waves). The consumers
  assume P5 anyway.
- It adds to NL1a a program check that 19π, after the lower pivots, feeds M279's chains.
- It flags where the polynomials live, and the quartic pairs, which X325's D2 does not cover.
- It allows scratch Lean elaboration in `swarm/X324/`.
