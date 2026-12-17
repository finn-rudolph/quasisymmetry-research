# X273 · Accepted cluster calculation

Keep the direct comparison in `abcd6dc`. Job **33403879** passed all
eight targets and all 29 axiom queries. The batch ran for 3 h 15 min
21 s and peaked at **405,497,536 KiB**, with 768 GiB reserved. The
stages ran sequentially with one Lean thread. The largest process for
each stage and the batch peak measure different things and do not add.

| Stage | Wall s | User s | System s | Largest process RSS in KiB |
|---|---:|---:|---:|---:|
| ClockProfileSteps proof | 3675.67 | 3175.38 | 450.91 | 135,703,660 |
| ClockProfileIdentity | 7672.18 | 6288.54 | 1311.16 | 401,794,724 |

See `ed0ec16:rounds/R24/cluster_out/X273_symbolic/symbolic_33403879.txt`
and `cb75ed9:swarm/X274/REVIEW.md`. The latter also covers the separate
job 33358497 for the modular checks. Its verified artifacts were reused.

The likely driver of Identity is the mixed row M through order six.
It has 763 decoded terms, compared with 241 for the cubic row and 45
for the quadratic. The coefficient of order six in U² times the mixed
series already uses orders zero through six. Checking the projected
rows separately would repeat much of the same work.

## Optional comparison

The quick review produced one alternative at `d513403`. The first
211 of 881 packed terms use only slots 0 through 24. The experiment
checks seven coefficients of the remaining sum separately, then
resumes the original right fold. That requires an extra generated
input and an additional proof. The accepted version verifies the full
mixed row directly from the solved state. It needs only the three
X273 inputs in [REGISTER.md](REGISTER.md) and X274's Sylvester tests.

ORCH owns comparison job **33424951** at the grouped pin `d94bb28`.
Its outcome is optional. For historical commands see
[parameter terms](cluster/README.md#parameter-terms) and for the
experimental register row see `d513403:swarm/X273/REGISTER.md`.
The [symbolic test](TailShape.lean) and [output](tail.txt) belong to
that experiment. Use the experimental pin to reproduce them.

The 17 December clarification uses roughly 256 GB to prompt a quick
review. A direct proof at this measured peak is acceptable. No extra
optimization or further job is requested by this lane.
