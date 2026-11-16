"""Certify seven nonzero third-order transforms on certified closed axes.

The a,b boxes are certified by closure_arb.py. Uniform opposite signs at the
nu interval endpoints and a nonvanishing derivative certify one simple root
for every geometry in each box, in particular the exact closed geometry.
"""
import json
from pathlib import Path
from flint import arb,ctx
import sympy as s
import math

ctx.dps=100
OUT=Path('swarm/X31/runs')
A,J,nu,om=s.symbols('A J nu om')
F=4*(2*nu-om)*(J**2+(nu-om)**2)*(3*J**2+6*nu**2-8*nu*om+3*om**2)
G=-8*om*(2*nu-om)*J*(J**2+(nu-om)**2)+4*(3*nu-om)*J**2-2*(20*nu**3-43*nu**2*om+32*nu*om**2-8*om**3)
H=(A*A-1)*(A*F+G)-3*A*om+8*J
stored=json.loads((OUT/'pressure_frequency_solutions.json').read_text())
assert s.expand(H-2*s.sympify(stored['residuals'][0])/nu)==0
symbols=(A,J,nu,om)
def evaluator(expr):
    terms=s.Poly(expr,*symbols).terms()
    def run(values):
        result=arb(0)
        for powers,c in terms:
            term=arb(int(c.p))/int(c.q)
            for value,power in zip(values,powers):
                if power:term*=value**power
            result+=term
        return result
    return run
fn=evaluator(H);dn=evaluator(s.diff(H,nu))
geoms={e['rho']:e for e in json.loads((OUT/'closure_arb.json').read_text())}
out=[]
for branch in json.loads((OUT/'pressure_closed_branches.json').read_text()):
    geom=geoms[branch['rho']]
    assert geom['certified']
    a=arb(geom['center_a'])+arb(0,arb('1e-35'))
    b=arb(geom['center_b'])+arb(0,arb('1e-35'))
    av=(a/b+b/a)/2;ov=1/(a*b).sqrt();jv=arb(branch['rho'])*ov
    center=arb(branch['nu']);r=arb('1e-25')
    low,high=center-r,center+r
    left,right=fn((av,jv,low,ov)),fn((av,jv,high,ov))
    interval=center+arb(0,r)
    derivative=dn((av,jv,interval,ov))
    assert (left<0 and right>0) or (left>0 and right<0)
    assert derivative>0 or derivative<0
    assert interval>0 and (interval-ov>0 or interval-ov<0)
    assert av>1
    fourth=-4*(interval-2*ov)*(interval-ov)**2/5
    assert fourth>0 or fourth<0
    transform=3*interval/(2*ov)
    nonresonance=[]
    for m in range(1,5):
        val=m*transform;k=math.floor(float(val.mid()))
        assert val>k and val<k+1
        nonresonance.append({'m':m,'value':str(val),'strict_integer_interval':[k,k+1]})
    row=dict(rho=branch['rho'],nu_center=branch['nu'],nu_radius='1e-25',
             H_at_left=str(left),H_at_right=str(right),H_nu_on_box=str(derivative),
             nu_minus_omega=str(interval-ov),A_box=str(av),omega_box=str(ov),
             fourth_C42_kappa4=str(fourth),fourth_order_obstructed=True,
             beta_nonresonance=nonresonance,certified=True)
    out.append(row)
    print(json.dumps(row),flush=True)
(OUT/'pressure_closed_arb.json').write_text(json.dumps(out,indent=2)+'\n')
print('CERTIFIED_SEVEN_NONZERO_QUADRUPOLE_CLOSED_AXIS_BRANCHES',flush=True)
