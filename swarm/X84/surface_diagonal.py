"""Lift C7's diagonal obstruction with the position ratio r also a variable.

At the closed point r=1, all four displacements must be allowed in m*I.
"""
import sys
from pathlib import Path
import sympy as sp
from flint import fmpq as Q
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X78'))
from critical_lift import Lift
from critical_syzygy import BASE
from qslib import singular

def main():
    m=Lift()
    rows=m.evaluate(BASE)
    r,U,V,Z=sp.symbols('r U V z')
    fp=[]
    ts=[];ws={}
    for name,(p,q) in rows.items():
        weights={int(e[0]-e[1]+e[2]-e[3]-e[7]) for e,cf in p.terms()}
        assert len(weights)<=1
        ws[name]=next(iter(weights),0)
        pp=sum(sp.Rational(int(cf.numerator),int(cf.denominator))*r**int(e[2]-e[3])*U**int(e[5])*V**int(e[6])*Z**int(e[7]) for e,cf in p.terms())
        fp.append(sp.Poly(sp.cancel(pp*r**10),r,U,V,Z))
    def string(p):
        return '+'.join(f'({co})*r^{a}*U^{b}*V^{c}*z^{d}' for (a,b,c,d),co in p.terms()) or '0'
    # Direct global syzygies. Inverting a polynomial nonzero at the point does
    # not change the vector space of syzygy values there.
    body='ring B=0,(r,U,V,z),dp; short=0; ideal I='+','.join(map(string,fp))+';\n'
    body+='module S=syz(I); matrix M=matrix(S); ideal ck=ideal(matrix(I)*M);\n'+singular.emit('check','size(ck)')+'\n'
    body+='ring C=0,(v0),dp; map e=B,1,1/8,1/8,0; matrix K=e(M);\n'+singular.emit('zero','size(e(I))')+'\n'
    body+='int i,j; for(i=1;i<=nrows(K);i++){for(j=1;j<=ncols(K);j++){if(K[i,j]!=0){print("VAL "+string(i)+" "+string(j)+" "+string(K[i,j]));}}}\n'
    body+=singular.emit('n','ncols(K)')
    out=singular.run(body,timeout=100,max_rss_gb=2)
    if not out.ok:print(out.summary(),out.error_lines[:4]);raise SystemExit(3)
    print('global syzygies checked, evaluation at r=1',out.values,flush=True)
    assert out.values['check']==out.values['zero']=='0'
    mat=sp.zeros(int(out.values['n']),len(BASE))
    for line in out.output.splitlines():
        if line.startswith('VAL '):
            _,i,j,x=line.split();mat[int(j)-1,int(i)-1]=sp.Rational(x)
    red,piv=mat.rref()
    c,ic,d,id_,x,uu,vv,zz=m.r.gens()[:8]
    gs=list(m.r.gens());gs[2:4]=[c,ic]
    gs[5:8]=[m.one/8,m.one/8,m.zero]
    defects=[]
    for i in range(len(piv)):
        value=m.zero
        for a,(key,(p,q)) in zip(red.row(i),rows.items()):
            if a:
                scale=ws[key]
                value+=Q(int(a.p),int(a.q))*(c**(-scale) if scale<=0 else ic**scale)*q.compose(*gs)
        value=m.red(value)
        if value:
            print('evaluated coefficient vector',list(red.row(i)),'defect',value.factor(),flush=True)
            defects.append(value)
    print('rank',len(piv),'nonzero defects',len(defects),flush=True)
    print('complete')
if __name__=='__main__':main()
