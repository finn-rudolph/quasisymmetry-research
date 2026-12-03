"""X79 brief writer: off-axis stage-9 ranks for exact polynomial tokamaks on the circular-Hessian stratum.
Solov'ev psi = (R^2-1)^2 + c R^2 z^2 at c = 4 (a = 8 = d, b = 0; X25's seed), and X26's family
psi = (q-1)^2 + (c q + d) z^2 + e H6 with a = 8 + 24 e = 2c + 2d - 24 e (circular; X26's seed, which fixes
I(centre) = 1). Usage: python swarm/X79/brief/circular_offaxis.py"""
import json, sys, time
sys.path.insert(0, 'swarm/X25'); sys.path.insert(0, 'swarm/X26')
from flint import nmod_mat
import solovev_certificate as X25
import gs_examples_certificate as X26
from seeds import diagnostics
from linearize import jacobian
pts = [('1', '1/2'), ('1', '1/4'), ('1', '1/10'), ('3/2', '1/5'), ('4/5', '1/3')]
for p in (40009, 40031):
    for Rc, zc in pts:
        t = time.time(); S, X = X25.seed(9, p, c=4, Rc=Rc, zc=zc); dg = diagnostics(S, X)
        r = nmod_mat(jacobian(S, X).tolist(), p).rank()
        print(json.dumps(dict(case='solovev c=4', prime=p, R=Rc, z=zc, rank=r, nullity=S.nunk - r, G=dg['G'],
                              res=dg['residual_max'], sec=round(time.time() - t, 2))), flush=True)
    for (c, d, e) in [('2', '2', '0'), ('3', '1', '0'), ('1', '4', '1/24')]:
        for Rc, zc in pts[:3]:
            t = time.time(); S, X = X26.seed(9, p, c=c, d=d, e=e, Rc=Rc, zc=zc); dg = diagnostics(S, X)
            r = nmod_mat(jacobian(S, X).tolist(), p).rank()
            print(json.dumps(dict(case=f'X26 c={c} d={d} e={e}', prime=p, R=Rc, z=zc, rank=r, nullity=S.nunk - r,
                                  G=dg['G'], res=dg['residual_max'], sec=round(time.time() - t, 2))), flush=True)
