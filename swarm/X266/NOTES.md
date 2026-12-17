STATUS 18:29 | now: DONE D1–D3 | since last: verified the X270 examples and documented the inputs | next: ORCH integration and handoff to X270

[Result](result.md) and [verification](verification.txt) cover the direct joint check at d306801 and all three unconditional applications at 7bf1c5c. No new admissions or outstanding runs. In this checkout Fast.classify and EndPlace.divergent_table inherit Rates.third_projection_raw through Fast.table.

ORCH please relay [inputs.md](inputs.md) to X270. The generic modules ClockDivergentJet, ClockDivergentRow and ClockDivergentEliminate are unchanged from 3d433a6. The example uses one power of h per wave degree, so the scaled slots fit the integer jet directly. Keep the main JOBS register and merge the X257 dependencies from c7ff9ab and d306801 only once.
