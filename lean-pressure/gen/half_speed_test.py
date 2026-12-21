"""Half-speed P5 jets for 23H, including the (3,1) wave.

The degree-four columns read X333's checked shape HalfShape.displacement
(gen/conic_shapes.py), which 19π needs anyway, instead of the recurrence.
Replay from the repository root with
    swarm/sw run M332 lean-pressure/gen/half_speed_test.py
"""
from conic_lower import lower, write_jets


if __name__ == '__main__':
    write_jets('half', lower('half'), 'HalfSpeedLowerJets', 'HalfSpeed',
               fourth=('HalfShape.displacement', 'Data.FifthShapeHalf'))
