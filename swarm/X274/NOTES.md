STATUS 11:24 | now: DONE for both mixed profiles | since last: 33358497 passed 4 roots and 33403879 passed 29 | next: ORCH integration and joint review with X273

See [result.md](result.md) for the calculation, pins and measurements.
The two cluster logs match the committed copies at `811409c`. Both runs
finished with only the three standard axioms. No X274 job or proof
obligation remains. The earlier requests and pilot estimates are superseded.

Review `QS.Lib.ClockMixedPoleProjection` at `abcd6dc` together with
[ClockSylvesterApplication](../../lean-pressure/QS/Lib/ClockSylvesterApplication.lean).
The shared seven polynomials are identified by `fast_agrees` and
`linear_agrees`. Check the transport to the actual cells, the guarded
determinant identities and specialization at both roots of the quadratic.
The [generator row](REGISTER.md) is unchanged.
