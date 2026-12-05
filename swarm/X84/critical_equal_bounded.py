"""Third ordinary weight on the bounded equal-rate chart z/A and (r-1)/A bounded."""
from collections import defaultdict
from math import comb
from flint import fmpq_mpoly_ctx, fmpq
from critical_actual import Critical
from critical_jets import Rat
from tie_balance import PROFILE
import sympy as s

def main(engine,angular=False,project=False,deep=False,double=False):
    order=7 if double else (5 if deep else (4 if angular else 3))
    y=Critical(engine,order,deep);r=y.r
    fs={k:y.row(k) for k in ('W30','W31','H30','H31','H32','H33','H41','H42','H43','H44')}
    for k in list(fs):fs['D'+k]=y.E(fs[k])
    fs['DDH30']=y.E(fs['DH30'])
    names=['c','d','R','Z','tau','X']+PROFILE
    K=fmpq_mpoly_ctx.get(tuple(names));gs=K.gens();g=dict(zip(names,gs));one=K.constant(1);zero=K.constant(0)
    null=Rat(zero,one);unit=Rat(one,one)
    def binom(a,k):return comb(a,k) if a>=k else (-1)**k*comb(k-a-1,k) if a<0 else 0
    tab={}
    for k,p in fs.items():
        groups=defaultdict(lambda:defaultdict(lambda:fmpq(0)))
        for es,cf in p.terms():
            e=dict(zip(r.names,es));nn,zz,aa,tt=[e[n] for n in ('n','z','A','T')]
            nc=e['c']-e['ic'];nd=e['d']-e['id'];nr=e['r']-e['ir']
            cost=4*aa+8*tt if double else 3*aa+6*tt if deep else ((2*aa+4*tt) if angular else (aa+2*tt))
            for j in range(order+1-nn-zz-cost):
                v=binom(nr,j)
                if v:
                    exp=(nc,nd,j,zz,tt,aa if angular else 0)+tuple(e[t] for t in PROFILE)
                    groups[nn,cost+zz+j][exp]+=v*cf
        vals={}
        for ij,terms in groups.items():
            a,b=[max(0,-min(e[ii] for e in terms)) for ii in (0,1)]
            pp=K.from_dict({(e[0]+a,e[1]+b)+e[2:]:cf for e,cf in terms.items()})
            vals[ij]=Rat(pp,g['c']**a*g['d']**b)
        tab[k]=vals
    w=tab['W30'];ncol=w[1,0];ns=[null]*(order+1);out={}
    for h in range(1,order+1):
        pp=[[unit]+[null]*h]
        for i in range(h):
            pp.append([sum((pp[-1][j]*ns[t-j] for j in range(t+1)),null) for t in range(h+1)])
        raw={k:sum((v*pp[i][h-a] for (i,a),v in z.items() if i+a<=h),null) for k,z in tab.items()}
        ns[h]=-raw['W30']/ncol
        out[h]={k:v+tab[k].get((1,0),null)*ns[h] for k,v in raw.items()}
    if double:
        from math import factorial
        l=[128*g['c'] if a=='R' else one if a=='Z' else g[a] for a in names]
        vals={}
        for k in ('W31','H30','H41','H42','DH30','DH41','DW30','DDH30'):
            for h,p in [(i,out[i][k]) for i in range(1,order+1)]:
                d=p
                for j in range(order-h+1):
                    if not d.n:break
                    u=Rat(d.n.compose(*l,ctx=K)*g['R']**j,d.d.compose(*l,ctx=K)*factorial(j))
                    idx=k,h+j;vals[idx]=vals.get(idx,null)+u
                    d=Rat(d.n.derivative('R')*d.d-d.n*d.d.derivative('R'),d.d**2)
        for h in range(1,order+1):
            for k in ('W31','H30','H41','H42','DH30','DH41','DW30','DDH30'):
                v=vals.get((k,h),null)
                if h>=6 and k!='W31' and vals.get((k,5),null).n:
                    v=v-vals[k,5]/vals['W31',5]*vals['W31',h]
                if v.n:
                    fac=v.n.factor()[1]
                    print(h,k,'factors',[(str(f) if len(f)<75 else str((f.degrees(),len(f))),i) for f,i in fac],flush=True)
        print('complete',flush=True);return
    if deep:
        l=[128*g['c'] if a=='R' else one if a=='Z' else g[a] for a in names]
        for h in (3,4,5):
            e=out[h]['DH30']+out[h]['W31']*Rat(one,3*one)
            num=e.n.compose(*l,ctx=K);den=e.d.compose(*l,ctx=K)
            print('double direction',h,'delta',Rat(num,den),flush=True)
            for k in ('W31','H30','H41','H42'):
                y=out[h][k]
                u=Rat(y.n.compose(*l,ctx=K),y.d.compose(*l,ctx=K))
                print(h,k,u,flush=True)
        print('complete',flush=True)
        return
    if angular:
        def compact(p):
            return [(str(f) if len(f)<90 else str((f.degrees(),len(f))),i) for f,i in p.factor()[1]]
        if project:
            R,Z,C,X=g['R'],g['Z'],g['c'],g['X']
            den=5*R-512*g['hF']*g['omG']
            def subgeneric(v):
                n=v.degrees()[names.index('X')]
                if n<0:return zero
                data=[]
                for j in range(n+1):
                    data.append(K.from_dict({e[:names.index('X')]+(0,)+e[names.index('X')+1:]:cf for e,cf in v.terms() if e[names.index('X')]==j}))
                out=zero
                l=[R+128*C if k=='R' else one if k=='Z' else g[k] for k in names]
                for j,u in enumerate(data):
                    if u:out+=u.compose(*l,ctx=K)*(-8*R**2)**j*den**(n-j)
                return out
            keys=['H30','H41','H42','DH41','DH42','DH30','DDH30','DW30','DW31']
            for k in keys:
                e=out[4][k]-out[3][k]/out[3]['W31']*out[4]['W31']
                if k=='DH30':
                    print('leading row ratio',out[3][k]/out[3]['W31'],flush=True)
                    print('unreduced fourth numerator',e.n,'denominator',e.d,flush=True)
                    assert not (e+Rat(64*g['Z']**2*g['X'],3*one)).n
                    print('fourth DH30 at R=128cZ+512HZ/5, collected in X',e.n.compose(*[128*C*g['Z']+512*g['hF']*g['omG']*g['Z']/5 if a=='R' else g[a] for a in names],ctx=K).factor(),flush=True)
                print(k,'generic fourth residue',compact(subgeneric(e.n)),flush=True)
                if k in ('H41','H42','DW30','DH30'):
                    l=[128*C*g['Z'] if a=='R' else zero if a=='omG' else g[a] for a in names]
                    print(k,'singular H=0,Q=0 fourth',compact(e.n.compose(*l,ctx=K)),flush=True)
                    l=[zero if a in ('Z','X') else g[a] for a in names]
                    print(k,'Z=X=0 fourth',compact(e.n.compose(*l,ctx=K)),flush=True)
            print('complete',flush=True)
            return
        for h in (1,2,3,4):
            for k in ('W31','H30','H41','H42','DW30','DW31','DH30','DDH30','DH41'):
                p=out[h][k]
                if p.n:print(h,k,compact(p.n),flush=True)
        print('complete',flush=True)
        return
    C,D,Z=g['c'],g['d'],g['Z']
    B=(g['omG']**2+g['lGG']);eta=g['lFF']+g['hF']*B
    R0=(64*g['b']*B-136*C-24*D-64*g['hF']*g['omG']+(640*C+512*g['hF']*g['omG'])*Z)/5
    T0=-24*eta-fmpq(403,4)
    sub=[R0 if k=='R' else T0 if k=='tau' else g[k] for k in names]
    def at(y):return Rat(y.n.compose(*sub,ctx=K),y.d.compose(*sub,ctx=K))
    def der(y,k):return Rat(y.n.derivative(k)*y.d-y.n*y.d.derivative(k),y.d**2)
    assert all(not v.n for v in out[1].values())
    assert all(not at(v).n for v in out[2].values())
    u,v=out[2]['W31'],out[2]['H30']
    ur,ut,vr,vt=[at(der(a,b)) for a,b in ((u,'R'),(u,'tau'),(v,'R'),(v,'tau'))]
    det=ur*vt-ut*vr;assert det.n
    w,h=[at(out[3][k]) for k in ('W31','H30')]
    r1=(ut*h-vt*w)/det;t1=(vr*w-ur*h)/det
    print('bounded first normals R0',R0,'tau0',T0,flush=True)
    ratios=[]
    for k,p in out[3].items():
        a=at(p)+at(der(out[2][k],'R'))*r1+at(der(out[2][k],'tau'))*t1
        if not a.n:continue
        fac=a.n.factor()[1]
        print(k,'factors',[(str(vv) if len(vv)<95 else str((vv.degrees(),len(vv))),i) for vv,i in fac],flush=True)
        ratios.append(a)
    print('nonzero cubic rows',len(ratios),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1],len(sys.argv)>2,len(sys.argv)>2 and sys.argv[2]=='project',len(sys.argv)>2 and sys.argv[2] in ('deep','double'),len(sys.argv)>2 and sys.argv[2]=='double')
