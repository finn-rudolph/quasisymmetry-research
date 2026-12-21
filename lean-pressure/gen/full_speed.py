"""Generate the P5 identities for 23F from X328's conic recurrence.

Run at the repository root with swarm/sw run X329 lean-pressure/gen/full_speed.py.
"""
from conic_lower import lower, write_jets


if __name__ == '__main__':
    write_jets('full', lower('full'), 'FullSpeedLowerJets', 'FullSpeed')
