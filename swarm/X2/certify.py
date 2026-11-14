"""Reproduce X2's extension identities at A,C,D and a low-order solution jet.

Set M12_PRIME=P1_PRIME to one of 33554393,67108859 before invoking through swarm/sw.
"""
from obstruction import audit, P
print('X2 exact extension certificate; prime',P,flush=True)
for case in ('seed:A','seed:C','seed:D','sol:5'):
    audit(9,case)
print('ALL CHECKS PASSED',flush=True)
