"""Kernel filtration of the stage-9 axis Jacobian by earliest nonzero level.

Each dimension is the kernel with all coefficients of level < k constrained to zero.
"""
import sys
import random
import json
from flint import nmod_mat
sys.path.insert(0, 'swarm/X79/brief')
from axis_seed import axis_seed, jacobian
from axis_strata import generic

p = 40009
L = 9
cases = [('solovev' + str(c), dict(F=(0, 0, 1), P=(0, -8 - 2*c))) for c in (2,4)]
for round_hessian in (True,False):
    cases.append(('random ' + str(round_hessian), generic(random.Random(222), circular=round_hessian)[0]))
for name, data in cases:
    s, x, _ = axis_seed(L, p, **data)
    A = jacobian(s, x)
    nullities = []
    for k in range(1,L+1):
        a = A[:,s.collev >= k]
        nullities.append(a.shape[1]-nmod_mat(a.tolist(), p).rank())
    print(json.dumps(dict(case=name, prime=p, stage=L, tail_dims=nullities,
                     graded_dims=[d-e for d,e in zip(nullities, nullities[1:]+[0])])), flush=True)
