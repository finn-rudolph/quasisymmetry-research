# M213 result (draft, updated at the end)

GAP: `QS.PressureInput.c43_input` is proved up to four named `sorry` lemmas, the Boolean kernel checks of degree 4
`a4_check`, `b4_check`, `pu_check`, `pv_check` (`lean-pressure/QS/Lib/PressureQuarticChecks.lean`). Each is one
`decide +kernel` evaluation of the frozen operations against a literal table; each exceeds the workstation's 4 GB
(killed for memory). Their replays are cluster request `stages` (`swarm/M213/cluster/README.md`, commit ef7444c).
