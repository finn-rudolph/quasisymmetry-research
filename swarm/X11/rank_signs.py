"""Audit the signed rank cross at saved unit-u decimal checkpoints.
This reads coefficients only; it does not correct or certify feasibility.
"""
import sys,json
from unit_chart import unit_mk,load_vec
import numpy as np
S=unit_mk(11,.3);bp=int(np.where(S.bfree==S.A.index[(1,0,0)])[0][0])
for path in sys.argv[1:]:
    y=load_vec(path);beta=float(y[S.off[3]]);betap=float(y[S.off[3]+bp]/.3)
    print(json.dumps(dict(file=path,beta=beta,beta_p=betap,signed_E=beta*betap)),flush=True)
