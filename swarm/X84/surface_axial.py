"""Second-order C7 normal determinant with the stationary position constant.

Retain every coefficient in the moving position. Uses X78's raw Taylor rows.
"""
import sys
from pathlib import Path
from flint import fmpq as Q
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X78'))
from critical_second import Two

def main(side):
    m=Two()
    c,ic,d,id,x,U,V,Z,b=m.r.gens()[:9]
    if side=='c':
        pos,stat,inv,i,k,nidx=c,d,id,0,2,6
        velocity=(4*c+10*d+x)*id/32
        at=(velocity,m.zero,velocity*id/8)
        tangent=lambda p:m.red(p.derivative(5)+id*p.derivative(7)/8)
    else:
        pos,stat,inv,i,k,nidx=d,c,ic,2,0,5
        velocity=(4*d+10*c+x)*ic/32
        at=(m.zero,velocity,m.zero)
        tangent=lambda p:p.derivative(6)
    gs=list(m.r.gens())
    gs[5:8]=[m.red(z) for z in at]
    sub=lambda p:m.red(p.compose(*gs))
    rows=m.second(('H30','W30','W31','H40','H41','H42'))
    N={name:(sub(p.derivative(nidx)),sub(p.derivative(7)),sub(q)) for name,(p,q,h) in rows.items()}
    a,z,f=N['H30'];aa,zz,ff=N['W30']
    det=m.red(a*zz-aa*z)
    nn=m.red(z*ff-zz*f)
    zn=m.red(aa*f-a*ff)
    assert det
    forms={}
    for name,(p,q,h) in rows.items():
        a0,z0,f0=N[name]
        assert not m.red(a0*nn+z0*zn+f0*det)
        col=m.red(sub(tangent(q))*det+sub(tangent(p.derivative(nidx)))*nn+sub(tangent(p.derivative(7)))*zn)
        off=m.red(sub(h)*det**2+det*(sub(q.derivative(nidx))*nn+sub(q.derivative(7))*zn)
                  +sub(p.derivative(nidx).derivative(nidx))*nn**2/2
                  +sub(p.derivative(nidx).derivative(7))*nn*zn+sub(p.derivative(7).derivative(7))*zn**2/2)
        forms[name]=col,off
    def remove(name,j):
        b0,c0,_=N[name]
        v,w=forms['H30'][j],forms['W30'][j]
        return m.red(det*forms[name][j]-b0*(zz*v-z*w)-c0*(a*w-aa*v))
    L,O=remove('W31',0),remove('W31',1)
    assert L
    eqs=[]
    for name in ('H40','H41','H42'):
        f=m.red(remove(name,1)*L-remove(name,0)*O)
        f=m.red(f*c**f.degrees()[1]*d**f.degrees()[3])
        fac=f.factor()[1]
        keep=[q for q,k0 in fac if q not in (c,d,b,6*stat+x,4*pos+10*stat+x)]
        assert len(keep)==1,[(str(q)[:100],k) for q,k in fac]
        # C7's two top-coefficient identities require these two values at either orientation.
        gs=list(m.r.gens())
        gs[4]=-Q(18,5)*stat
        gs[m.r.names().index('hF')]=Q(1818,25)*stat**2
        pol=m.red(keep[0].compose(*gs))
        sy=sp.sympify(str(pol).replace('^','**'))
        eqs.extend(sp.Poly(sy,sp.Symbol(m.r.names()[i])).all_coeffs())
    # d (or c) != 0. Extract just enough constraints to test the constant-position case.
    eqs=list(map(sp.factor,eqs))
    print('moving',side,'coefficient equations',*eqs,sep='\n',flush=True)
    z=sp.Symbol(m.r.names()[k])
    eqs=[sp.factor(e/z**sp.factor_terms(e).as_powers_dict().get(z,0)) for e in eqs if e!=0]
    gs=sorted(set.union(*(e.free_symbols for e in eqs)),key=str)
    iv=sp.Symbol('inv')
    basis=sp.groebner(eqs+[iv*z-1],iv,*gs,order='grevlex')
    print('basis',list(basis),flush=True)
    print('complete')

if __name__=='__main__':
    main(sys.argv[1])
