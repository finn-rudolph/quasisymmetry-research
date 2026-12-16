# X240 referee review · 16 December 2026

**ACCEPTED as measurement and tooling evidence** at
`ea5e16c51f718129db084cca572734035fa9abbb`. Keep the checked half-speed
construction for **both** entries of 23. Use one kernel check for the transfer
remainder. The evidence supports those proof steps without fixing the old file
boundaries. X240 changes neither Lean package and closes no companion.

## What I verified

* I used `git show swarm:rounds/R24/JOBS.md` and the 19 X240 logs it names.
  Their bytes agree with the archive at `6373101`. I matched the SHA-256s,
  events, attempt and batch records to [measured.json](measured.json) and the
  two batch CPU exports. I reproduced [inventory.txt](inventory.txt),
  [sources.json](sources.json), [timings.md](timings.md) and
  [paired.md](paired.md) byte for byte with the four offline commands in
  [method.md](method.md#reproduction).
* Independently grouping the logged processes by job, case and worker count
  gave **100 distinct completed comparisons and four repeats**. I checked the
  module hashes, exits, CPU sums and maximum process RSS. I hashed the expected
  printed root names with ordered subsets of the three allowed axioms, using
  the logged drivers' whitespace conventions. All 247 audit digests outside
  the cancelled pilot matched, as did its one unused digest. I checked the
  private cubic names separately below. These are checks of the named roots.
* I inspected the pinned drivers, source transformations and uses of the
  conclusions. The timed arms compile fresh private modules with Lean 4.36.0.
  Cases share prebuilt prerequisites and sometimes overlap. The drivers run
  files sequentially. The four worker-count repeats reverse order, so they
  cannot isolate parallel speedup. Slurm MaxRSS covers the batch step.
  Simultaneous memory per arm is unknown. Neither generator time nor a regrouped package
  build can be inferred by adding these rows.

## Half-speed endpoints

At `54830432b243ebbfb0060cfe10508890216a7c57` I independently reconstructed
the 75 renamed split inputs and both direct files, including the axiom queries.
All hashes matched job 33144404. Each direct file keeps the literal at scale
2,764,800, the original `eqvO` on `rawBf5` with `fifth 2`, and the representation
proof under `ConicInput`. It replaces the comparison through `Split.outU_compare`
or `Split.outV_compare` by `decide +kernel`. Direct V imports `HalfDirect`
without U. The long retries match the corresponding short files byte for byte.

| Eight workers | Job | Wall s | CPU s | Peak process GiB | Verdict |
|---|---:|---:|---:|---:|---|
| Both entries, shared work once | 33144404 | 3079.886 | 2634.596 | 7.45 | All 75 passed |
| Direct U | 33272142 | 10802.856 | 10725.237 | 128.92 | Wall cutoff |
| Direct V | 33272146 | 10803.866 | 10724.669 | 130.24 | Wall cutoff |

Job 33144404 exited 3 because both direct arms stopped at 1,000 s on the
split node. The longer runs used separate nodes. **Neither direct endpoint
finished, so there is no speed ratio.** X254 job 33296523 exhausted its
320 GiB allocation on a different
check, the terminal coefficient from the symbolic shape at scale 103,680
(`96d32c2:swarm/X254/gen/direct.py`). None of these stops gives a Lean verdict.
The projection in `61b343a:swarm/X250/REVIEW.md` §5 addresses a narrower
exclusion and supplies neither full entry equality.

The split arm spent 1,660.429 CPU s in the 44 modules before the U products,
529.345 in 17 U modules and 444.822 in 14 V modules. The shared work includes
the longitudinal and Jacobian corrections, `bf_eq`, wind and guards. I traced
the ordered row patches, right-fold suffixes and support and carry checks.
The proof checks divisibility of scales and coefficients by 2³² for `bf.L`,
`windN` and `windL`, then restores the final factor 2⁵⁴.
`eqv_lift` preserves the comparison for either target. No external arithmetic
is trusted. The measurements do not establish that each subdivision is needed.
In particular, `HalfDirect` uses `long5rOp`. The saved `long5r` and its partial
`long5rpart0` give no coverage proof. I found no use of the separate
`HalfSplitKeys` diagnostics `keysN`, `keysL` or `keysT` in the endpoint proofs.
The ordered comparisons and `block_eq` remain part of the proof.

The split digest matches `propext`, `Classical.choice` and `Quot.sound` for
`pu23_check`, `pu23_rep`, `pv32_check` and `pv32_rep`. Production job 33144386
also printed those three axioms for both checks and just `propext` for
`transferRemainder`. It built `QuarticRigidity` successfully.

`jetC52_check` uses the two literal tables alone to check the curl.
The representations enter `Half.last` alongside that check
and `transferC52` via `c5` with `i = j = 2`, `L = 8`. For the degree-four
removal used in the application, write $d'=d.\mathrm{without}\ 4$. Then
$3((P_v)_{32}-(P_u)_{23})=6C_{52}(d')$ on that input.
The scales agree since $17280\cdot6=48\cdot2160$. This supplies
`RawHalf.Last` for `exclude_conic`.

## Transfer and other comparisons

* The transfer arms use the same fresh `XInputs` without either endpoint
  proof. I matched the direct source to `HalfBasisC52` with the five-block
  proof replaced by one reduction of the identical ordered sum. Keep valid
  recoding, **both** no-carry tests and `transferC52`. The input and transfer
  digests give only `propext`. At eight workers the direct, joined and original
  arms took 25.457, 32.662 and 42.278 s respectively, after 23.365 s of common
  input work. The original also compiles the same `HalfSplit` helper as the
  endpoint chain. Counting that helper twice overstates the saving.
* Direct checks beat the original wall times for all 31 X209 ranges,
  14 columns and three correction pairs. Joining keeps the intermediate
  proofs. With one worker it narrowly beat direct evaluation for
  `BoundMinorT`, `FullArcT` and `FullBinormal`.
  The column comparisons reach the same `Rep` and `wdone.N` is `wx.N` even
  for `FullPU41`. The corrections reach the same `RepT`. In 33144784 the
  untrimmed bounded derivative hit unsupported slot 11 and the failed proof
  printed `sorryAx`. Exclude it. Job 33273070 clips only the degree-preserving
  `Xl` input to three, keeps degree four for `Xu/Xv`, and uses `rep_clip`.
  Both outputs passed. X254's larger checks are separate evidence. The three
  quartic checks passed in 33300489. In 33296520 Lean printed `propext` for
  private `check_full` before the driver's grep failed.
* The 47 comparisons for 13 and 14 cover the stated conclusions. Only eight
  direct arms beat the original wall times. Keep separately used pole and
  valuation estimates. For example, at `be732a7`, `mainR42` uses
  `boundpieceN03_9` from another slice. The 31 isolated `Trim` tests omit
  producing such bounds for later consumers.
* In failed job 33146956 the direct cubic process exited zero. Its private
  `c32_mono` and `q3_mono` printed the three allowed axioms. The meter missed
  the prefix. The direct C₄₃ process overflowed its stack. Both unchanged
  C₄₃ arms passed with `-s524288` in 33273073,
  taking 5905.759 s direct versus 760.735 s keyed. At `3af5bb3`, `rep_x3`
  and `rep_tt4` use the cubic stages and the unrestricted projection reuses
  quartic data. Keep that sharing. Both angular determinants passed directly,
  but at `6373101` I found only negative tests importing that family externally.

## Open work

No new admission, mathematical GAP, frozen change or production certificate
method. The three historical holes in this older checkout are closed at the
X225 pin above. The old `quartic_last.py` endpoint writer still emits admissions.
Preserve the verified proofs through regeneration. At that pin 23 still
inherits 20 and 21 through 22 and has a separate unfinished witness. See
`6373101:swarm/X225/REVIEW.md` for the named obligations. The measurements
do not certify a later layout or close those dependencies. I ran no new trial,
Lean build, package audit or comparator. ORCH owns the combined check.
