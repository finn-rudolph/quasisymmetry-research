STATUS 09:00 | now: signed speeds and tilt cancellation | since last: Lean passed normalized coefficients and large-tilt test e794e68, sync commit failure recovered via approved git | next: remaining exponent tests and exceptional profiles
Working in lean-pressure only. No new mathematical GAP identified. X204/ROUTE, X157/poles, bounded, fast, linear and X151/endpoints are the road map. The five local targets live in TransverseInvTests. The two algebraicity targets in TransverseInvPath belong to a separate lane.

The sandbox marks .git/worktrees/X227 read-only. Run the approved git add/commit commands with named paths and escalation before each swarm/sw sync X227. The latter still reports the read-only path even after the named commits. No repo settings changed. See 08:44 INBOX on memory and checks.

New modules have prefix QS.Proofs.TransverseEnd. Angular extends residue on units to a multiplicative character into the algebraic closure of the residue field, normalized to 1 on K. Top means ord f ≥ -m*a with leading coefficient A at that order. At both ends m is |ord K|/2, so weights are pole exponents. The speed exponent b is θ/m. The factor Y in EndJet is the coefficient of L=p-X at infinity, of -L at zero. We can weaken the exponent and use Y=0. Rows compares the free jets with nominal values. Large proves that a tilt pole larger than 1 and 1/K forces b=a, T below weight 2a+k and tilt coefficient aY, k the weight ±2 of K. Spin provides the next rows.

From the repository root reproduce the generated files of the first commit with
`SW_THREADS=1 PYTHONPATH="$PWD/swarm/X204:$PWD/swarm/X157" swarm/sw run X227 swarm/X227/rows.py ordinary QC first spin --check`.
Incremental build `SW_MEM_GB=5 swarm/sw lean-pressure X227 lake build QS.Proofs.TransverseEndLarge QS.Proofs.TransverseEndSpin`. Pending sources for the signed-end calculations build separately. The shared wrapper queued each of the recent runs for 1–3 minutes.
