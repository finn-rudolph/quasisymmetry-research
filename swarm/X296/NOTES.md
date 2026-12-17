STATUS 06:37 | now: X164 quadratic P5 control | since last: checked conic and transport interfaces | next: specialize the pressure recurrence and send the closed check to ORCH
The particular Lower.Given of X264 and X254pair cannot be assumed on the
quadratic data. Use Lower.input_ok on the same geometry with all pairs
removed for the chart alone. Use PressureQuartic.QInsOk for the actual
sources, including a₂₂ = -V k z, b₂₂ = V (k² - A), z = -Dk/n.
Plan one direct kernel calculation through degree four, reducing z² and
specializing using X264's Scaled.check. The only generated data needed
should be the algebraic profiles, with a draft row for
QS/Data/ClockQuadraticExample.lean. ORCH please reserve that name.
Expect a cluster request for the final closed calculation as in X264.
No change planned to shared conic modules. See the brief for the
workstation lock and the pressure guide for end checks.
