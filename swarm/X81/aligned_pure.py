"""Project the pure meridional strain charts at the horizontal Killing exponent."""
import argparse
from fractions import Fraction as Q
from aligned_axis import make
from higher import setup
from qslib import singular

def build(n,p,branch,polar='shear'):
    fixed={'u':0,'w':1} if polar=='shear' else {'u':1,'w':0}
    names,rr,_,rows,_=make(n,p,fixed)
    prof=[k for k in names if k[0] in 'vs' and k[1:].isdigit()]
    new=['ell','g']+(['t'] if branch=='tilt' else [])+prof
    cast,gens=setup(new,p); var=dict(zip(new,gens));ctx=gens[0].context()
    polys=[]
    for m,kind,j,f,shift in rows:
        terms=[]
        for e,c in f.to_dict().items():
            s=dict(zip(names,e))
            if branch=='axis' and s['tau']:continue
            power=s['d']-sum((int(k[1:])+1)*s[k] for k in prof)
            terms.append((power,s['tau'],s['ell'],tuple(s[k] for k in prof),c))
        if not terms:continue
        low=min(v[0] for v in terms);lo2=min(v[1] for v in terms)
        dd={}
        for d,t,ell,pr,c in terms:
            assert (d-low)%2==0 and (t-lo2)%2==0
            key=(ell,(d-low)//2)+(((t-lo2)//2,) if branch=='tilt' else ())+pr
            dd[key]=c
        polys.append((m,kind,j,ctx.from_dict(dd)))
    def primitive(f):
        if not f:return f
        deg=f.term_content().degrees()
        for k in ('ell','g','t'):
            if k in var and deg[new.index(k)]:f=f//(var[k]**int(deg[new.index(k)]))
        return f/f.leading_coefficient()
    polys=[(m,k,j,primitive(f)) for m,k,j,f in polys]
    undone=list(prof)
    while True:
        choice=None
        for z in undone:
            for m,k,j,f in polys:
                i=new.index(z)
                if int(f.degrees()[i])!=1:continue
                den=f.derivative(i)
                if len(den)!=1:continue
                if any(den.degrees()[new.index(h)] for h in prof):continue
                choice=(z,m,k,j,f,den);break
            if choice:break
        if choice is None:break
        z,m,kind,j,f,den=choice
        num=var[z]*den-f
        print('pivot',z,'at',m,kind,j,'denominator',den,'numerator size',len(num),flush=True)
        i=new.index(z)
        def sub(F):
            degree=int(F.degrees()[i])
            if degree==0:return F
            grp=[{} for _ in range(degree+1)]
            for e,c in F.to_dict().items():
                j=e[i];ee=e[:i]+(0,)+e[i+1:];grp[j][ee]=c
            out=cast(0)
            for j,dd in enumerate(grp):
                if dd:out+=ctx.from_dict(dd)*(num**j)*(den**(degree-j))
            return primitive(out)
        polys=[(m,k,j,H) for m,k,j,F in polys if (H:=sub(F))]
        undone.remove(z)
    outnames=[k for k in new if k not in prof or k in undone]
    cast,gs=setup(outnames,p);ctx=gs[0].context()
    indices=[new.index(k) for k in outnames]
    out=[(m,k,j,ctx.from_dict({tuple(e[i] for i in indices):c for e,c in F.to_dict().items()})) for m,k,j,F in polys]
    return outnames,out

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('branch',choices=['tilt','axis'])
    ap.add_argument('n',type=int)
    ap.add_argument('--polar',choices=['diagonal','shear'],default='shear')
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--solve',action='store_true')
    ap.add_argument('--timeout',type=int,default=30)
    ap.add_argument('--low',action='store_true')
    a=ap.parse_args()
    names,rows=build(a.n,a.prime,a.branch,a.polar)
    print('vars',names,'rows',[(m,k,j,len(f),int(f.total_degree())) for m,k,j,f in rows],flush=True)
    if a.low:
        for m,k,j,f in rows:
            if m<=5:print(m,k,j,f.factor(),flush=True)
    if a.solve:
        var=dict(zip(names,rows[0][-1].context().gens()))
        guard=var['g']*var['ell']
        if a.branch=='tilt':guard*=var['t']*(var['ell']-var['t'])
        code=singular.ring(a.prime,names)+'\n'+singular.ideal([f for m,k,j,f in rows],char=a.prime)+'\nideal G=std(I);\n'
        code+=singular.emit('remainder','reduce(('+singular.poly(guard)+')^6,G)')+'\n'
        out=singular.run(code,timeout=a.timeout,max_rss_gb=1.45)
        if not out.ok:
            print('UNFINISHED',out.reason,out.errors[:150],flush=True);raise SystemExit(3)
        print(out.values,flush=True)
        if out.values['remainder']!='0':
            print('UNFINISHED: physical guard power survives',flush=True);raise SystemExit(3)
    print('PASS')
