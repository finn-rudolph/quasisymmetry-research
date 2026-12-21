"""Half-speed P5 jets for 23H, including the (3,1) wave.

Replay from the repository root with
    swarm/sw run X330 lean-pressure/gen/half_speed_test.py
"""
from conic_lower import lower, write_jets


if __name__ == '__main__':
    write_jets('half', lower('half'), 'HalfSpeedLowerJets', 'HalfSpeed')
