STATUS 19:50 | now: transported_pairs | since last: inherited M254 proof checked, shift_c03 closed in DiskRadialStep | next: flow on a circle and initial plateau, harmonic expansion, check
# X191 work on 18

Use `SW_MEM_GB=4 swarm/sw lean-pressure X191 lake build QS.Proofs.RadialTransport`.
Branch X191 in the former M254 worktree. The inherited baseline had two named
holes. DiskRadialStep now builds with no holes by the third derivative chain
rule on the shifted vertical diameter. DiskRadialCalc and DiskRadialChart
have minor warning cleanups.

The remaining target is DiskRadialJets.transported_pairs (namespace
`QS.DiskRadial`). Plan to bypass the double Fourier argument. A nonzero
jet on a ray forces nonzero values for all small positive radii by Rolle.
The characteristic formula gives two periods on each angular circle.
An irrational ratio makes the periods dense, contradicting centering.
The intermediate value property then fixes the same rational on the
whole interval. On this interval shift a homogeneous jet at longitude
zero by the characteristic formula, project onto allowed frequencies
and rotate the real coefficients explicitly.
