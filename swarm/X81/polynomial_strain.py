"""X26 polynomial family in unit-vertical-Hessian flux coordinates, with the
Saint-Venant eigenstrain recursion. D=d/B and E=e/B, B=c+d-12e.
"""
import argparse
from fractions import Fraction as Q
from math import comb
from axis_strain import Poly,mon,setup,solve
from qslib import singular

def make(n,p,ch,branch):
    names=['g','ell','E']+(['D'] if branch!='d0' else [])+['l','t']
    cast,gens=setup(names,p)
    params=dict(zip(names,gens))
    g,ell,E,l,t=(params[name] for name in ['g','ell','E','l','t'])
    D=params.get('D',cast(0))
    C=1-D+12*E
    P=(ell-12*E)/4
    Poly.scalar=staticmethod(cast);Poly.degree=n+2
    R=1+mon(1,1);q=R*R;y=mon(1,0,1);y2=y*y
    # Express around q=1, avoiding cancellation in the low coefficients.
    v=((q-1)*(q-1)*(P+(q+2)*E) + y2*(q*C+D-q*q*12*E)+8*q*y2*y2*E)*cast(Q(1,2))
    assert v.get((0,2))==cast(Q(1,2)) and v.get((2,0))==ell/2
    W=v;pw=v
    for i in range(2,(n+2)//2+1):
        pw=pw*v
        W+=pw*cast(Q(comb(2*i-2,i-1),i*2**(i-1)))*(D*g)**(i-1)
    if ch=='u':a,b=cast(1),t
    else:a,b=cast(0),cast(1)
    rows=solve(W,g,l,a,b,n,cast)
    return names,rows

def project(n,p,ch,branch,angular):
    raw,rows=make(n,p,ch,branch)
    names=[x for x in raw if x not in ('l','t')]
    if angular=='nz':names+=['L']+(['h'] if ch=='u' else [])
    elif ch=='u':names+=['t']
    cast,gens=setup(names,p)
    var=dict(zip(names,gens)); zero=cast(0)
    eqs=[]
    for j,r,b,f in rows:
        arr=f.to_dict()
        if angular=='nz':
            powers=[m[-2]-m[-1] for m in arr]
            mi=min(powers)
            assert all((a-mi)%2==0 for a in powers)
        s=zero
        for m,co in arr.items():
            v=cast(int(co) if p else Q(str(co)))
            for name,a in zip(raw[:-2],m[:-2]):v*=var[name]**a
            if angular=='nz':
                v*=var['L']**((m[-2]-m[-1]-mi)//2)
                if m[-1]:v*=var['h']**m[-1]
            else:
                if m[-2]:continue
                if m[-1]:v*=var['t']**m[-1]
            s+=v
        if s:
            eqs.append(s)
            if j<=2:print('low',j,r,b,s,flush=True)
    if branch=='delta0':eqs.append(var['g']*var['D']*(var['ell']-4*var['E'])-4)
    guard=var['g']*var['ell']*(var['ell']-12*var['E'])
    if angular=='nz':guard*=var['L']
    # Nonzero pressure P' in class T is equivalent to 4P+C !=0.
    guard*=var['ell']+1-var.get('D',zero)
    return names,eqs,guard

def main(a):
    names,eqs,guard=project(a.n,a.prime,a.chart,a.branch,a.angular)
    print('vars',names,'rows',len(eqs),'sizes',[len(v) for v in eqs],flush=True)
    if a.inspect:return
    txt=singular.ring(a.prime,names)+'\n'+singular.ideal(eqs,variables=names,char=a.prime)+'\n'
    txt+='ideal G=std(I);\n'+singular.emit('guard','reduce(('+singular.poly(guard)+')^8,G)')+'\n'
    if a.basis:txt+=singular.emit('basis','G')+'\n'
    out=singular.run(txt,timeout=a.timeout,max_rss_gb=1.5)
    if not out.ok:
        print(out.reason,out.errors[:200]);raise SystemExit(3)
    print(out.values,flush=True)
    if out.values['guard']!='0':
        print('not excluded at this cutoff');raise SystemExit(3)
    print('PASS')
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('branch',choices=['d0','delta0','general'])
    ap.add_argument('chart',choices=['u','w'])
    ap.add_argument('angular',choices=['nz','zero'])
    ap.add_argument('n',type=int)
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--timeout',type=int,default=30)
    ap.add_argument('--basis',action='store_true')
    ap.add_argument('--inspect',action='store_true')
    main(ap.parse_args())
