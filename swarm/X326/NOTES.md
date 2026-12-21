STATUS 06:48 | now: matched timing on the passing refactor | since last: all seven targets pass, shared clock proof and stronger tangential lemma | next: adjacent clients and axiom audit

Branch X326, base 17997bb. Read BRIEF.md and rules/lean/PROOF_LANE.md. Pressure-only targeted builds with SW_MEM_GB=4 LEAN_NUM_THREADS=1, no local check.sh. No INBOX. Time limit 10:58.

The seven targets of measure.sh built on both sources. before.txt is the original baseline after warming the same modules. Only proofs differ. The timed refactor build is running. Additional clients are IsodynamicJoinShear, FlatFrontierEstimates and FlatFrontierCollar. Copy axioms.lean into lean-pressure/scratch as X326axioms.lean and run with lake lean.

Common files retain the ZeroJoin prefix, with JoinSetting, High.Join A₀ for any central pairing, and Fixed.Family/Scale indexed by branch. Both pivot tests now use the same proof since γ vanishes when either A or H does. JoinInterpolation handles families of functions on an inward cone and both single-function applications. Magnetic path and rotation derivatives give the tangential derivative of any smooth function at any pairing. Both derivatives used in the Wronskian calculation now satisfy View.Clock. No known GAPs.
