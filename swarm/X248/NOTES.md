STATUS 13:14 | now: witness 15 in lean-pressure | since last: found the local jet evaluations and radial control | next: construct the local polynomial flow and solve the free columns

The physical half uses RankOneDiskWitness.radial, the HasRows fields and the moment radius.
For the local wave solve k' = k x, x' = 2y² - k²/4, y' = -2xy near (1, 1, 1/2).
Both k²y and x²+y²+k²/4 are conserved. Work on an open interval where k and x stay positive.
Use RankMixed.slice20, slice31, slice32 on this interval. RankSlice.row_identities assumes
the entire line, so use the local polynomial jets underlying it. The degree-two prescription
simplifies to f₂' = 24y³ + 63y² - 18y. For f₃ integrate -initial₃₀/(3K) using coefficient
smoothness and RankDisk.row_zero_of_b. No periodicity or physical realization of the wave.
