"""Free leading jets, then bounded integer jets at H=1/k^2. See poles.md."""
from series import Series
from flint import fmpq as Q

class Case(Series):

    def __init__(self,R,depth=3):
        super().__init__('s1 s2 s3 s4 s5 p1 p2 p3 p4 t0 t1 t2 t3 t4 F U',depth)
        g=self.g
        n,H,J=self.n,self.H,self.J
        self.Rv=R
        self.p['c03']=self.p['b11']=self.p['c21']=0
        self.p['b20']=g['b02']+R-Q(1,2)
        # Keep both constants free until their limits are checked.
        self.p['c21']=g['c21']
        P=self.P=J*n*(R+sum(H**j*g['p'+str(j)] for j in range(1,depth)))
        T=n*((g['t0'] if R!=1 else self.z)+sum(H**j*g['t'+str(j)] for j in range(1,depth)))
        self.d.update(H=-2*P*H,k=P*self.k,L=-P*self.L)
        S=J
        self.cond=[]
        for j in range(1,depth+1):
            sj=g['s'+str(j)]
            s=S+J*H**j*sj
            q=self.red(self.D(s)+n*(1+s*s+H**2)+2*T*H)
            u=self.coeff(q,H=j)
            piv=self.diff(u,'s'+str(j))
            if not piv:
                if u:
                    self.cond.append(u)
                    assert R==Q(1,2) and j==2
                    T=self.sub(T,t1=self.red(g['t1']-u*self.h/2))
                S=s
            else:
                assert self.red(piv*self.h)==2*(j*R-1)
                S=self.sub(s,**{'s'+str(j):self.red(sj-u*self.h/(2*(j*R-1)))})
        self.sigma=S
        self.spin=self.tau=g['I2']+T
        self.tilt=S
        self.T=T
        assert not self.red(self.D(S)+n*(1+S*S+H**2)+2*T*H), (S,T,self.red(self.D(S)+n*(1+S*S+H**2)+2*T*H))
        if R==1:
            self.osc_power[2]=1,self.red(self.oscill(1,J*n*g['F'])*(1-J*self.y)**2)
            self.osc_power[4]=2,self.red(self.oscill(2,J*n**3*g['U'])*(1-J*self.y)**4)
        if R==Q(1,2):
            self.osc_power[3]=1,self.red(self.oscill(1,J*n**3*g['F'])*(1-J*self.y)*self.q)
            self.osc_power[4]=2,self.red(self.oscill(2,J*n**3*g['U'])*(1-J*self.y)**2*self.q)
        if R==Q(3,4):
            self.osc_power[3]=2,self.red(self.oscill(2,J*n**3/72)*(1-J*self.y)**3)

    def oscill(self,w,b):
        y=b
        P=self.P
        for j in range(1,self.depth+1):
            e=self.coeff(self.red(self.D(y)-2*w*(self.J*self.n*self.Rv-P)*y),H=j)
            y=self.red(y-e*self.H**j*self.J*self.h/(2*self.Rv*j))
        assert not self.red(self.D(y)-2*w*(self.J*self.n*self.Rv-P)*y)
        return y


def precision():
    r = Series('S '+' '.join(q+str(i) for i in range(13) for q in 'PT'),0)
    g = r.g
    r.P = g['P0']
    r.sigma = g['S']
    r.spin = r.tau = g['T0']+g['I2']
    r.p['c03'] = 0
    r.d.update(S=-r.n*(1+r.sigma**2), H=-2*r.P*r.H)
    for q in 'PT':
        for i in range(12):
            r.d[q+str(i)]=g[q+str(i+1)]
        r.block.append(q+'12')
    out=r.run()
    print('Leading weights',[(k,len(v)) for k,v in out.items()])
    assert not any(out.values())


def eliminate(r,out):
    g=r.g
    H,J,n,h=r.H,r.J,r.n,r.h
    eq={(i,key):r.coeff(f,H=i) for i in range(1,r.depth+1) for key,f in out.items() if r.coeff(f,H=i)}
    assert min(i for i,key in eq) == 2
    eq[2,'Q3'] += 6*n*eq[2,'C32']
    subs={}
    for s in ['c30','b02','p1','t1','p2','I4','e40','e31','e22','e13','e04','F','U']:
        for key in list(eq):
            f=eq[key];piv=r.diff(f,s)
            if len(piv)!=1:continue
            m,c=next(iter(piv.to_dict().items()))
            if any(x and name not in ('J','n','h') for name,x in zip(r.names,m)):continue
            inv=(-J)**int(m[r.idx['J']])*h**int(m[r.idx['n']])*n**int(m[r.idx['h']])/c
            assert r.red(inv*piv)==1
            v=r.red(g[s]-inv*f)
            print(s,key,'pivot',piv)
            if s=='c30':
                print('test c30',v)
                assert v==g['c12']+J*g['c21']+{Q(1,2):Q(1,12),Q(3,4):Q(1,16),1:Q(1,6)}[r.Rv]
                v=v-J*g['c21']
                eq={k:r.sub(p,c21=r.z) for k,p in eq.items()}
            subs[s]=v
            eq={k:r.sub(p,**{s:v}) for k,p in eq.items()}
            assert not eq[key]
            eq={k:p for k,p in eq.items() if p}
            break
    R = r.Rv
    if R == Q(1,2):
        d = 12*g['t0']*n**2+8*n*g['I2']+1
        assert eq[3,'C52'] == n**3*d/12
        assert subs['U'] == d/15 + r.one/12
        print('C52',eq[3,'C52'],'U',subs['U'])
    if R == Q(3,4):
        assert r.red(2*eq[3,'C52']-3*J*eq[3,'C53']) == 5*n**3/96
        print('2 C52 - 3 J C53 =',5*n**3/96)
    if R == 1:
        assert not subs['U']
        assert subs['b02'] == g['F']-g['pp']/2
        print('U',subs['U'],'b02',subs['b02'])
    return eq,subs



def run(R):
    r=Case(R)
    print('case',R,flush=True)
    return eliminate(r,r.run())


if __name__=='__main__':
    try:
        precision()
        for v in [Q(1,2),Q(3,4),Q(1,1)]:
            run(v)
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)


