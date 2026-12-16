# Replacement data rows for ORCH

At c684289b20d769ca1e0e3b4ae5d7d2ff91baa7bb, preserve the two C₄₂ and Q₄ entries as they stand. Replace all eight entries for the degree-five rows by these two.

| File | Contents | Regenerate | Dependencies | State | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| `QS/Data/ClockDiskInputRow52.lean` | `QS.PressurePlace.Quintic.row52`, unrestricted `4320 C₅₂` | `swarm/sw run X257 lean-pressure/gen/clock_disk_five.py --emit` | none (generated for 25, checked jointly by `ClockDiskInputFive*`) | draft X257 | 9c25d23d062c4b8bbf4dcedd25b31101952bebd56d622d25af604037d4a0a6a4 |
| `QS/Data/ClockDiskInputRow54.lean` | `QS.PressurePlace.Quintic.row54`, unrestricted `8640 C₅₄` | `swarm/sw run X257 lean-pressure/gen/clock_disk_five.py --emit` | none (generated for 25, checked jointly by `ClockDiskInputFive*`) | draft X257 | 2e459294d49307a17213d671e9c3625d007985f5f09b006a272ff9e0f6db9c2e |

## Obsolete paths

* `lean-pressure/QS/Data/ClockDiskInputRow52Part1.lean`
* `lean-pressure/QS/Data/ClockDiskInputRow52Part2.lean`
* `lean-pressure/QS/Data/ClockDiskInputRow52Part3.lean`
* `lean-pressure/QS/Data/ClockDiskInputRow52Part4.lean`
* `lean-pressure/QS/Data/ClockDiskInputRow52Part5.lean`
* `lean-pressure/QS/Data/ClockDiskInputRow54Part1.lean`

The two consolidated files replace the old assembly files under their existing names. Neither the old job nor shared consumers need to change until the new check passes.
