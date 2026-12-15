STATUS 20:14 | now: complete | since last: all transported pairs proved, full pressure check PASS, frozen 18 proved | next: ready for review
# X191 work on 18

The completed proof and verification are in [result.md](result.md). Branch
X191 reuses the former M254 worktree. The inherited proof had two holes.
Commit `43158bd` closes `shift_c03`. Commit `e3d6e2c` closes
`transported_pairs`. No proof obligations remain for 18.

For the interval argument start with `initial_plateau`
in namespace `QS.DiskRadial`. The filename is
`lean-pressure/QS/Proofs/DiskRadialReturn.lean`. A single nonzero ray
suffices by Rolle, density of irrational periods and the intermediate
value property. Circle jets, finite averaging and the allowed frequency
induction are in DiskRadialCircle, DiskRadialAverage and DiskRadialHarmonics.
DiskRadialJets rotates the initial coefficients and assembles one family.

Run `SW_MEM_GB=4 swarm/sw lean-pressure X191 check.sh`. The check audited
14,768 declarations and marked `QS.RadialTransport.proof` frozen and proved.
The separate witness is outside this assignment.
