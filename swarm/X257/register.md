# Replacement data rows for ORCH

For the revised fifth-order check, add `ClockDiskInputShape` and update the
descriptions of the two unchanged row files. Keep the two C₄₂ and Q₄
entries as they stand. The register itself stays with ORCH.

| File | Contents | Regenerate | Dependencies | State | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| `QS/Data/ClockDiskInputShape.lean` | Free quartic correction and three fifth-order increments of the common pre-solve shape for 25 | `swarm/sw run X257 lean-pressure/gen/clock_disk_shape.py --emit` | none (checked by `ClockDiskInputFiveShape`) | draft X257 | 848d8523179a81e3eb014dff0b37c65c40a55916e87190e2e13b01892fd57bb1 |
| `QS/Data/ClockDiskInputRow52.lean` | `QS.PressurePlace.Quintic.row52`, unrestricted `4320 C₅₂` | `swarm/sw run X257 lean-pressure/gen/clock_disk_five.py --emit` | none (checked against the shared shape by `ClockDiskInputFiveCompare`) | draft X257 | 9c25d23d062c4b8bbf4dcedd25b31101952bebd56d622d25af604037d4a0a6a4 |
| `QS/Data/ClockDiskInputRow54.lean` | `QS.PressurePlace.Quintic.row54`, unrestricted `8640 C₅₄` | `swarm/sw run X257 lean-pressure/gen/clock_disk_five.py --emit` | none (checked against the shared shape by `ClockDiskInputFiveCompare`) | draft X257 | 2e459294d49307a17213d671e9c3625d007985f5f09b006a272ff9e0f6db9c2e |

## Obsolete paths from the earlier consolidation at c684289

* `lean-pressure/QS/Data/ClockDiskInputRow52Part1.lean`
* `lean-pressure/QS/Data/ClockDiskInputRow52Part2.lean`
* `lean-pressure/QS/Data/ClockDiskInputRow52Part3.lean`
* `lean-pressure/QS/Data/ClockDiskInputRow52Part4.lean`
* `lean-pressure/QS/Data/ClockDiskInputRow52Part5.lean`
* `lean-pressure/QS/Data/ClockDiskInputRow54Part1.lean`

The two consolidated files replace the old assembly files under their existing names. Neither the old job nor shared consumers need to change until the new check passes.
