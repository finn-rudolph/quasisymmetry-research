# Last updated 2026-11-21 09:39 by X38 (Codex)
"""Focused controls: cancellation-prone Pade projection, curve interpolation,
and a deliberate numerator fault in the measured certificate checker.
Run through swarm/sw run X38; outputs stay in this lane's work directory.
"""
import json
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
from flint import nmod_poly
import probe
import plane_samples as ps

root=Path('swarm/X38/work/controls');root.mkdir(parents=True,exist_ok=True)
P=65521
X=np.ones((100,2),dtype=np.int64);X[:,1]=P-1
np.savez(root/'cancel.npz',P=P,t0=0,ser=X)
probe.degree(NS(series=str(root/'cancel.npz'),margin=20,tails=True,factor=False,save=str(root/'cancel.D.txt')))
_,D=ps.load_den(root/'cancel.D.txt')
assert D.degree()==1 and not int(D(1))
print('CONTROL independent projections detect opposite poles despite zero sum',flush=True)

def save(path,F):
    path.write_text('Last updated %s by X38 (Codex)\nP %d\n%s\n'%(
        probe.stamp(),P,' '.join(str(int(c)) for c in F.coeffs())))

g=nmod_poly([0,1],P)
H=(g-6)*(g+12)*(g+3);save(root/'horizontal.D.txt',H)
H2=(g-6)*(g+12)*(g+4);save(root/'horizontal2.D.txt',H2)
for a in range(101,115):
    V=nmod_poly([0,0,a+1,1],P)
    df=root/('v%d.D.txt'%a);save(df,V)
    m=dict(P=P,axis='s',fixed=a,D_file=df.name,D_sha256=probe.cl.sha256_file(df),
           full_line_identity=True,signature=dict(core='toy',structure='toy'))
    (root/('v%d.meta.txt'%a)).write_text('Last updated %s by X38 (Codex)\n'%probe.stamp()+json.dumps(m)+'\n')
ps.assemble(NS(horizontal=str(root/'horizontal.D.txt'),directory=str(root),
               output=str(root/'curve.npz'),anchor=2,
               check_horizontal=[str(root/'horizontal2.D.txt'),'3']))
C=np.load(root/'curve.npz')['D']
expected=np.zeros((4,4),dtype=np.uint32)
for i,j,c in [(2,3,1),(1,3,6),(0,3,-72),(3,2,1),(2,2,7),(1,2,-66),(0,2,-72)]:expected[i,j]=c%P
assert np.array_equal(C,expected)
print('CONTROL interpolation recovers planted curve including vertical factors',flush=True)

try:
    probe.verify(NS(system='swarm/X38/work/l11.json',structure='swarm/X38/work/l11_best_degasc.st',
                    series='swarm/X38/work/l11_best_degasc_ser_2147483647.npz',
                    denominator='swarm/X38/runs/D_l11_best_degasc.txt',fault=True))
except AssertionError as e:
    assert str(e)=='full polynomial certificate identity fails'
    print('CONTROL numerator +1 fault rejected by full-row checker',flush=True)
else:
    raise AssertionError('fault was not detected')
(root/'zero.D.txt').write_text('Last updated %s by X38 (Codex)\nP 2147483647\n0\n'%probe.stamp())
try:
    probe.verify(NS(system='swarm/X38/work/l11.json',structure='swarm/X38/work/l11_best_degasc.st',
                    series='swarm/X38/work/l11_best_degasc_ser_2147483647.npz',
                    denominator=str(root/'zero.D.txt'),fault=False))
except AssertionError as e:
    assert str(e)=='zero denominator is not a certificate'
    print('CONTROL zero denominator rejected',flush=True)
else:
    raise AssertionError('zero denominator was accepted')
print('ALL CONTROLS PASS',flush=True)
