# X219 · Signed limits at zero curvature

**PAUSED for the cluster.** The two assigned theorem bodies in
`QS/Proofs/ParticularPlaceZero.lean` compile against eight named, closed
Boolean checks. None of those checks has a completed Lean proof yet.
ORCH's 12:27 EST message says the cluster is down for maintenance and
requests no local retries of the large computations.

## Statement 21

The two targets are in `QS.PressurePlace.Orbit`. Helper names below are in `QS.PressurePlace.SignedZero` unless qualified.

* `Orbit.zero_slow` is proved except for three lemmas in
  `PlaceZeroSignedSlowH`. `Slow.check_raw_h` checks the support and
  substitution of the signed Q₃ polynomial. `Slow.carry_h` checks every
  pivot multiplication and derivative index in the eight elimination
  steps. `Slow.h_small` checks the two endpoint bounds and resulting
  leading expression for Q₃ when W is O(1/s). Together they supply the
  third equation in `Slow.last_false`. The workstation killed this
  module at the 5 GB cap, exit 137.
* `Orbit.zero_one_sided` is proved except for five lemmas.
  `ok_plus_h` and `ok_minus_h` check the two signed Q₃ substitutions.
  `plus_h` and `minus_h` check their endpoint bounds and leading
  expressions at q = O(k⁴), giving the third row of each augmented
  determinant. Highplus reached the 5 GB cap, exit 137. Highminus was
  interrupted by the workstation connection loss. The truncated log
  has no verdict for it. `Quartic.exceptional_check` handles the surviving
  negative-sign exponent one. It checks a nonzero denominator, absence
  of seventh derivatives, validity of the 49-variable substitution,
  weight at most nine and the coefficient below. This full fourth-degree
  calculation has not been attempted locally. Even separate stages in
  the analogous pilot build used 21–29 GB each (see [M213](../M213/result.md)).

No mathematical GAP found. No change proposed to frozen statements.
Existing proofs, other targets, generators and the vacuum project are intact.

## Route and reuse

The proof follows X151 D §§2–3 in `swarm/X151/zero_places.md` and uses
X200's germ field, row identities and shift lemmas. The new modules
have prefix `QS/Proofs/PlaceZeroSigned` in `lean-pressure`.

* Slow speed. Put s = x − Jn/k², L = p − x and W = (p − JY)/k²,
  so X151's V equals 2JnW. Use k²n⁻² times the stored 3Q₂ as a
  differential pivot with coefficient 24 on DW. Subtract whole
  multiples of its derivatives, keeping lower powers. Lean checked
  all of the Q₂ and C₃₂ calculations, including the five C₃₂ reductions.
  The first scale bounds W even if L has a pole. If s still has a
  pole, take t = 1/s, giving Dt → −1. The two regular equations give
  W → 0 and I₂² − 3Jb₁₁ = 0. Since the profiles are real, I₂ and b₁₁ both vanish. Improve
  to W = O(t), then the three equations are inconsistent (determinant
  4968). The bound on the product itself follows already from bounded W.
* One-sided. Take R = (p + JY)/2 and q = (p − JY)/2 as in X200.
  Allow a pole of R of any rational exponent a in (0,2). Use the
  scales k, 1/R and k⁴/q in the range 2 ≤ ordₖ q < 4, after the
  order-two test for the opposite sign. Elimination forces q = O(k⁴).
  The order-four minors rule out the matching tilt and leave only
  a = 1 on the opposite side, with I₂ = b₁₁ = 2b₀₂ − 4b₂₀ − pp = 0.
  The limits of kR, k(x + Jn/k²) and q/k⁴ are A ≠ 0, 4A and
  Z = −J/(168n). The normalized weight-nine coefficient of 5C₄₂ is
  −21 A n⁴ (12984 Z n + 43 J), giving 144 J A n⁴ for C₄₂. The
  table stores an additional common denominator N. Lean proves the
  link to the actual C₄₂, the Taylor transfer under the support check,
  the chart, and the nonvanishing of the proposed expression. The
  auxiliary profiles retain j₂, j₄ and b₀₃.
* Reusable tools include `Chart.region_zero` for a third independent
  scale, `jet_chart` and `jet_chart₂` for separate weights and log
  derivatives of both jets, `Slow.eliminate_zero` for triangular
  elimination, and `Quartic.terminal_rep` for the C₄₂ entry at I₂ = 0.
  `sparse_ok` allows zeros left over in sparse polynomial lists on
  either side of an exact comparison.

## Checks and reproduction

Lean and cluster source revision `7013569207d7cd77bc69388b9614cd1a9fbcbd1d`
on the assigned X219 worktree branch. The incremental target build
passed all 7437 jobs. The following exact arithmetic replay uses the
X151 implementation with the present normalizations. Its four tests
passed (see `swarm/X219/residues.txt`). This is an internal check and
does not verify the Boolean obligations in Lean.

```sh
swarm/sw run X219 swarm/X219/residues.py
SW_TIMEOUT=3600 LEAN_NUM_THREADS=1 SW_MEM_GB=5 swarm/sw lean-pressure X219 lake build QS.Proofs.ParticularPlaceZero
SW_TIMEOUT=3600 LEAN_NUM_THREADS=1 SW_MEM_GB=5 swarm/sw lean-pressure X219 check.sh
```

The full incremental check finished at 12:59 EST, exit 0 and PASS.
It built 13,172 jobs, found zero forbidden constructs and audited 81,579
declarations. The audit lists all eight SignedZero obligations above
for `QS.ParticularPlaces.proof`, along with eleven pre-existing Orbit
obligations outside X219. Both assigned targets use `sorryAx` in this
development build, so neither is certified complete.

The earlier combined scratch test failed with elaboration errors and
a memory kill. All its small proofs have since been checked separately.
The workstation outage delayed the first hourly update. Git could not
take the shared index lock inside `swarm/sw sync X219`, so I committed
the named files with approved Git commands and ran sync after each update.

## Cluster request

Use a disposable checkout at the exact revision above, with the pressure
package build environment. The four files in `swarm/X219/cluster`
supply candidate `decide +kernel` proofs of the same eight statements. Keep
the logs per module, use a 64 GB limit and run sequentially. The direct
quartic check may exceed that limit. Please stop that calculation at
the limit and record the peak before deciding on any split.

```sh
cd lean-pressure
export LEAN_NUM_THREADS=1
mkdir -p scratch
failed=0
for name in SlowH Highplus Highminus QuarticCheck
do
  file="PlaceZeroSigned${name}.lean"
  cp "../swarm/X219/cluster/$file" "QS/Proofs/$file" || exit 3
  if lake build "QS.Proofs.PlaceZeroSigned${name}" >"scratch/X219-${name}.log" 2>&1
  then
    printf '%s passed\n' "$name"
  else
    printf '%s failed, see scratch/X219-%s.log\n' "$name" "$name"
    failed=3
  fi
done
exit "$failed"
```

After the four builds succeed, run `lake build QS.Proofs.ParticularPlaceZero`
and `./check.sh` in that package. Check that the eight dependencies have
disappeared before accepting the two targets.
