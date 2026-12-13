"""Integer orders of the divergent-spin jets at h=1/k. See poles.md."""
from flint import fmpq as Q
from meridian import Meridian
from check import free_jets
from edge import weight


class Slow(Meridian):

    def __init__(self,R,t2,depth=3):
        super().__init__('H J T '+' '.join(q+str(i) for i in range(1,8) for q in 'spt')+' A B F M U V X Y ZZ')
        self.H,self.J,self.T=H,J,t=self.get('H J T')
        self.limit=t2
        self.depth=depth
        self.ratio=R
        self.rules[:0]=[H**(depth+1),J**2+1]
        if t2 is not None:self.rules.append(t**2-t2)
        n,h,g=self.n,self.h,self.g
        P=J*n*(R+sum(H**i*g['p'+str(i)] for i in range(1,depth+1)))
        T=t+sum(H**i*g['t'+str(i)] for i in range(1,depth+1))
        self.d['H']=-P*H
        S=J
        self.cond={}
        for j in range(1,depth+1):
            v='s'+str(j)
            S+=J*H**j*g[v]
            q=self.red(self.D(S)+n*(1+S*S+H**4)+2*T*H)
            p=self.coeff(q,H=j)
            if j*R==2:
                self.cond[j,'Ric']=p
            else:
                assert self.diff(p,v)==n*(j*R-2)
                S=self.sub(S,**{v:self.red(g[v]-p*h/(j*R-2))})
        self.P=P;self.S=S;self.Z=T
        self.env=dict(S=S,k=self.one,L=self.one,c03=self.z)
        self.env.update(P=P,T=T)
        for j in range(1,10):
            P,T=self.D(P),self.red(self.D(T)+self.P*T)
            self.env.update({'P'+str(j):P,'T'+str(j):T})
        R1=self.ratio
        t2=t**2
        real=self.limit is not None
        b11,c21=(self.z,self.z if R1!=-1 else g['c21']) if real else (g['b11'],g['c21'])
        self.env.update(b11=b11,c21=c21,b20=self.red(g['b02']+J*b11+R1-Q(1,2)+(4*R1-1)*t2))
        val={Q(3,4):Q(277,32),Q(7,16):Q(1849,16384),Q(2,3):Q(7,2) if self.limit==-1 else Q(83,648),1:(58*t**4+8*t2+1)/6,-1:g['ZZ']}[R1]
        self.env['c30']=g['c12']+J*c21+val
        self.ow={}
        for s,u,bnd,m in [('a','b',2,1),('c','d',3,2),('a3','b3',4,1),('c3','d3',4,3)]:
            self.ow[s]=self.ow[u]=bnd
            self.env[s]=self.env[u]=self.z
        if R1==Q(3,4):self.pair('c3','d3',4,J*n**3*Q(5,96))
        elif R1==Q(2,3):
            if self.limit!=-1:self.pair('c','d',3,J*n*n*t*Q(5,18))
        elif abs(R1)==1:
            self.pair('a','b',1,J*n*g['A'])
            self.pair('a','b',-1,J*n*g['M'])
            self.pair('c','d',2,J*n*n*g['B'])
            self.pair('c3','d3',3,J*n**3*g['F'])
            self.pair('a3','b3',1,J*n**3*g['U'])

    def pair(self,x,y,m,v):
        H,J,n,h,R,P=self.H,self.J,self.n,self.h,self.ratio,self.P
        sgn=1 if m*R>0 else -1
        for j in range(1,self.depth+1):
            e=self.coeff(self.red(self.D(v)-m*(J*n*R-P)*v),H=j)
            v=self.red(v-e*H**j*J*h/(R*j))
        assert not self.red(self.D(v)-m*(J*n*R-P)*v)
        u=self.red(v*H**(self.ow[x]-m))
        self.env[x]+=u;self.env[y]+=self.red(-J*sgn*u)

    def pull(self,r,rows):
        ar=self.env
        E=self.H
        V={s:ar.get(s,self.g.get(s)) for s in r.names}
        wt={k:self.ow.get(k,weight(k)) for k in r.names}
        assert all(v is not None for v in V.values())
        powers={}
        result=dict(self.cond)
        for key,f in rows.items():
            w=2*int(key[1])-2
            out=self.z
            for m,c in f.to_dict().items():
                terms=[(s,int(j)) for s,j in zip(r.names,m) if j]
                d=w-sum(wt[s]*j for s,j in terms)
                assert d>=0
                if d>self.depth:continue
                t=c*E**d
                for s,j in terms:
                    if (s,j) not in powers:powers[s,j]=self.red(V[s]**j)
                    t=self.red(t*powers[s,j])
                    if not t:break
                out+=t
            out=self.red(out)
            for i in range(self.depth+1):
                v=self.coeff(out,H=i)
                if v:result[i,key]=v
        return result

def reduce(r,F,variables):
    g=r.g;n,h,J=r.n,r.h,r.J
    subs={}
    for s in variables:
        for key in sorted(F,key=lambda k:(k[0],['Ric','Q2','C32','Q3','C43','C42','Q4'].index(k[1]))):
            f=F[key];piv=r.diff(f,s)
            if len(piv)!=1:continue
            m,c=next(iter(piv.to_dict().items()))
            if any(x and name not in ('J','n','h','T') for name,x in zip(r.names,m)):continue
            if m[r.idx['T']] and r.limit is None:continue
            inv=(-J)**int(m[r.idx['J']])*h**int(m[r.idx['n']])*n**int(m[r.idx['h']])/c
            if m[r.idx['T']]:inv*=r.T/r.limit
            assert r.red(inv*piv)==1
            v=r.red(g[s]-inv*f)
            print('solve',s,'from',key,'pivot',piv)
            subs[s]=v
            F={k:r.sub(p,**{s:v}) for k,p in F.items()}
            assert not F[key]
            F={k:p for k,p in F.items() if p}
            break
    return F,subs


def run():
    inputs = free_jets(4)
    for R, g, coeff in ((Q(3,4), Q(-11,8), Q(93,320)), (Q(2,3), Q(-1,6), Q(31,162)),
                        (Q(7,16), Q(1,32), Q(10395,16384)), (-1,Q(13,2),552)):
        print('R, t^2',R,g)
        depth = 2 if R == -1 else 3
        r = Slow(R,g,depth)
        rows = r.pull(*inputs)
        variables = 'ZZ p1 t1 p2 t2 p3 t3 t2 t3 t1 s3 c12 b02 I2 B A F'.split()
        F, _ = reduce(r,rows,variables)
        result = F[depth,'C42']
        print('C42',depth,result,flush=True)
        assert result == coeff*(r.n**3 if R==-1 else r.T*r.n**2)


if __name__=='__main__':
    try:
        run()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
