"""True critical e=t field at F=0, omega_F=4, K0=0 on the affine pair.
U=(1+r)/16, V=(1+1/r)/16+n. Both affine rate normals are solved before any
residue restrictions on the parameter r. This coordinate choice keeps F exactly zero.
"""
from collections import defaultdict
from stationary_chart import Chart,table
from tie_balance import Ring,PROFILE,Q
from critical_jets import Rat
from flint import fmpq_mpoly_ctx
class Critical(Chart):
    def __init__(self,engine,order,pure):
        self.engine=engine;self.pure=pure
        units=['c','d','r'];names=[v for n in units for v in (n,'i'+n)]+['n','z','A','T']+PROFILE
        self.r=y=Ring(names,units,['n','z','A','T'],order);g=y.g
        c,d,r,n,z,A,T=[g[k] for k in ('c','d','r','n','z','A','T')]
        if pure:T=y.zero
        self.profile={k:g[k] for k in PROFILE};self.profile['omF']=4*y.one;self.profile['lFG']=-2*g['omG']
        self.U=U=(1+r)/16;self.V=V=(1+g['ir'])/16+n
        hs=g['hF']+2*g['b']*T*(c-d)-g['b']**2*T**2
        la=self.lam=y.red(2*(T*(c+d)-A))
        self.field={}
        self.put('c',U);self.put('d',V);self.put('r',16*(z+la*U))
        self.put('T',T*la);self.put('A',la*A-A**2+T**2*hs)
        self.put('n',la*V+g['ir']**2*self.field['r']/16);self.put('z',2*la*z)
        self.put('n',self.field['n']-self.row('C3')*g['ic']/8)
        self.put('z',self.field['z']-self.row('W11')*g['id']/32)
        assert not self.row('C3') and not self.row('W11')
        self.jets=self.make_jets()
    def make_jets(self):
        jets=dict(self.profile);r=self.r
        for u in ('c','d'):
            p=r.g[u]
            for h in range(7):
                jets[u+str(h)]=p
                p=r.red(self.E(p)-h*self.lam*p)
        for h in range(7):
            b0=str(h) if h else ''
            p,q=jets['c'+str(h)],jets['d'+str(h)]
            jets['s'+b0]=p+q;jets['y'+b0]=p-q
        return jets
    def row(self,key):
        r=self.r;g=r.g;jets=getattr(self,'jets',None) or self.make_jets()
        out=r.zero
        for h,l,a,fac,cf in table(self.engine,key):
            if h<0 or h and self.pure or h+a>r.order:continue
            t=r.red(cf*g['A']**a*g['T']**h)
            for n,i in fac:
                for _ in range(i):t=r.red(t*jets[n])
            out+=t
        return r.red(out)

def calculate(engine,order=4,pure=True,extra=False):
    ch=Critical(engine,order,pure);r=ch.r
    keys=['W30','W31','H30','H41','H42','H43','H44']
    if extra:keys+=['H31','H32','H33']
    fs={k:ch.row(k) for k in keys}
    for k in ('W30','W31','H41','H42','H43','H44'):fs['D'+k]=ch.E(fs[k])
    if extra:
        for k in ('H30','H31','H32','H33','DW30','DW31'):fs['D'+k]=ch.E(fs[k])
        fs['DDH30']=ch.E(fs['DH30'])
    names=['c','d','r','tau']+PROFILE
    K=fmpq_mpoly_ctx.get(tuple(names));g=dict(zip(names,K.gens()))
    one=K.constant(1);zero=K.constant(0);O=Rat(one,one);Z=Rat(zero,one)
    tabs={}
    for k,y in fs.items():
        vals=defaultdict(list)
        for ex,cf in y.terms():
            ep=dict(zip(r.names,ex))
            i,j,a,t=[ep[n] for n in ('n','z','A','T')]
            if i+j+a+2*t>order:continue
            val=[ep[n]-ep.get('i'+n,0) if n in ('c','d','r') else ep.get(n,0) for n in names]
            val[names.index('tau')]=t
            vals[i,j,a+2*t].append((val,cf))
        tab={}
        for mon,terms in vals.items():
            shifts=[max(0,-min(e[i] for e,cf in terms)) for i in range(3)]
            den=g['c']**shifts[0]*g['d']**shifts[1]*g['r']**shifts[2]
            dct=defaultdict(lambda:Q(0))
            for e,cf in terms:
                for i,sh in enumerate(shifts):e[i]+=sh
                dct[tuple(e)]+=cf
            tab[mon]=Rat(K.from_dict(dct),den)
        tabs[k]=tab
    get=lambda k,mon:tabs[k].get(mon,Z)
    w,b='W30','W31';ni,zi=(1,0,0),(0,1,0)
    det=get(w,ni)*get(b,zi)-get(w,zi)*get(b,ni)
    print('normal determinant',det.n.factor(),det.d.factor(),flush=True)
    ns=[Z for i in range(order+1)];zs=ns.copy()
    def products(vals,mx):
        out=[[O]+[Z]*mx]
        for _ in range(mx):
            a=out[-1]
            out.append([sumR((a[t]*vals[i-t] for t in range(i+1)),Z) for i in range(mx+1)])
        return out
    def sumR(seq,init):
        res=init
        for v in seq:
            if v.n:res=res+v
        return res
    out={}
    for h in range(1,order+1):
        np,zp=products(ns,h),products(zs,h)
        def coef(k):
            seq=[]
            for (i,j,a),p in tabs[k].items():
                t=h-a
                if t<0 or i+j>t:continue
                vv=sumR((np[i][b0]*zp[j][t-b0] for b0 in range(t+1)),Z)
                if vv.n:seq.append(vv*p)
            return sumR(seq,Z)
        rr={k:coef(k) for k in fs}
        ns[h]=(get(w,zi)*rr[b]-get(b,zi)*rr[w])/det
        zs[h]=(get(b,ni)*rr[w]-get(w,ni)*rr[b])/det
        out[h]={k:v+get(k,ni)*ns[h]+get(k,zi)*zs[h] for k,v in rr.items()}
        print('degree',h,'terms',[(k,len(v.n)) for k,v in out[h].items() if v.n],flush=True)
    print('complete',flush=True)
    return K,out

if __name__=='__main__':
    import sys
    calculate(sys.argv[1],int(sys.argv[2]),sys.argv[3]=='pure')
