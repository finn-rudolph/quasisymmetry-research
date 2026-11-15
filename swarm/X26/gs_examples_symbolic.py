"""Exact symbolic force balance, profile and geometry guards. X26 only."""
import json
from pathlib import Path
import sympy as s
from gs_examples_certificate import CASES

R,z,c,d,e,q0=s.symbols('R z c d e q0',real=True)
q=R**2
H=q**3-12*q**2*z**2+8*q*z**4-3*q+2
psi=(q-1)**2+(c*q+d)*z**2+e*H
lap=s.diff(psi,R,2)-s.diff(psi,R)/R+s.diff(psi,z,2)
assert s.simplify(lap-(8+2*c)*R**2-2*d)==0
assert s.simplify(s.diff(H,R,2)-s.diff(H,R)/R+s.diff(H,z,2))==0
I=s.sqrt(q0-4*d*psi)
BR=s.diff(psi,z)/R; BP=I/R; BZ=-s.diff(psi,R)/R
JP=s.diff(BR,z)-s.diff(BZ,R)
JR=-s.diff(BP,z); JZ=s.diff(R*BP,R)/R
pp=-8-2*c
assert s.simplify(s.diff(R*BR,R)/R+s.diff(BZ,z))==0
assert s.simplify(JR+(-2*d/I)*BR)==0
assert s.simplify(JZ+(-2*d/I)*BZ)==0
assert s.simplify(JP+pp*R+(-2*d/I)*BP)==0
force=[JP*BZ-JZ*BP, JZ*BR-JR*BZ, JR*BP-JP*BR]
assert s.simplify(force[0]-pp*s.diff(psi,R))==0
assert s.simplify(force[1])==0
assert s.simplify(force[2]-pp*s.diff(psi,z))==0
records=[]
for name,pars in CASES.items():
    subs={c:s.Rational(pars['c']),d:s.Rational(pars['d']),e:s.Rational(pars['e'])}
    at={R:s.Rational(pars['Rc']),z:s.Rational(pars['zc'])}
    flux=s.expand(psi.subs(subs)); flux_c=flux.subs(at)
    axisI2=1+4*subs[d]*flux_c
    sq=axisI2-4*subs[d]*flux
    br=s.diff(flux,z)/R; bz=-s.diff(flux,R)/R
    F=s.factor(br**2+bz**2+sq/R**2)
    G=s.factor(br*s.diff(F,R)+bz*s.diff(F,z))
    cross=s.diff(F,z)*s.diff(G,R)-s.diff(F,R)*s.diff(G,z)
    pprime=pp.subs(subs)
    out=dict(case=name,psi_center=flux_c,Iaxis_squared=axisI2,
             B=[br.subs(at),1/at[R],bz.subs(at)],
             gradp=[pprime*s.diff(flux,R).subs(at),0,pprime*s.diff(flux,z).subs(at)],
             C=pprime,D=-2*subs[d],F=F.subs(at),G=G.subs(at),
             cross_phi=s.factor(cross.subs(at)),
             axis_hessian=[s.diff(flux,R,2).subs({R:1,z:0}),s.diff(flux,R,z).subs({R:1,z:0}),s.diff(flux,z,2).subs({R:1,z:0})],
             J_dot_B=s.factor(-pprime+2*subs[d]*F.subs(at)))
    assert out['G'] and out['cross_phi'] and out['C'] and out['J_dot_B']
    assert out['axis_hessian'][0]>0 and out['axis_hessian'][2]>0 and out['axis_hessian'][1]==0
    clean={k:[str(v) for v in value] if isinstance(value,list) else str(value) for k,value in out.items()}
    records.append(clean);print(json.dumps(clean),flush=True)
Path('swarm/X26/runs/gs_examples_symbolic.json').write_text(json.dumps(records,indent=2)+'\n')
print('FULL PARAMETRIC FORCE BALANCE, GS IDENTITY, THREE EXACT GUARDS PASSED',flush=True)
