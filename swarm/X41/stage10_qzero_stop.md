Last updated 2026-11-23 01:02 by X41 (Codex), structural assistant

# q=T=0 checkpoint and requested stop

The exact full17-row stage10 computation over the cubic field

    1515r^3-6408r^2+4484r+144=0, z=(2r+6)/3

printed DIM0, VDIM9 and zero reductions of U,V,W. Its saved basis is
`runs/stage10_qzero_exact_basis.sing` (6905bytes). The entire cubic is
irreducible modulo65521, so this one field computation covers all three
conjugate parameter pairs. All original parameter guards were checked in
the input generator.

The explicit source-membership matrix for U,V,W was still being computed
when the orchestrator requested wrap-up. It was stopped at that request,
after the last logged elapsed4863.95s and peak child RSS219720KB. The run
had a full10800s budget and900000KB soft boundary; neither limit caused the
stop. No mathematical exclusion or failure is inferred from the interruption.

The exec session81581 closed with exit130 after explicit interrupt. A second
poll reported Unknown process id, confirming the session was reaped. All other
structural-assistant sessions had already finished naturally. No owned active
session remains.

Retained files are `stage10_qzero_exact.py`, its generated `.sing` input,
`runs/stage10_qzero_exact.txt`, `runs/stage10_qzero_exact_singular.txt`,
the basis checkpoint above, and the progress JSON. The earlier
`runs/stage10_qzero_exact.json` belongs to the previous200MB scheduling-boundary
attempt; this note records the later run's actual final status.

Evidence remains an exact solver CLAIM until the explicit source-membership
certificate or an independent equivalent proof is completed. A continuation
should load the saved basis and seek the missing lift, without redoing the
already completed basis calculation. It should record child PIDs and handle a
stop flag so a future requested stop can preserve an explicit child wait status.
