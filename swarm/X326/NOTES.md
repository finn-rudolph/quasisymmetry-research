STATUS 06:25 | now: all six join and flat roots build | since last: unified setting, interpolation, mean, paths, tests, fixed-scale limits and conclusion | next: remaining simplifications, matched measurements and axiom audit

Branch X326, base 17997bb. Read BRIEF.md and rules/lean/PROOF_LANE.md. Pressure-only targeted builds with SW_MEM_GB=4 LEAN_NUM_THREADS=1, no local check.sh. No INBOX. Time limit 10:58.

The first passing cleanup builds ZeroPairingJoin, IsodynamicZeroPairingJoin, IsodynamicNonzeroPairingJoin, FlatFrontierMean, FlatFrontierEstimatesInterpolate and IsodynamicJoinGeometry. Common files retain the ZeroJoin prefix, with JoinSetting, High.Join A₀ for any central pairing, and Fixed.Family/Scale indexed by the branch. Both pivot tests now use the same proof since γ vanishes when either A or H does. JoinInterpolation handles families of functions on an inward cone and both single-function applications. No changes to frozen files.

Next, simplify tangential specialization and derivatives of invariants. Remove the last unmentioned helper in IsodynamicJoinShearTransfer. Use measure.sh on the original and new sources after warming each cache, then #print axioms of the affected statements. The initial benchmark of the six targets before changes passed (the matched run will include the additional touched modules). No known GAPs.
