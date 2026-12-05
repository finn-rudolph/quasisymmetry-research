"""All thirteen initial forms at ONE fixed parabolic profile for every spin weight.
The profile and the exact level-two slope equation are substituted before taking faces.
"""
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path("swarm/X78").resolve()))
from logarithmic_faces import build, PARAMS

ring,g,row=build()
names=list(g)
T=g["x7"]  # spare ring generator, repurposed only in the target of composition
x,z,l=g["x0"],g["z0"],g["l0"]
rename_T=names.index("x7")
zstart=names.index("z0")
xj=[x]
speeds={"x7":-T*l/2, "x0":T**2*z-x*x}
for root in ('l','z'):
    for j in range(7): speeds[f'{root}{j}']=g[f'{root}{j+1}']
def deriv(f):
    return sum((f.derivative(names.index(k))*s for k,s in speeds.items()),ring.constant(0))
for j in range(7): xj.append(deriv(xj[-1]))
prof=dict.fromkeys(PARAMS,0)
prof.update(omF=4,lFF=-4,mFFF=8)
env={**g,**{k:ring.constant(v) for k,v in prof.items()},**{f'x{i}':f for i,f in enumerate(xj)}}

def faces(layers,w):
    mn=min(i-w*j for i,j in layers)
    return {k for k in layers if k[0]-w*k[1]==mn}

for key in ["C3","L4_W11","W30","W31"]+[f"H{n}{v}" for n in (3,4) for v in range(n+1)]:
    raw=row(key)
    shift=min(raw)
    eq=sum((T**(i-shift)*f.compose(*(env[k] for k in names)) for i,f in raw.items()),ring.constant(0))
    assert eq
    layers=set()
    # A normalised term can be nonzero on this ansatz only when it is a pure
    # T^i z^j. Those terms give distinct A^j inside any given face.
    pure=set()
    for exp,cf in eq.terms():
        i=int(exp[rename_T])+shift
        j=int(sum(exp[zstart:zstart+8]))
        layers.add((i,j))
        if sum(exp)==exp[rename_T]+exp[zstart]:
            pure.add((i,j))
    cuts={F(0),F(2)}
    for i,j in layers:
        for a,b in layers:
            if j==b: continue
            w=F(i-a,j-b)
            if 0<w<2 and (i,j) in faces(layers,w) and (a,b) in faces(layers,w):
                cuts.add(w)
    cuts=sorted(cuts)
    tests=cuts[:-1]+[(a+b)/2 for a,b in zip(cuts,cuts[1:])]
    failures=[(w,sorted(faces(layers,w)&pure)) for w in tests if faces(layers,w)&pure]
    print(key,'changes',','.join(map(str,cuts)),'obstructed sample strata',failures,flush=True)
    if failures:
        print("NO CERTIFICATE: flat initial residue fails"); raise SystemExit(3)
print("Every weight 0 <= w < 2 passes all thirteen specialised initial forms and the slope at this profile.")
