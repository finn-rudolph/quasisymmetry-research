"""Second normal obstruction on the first axial critical branch at generic c,d."""
from critical_lift import Lift,PARAMS,raw
from functools import lru_cache
from flint import fmpq as Q
from collections import defaultdict

class Two(Lift):
    def __init__(self):
        super().__init__()
        g=self.g
        self.e2={4:2*g['b']*(g['c']-g['d'])}
        small=self.second(["C3"]);self.e2[6]=self.red(-g['C']*small["C3"][2]/8)
        small=self.second(["L4_W11"]);self.e2[7]=self.red(-g['D']*small["L4_W11"][2]/32)
        small=self.second(["C3","L4_W11"])
        assert all(not x for coeffs in small.values() for x in coeffs)

    @lru_cache(None)
    def layer2(self,name):
        terms=raw(name)
        def weight(m):return m[0]+2*sum(int(v.lstrip("Qb"))*e for v,e in m[3] if v.startswith("Q"))
        top=max(map(weight,terms))
        out=defaultdict(lambda:self.zero)
        for k,val in terms.items():
            if top-weight(k)!=4:continue
            _,xp,bp,mon=k;co=Q(val.numerator,val.denominator)*self.g["x"]**xp*self.g["b"]**bp
            vs=[]
            for v,e in mon:
                if v=="I":co*=(-1)**(e//2)
                elif v in PARAMS:co*=self.g[v]**e
                else:vs.extend([v]*e)
            out[2,tuple(sorted(vs))]+=co
        return {k:v for k,v in out.items() if v}

    def second(self,names):
        layers={n:{**self.groups(n),**self.layer2(n)} for n in names}
        jm=max(int(v.lstrip("Qb")) for gs in layers.values() for _,vs in gs for v in vs)
        env={}
        for key,sgn in (("Q",1),("Qb",-1)):
            q=self.g['c' if sgn==1 else 'd'];v=w=self.zero
            for j in range(jm+1):
                env[key+str(j)]=q,v,w
                tw=-2*sgn*(self.g['c']-self.g['d'])-j*self.dt
                e2q=sum((q.derivative(idx)*rhs for idx,rhs in self.e2.items()),self.zero)
                q,v,w=(self.field(q,0),self.red(self.field(v,0)+self.field(q,1)+tw*q),
                      self.red(self.field(w,0)+self.field(v,1)+e2q+(tw+self.dt)*v+2*sgn*self.g['b']*q))
        @lru_cache(None)
        def prod(vs):
            if not vs:return self.one,self.zero,self.zero
            a,b,c=prod(vs[:-1]);p,q,r=env[vs[-1]]
            return self.red(a*p),self.red(a*q+b*p),self.red(a*r+b*q+c*p)
        out={}
        for n,gs in layers.items():
            a=[self.zero]*3
            for (k,vs),co in gs.items():
                for j,f in enumerate(prod(vs)[:3-k]):a[j+k]+=f*co
            out[n]=list(map(self.red,a))
        return out

def second_axial():
    m=Two()
    c,ic,d,id,x,U,V,Z,b=m.r.gens()[:9]
    r0=m.red((4*c+10*d+x)*id/32)
    gs=list(m.r.gens());gs[5:8]=[r0,m.zero,m.red(r0*id/8)]
    sub=lambda f:m.red(f.compose(*gs))
    tangent=lambda f:m.red(f.derivative(5)+id*f.derivative(7)/8)
    # The first three projective equations span the two normal directions
    # and, one transverse order later, the free velocity.
    pos=m.second(("H30","W30","W31","H40","H41","H42","H43","H44"))
    A={}
    for n,(p,q,r) in pos.items():
        assert not sub(p) and not sub(tangent(p)) and not sub(tangent(tangent(p)))
        A[n]=[sub(p.derivative(6)),sub(p.derivative(7)),sub(q)]
    f,l,q=A['H30'];F,L,B=A['W30']
    det=m.red(f*L-F*l)
    wn=m.red(l*B-L*q);zn=m.red(F*q-f*B)
    N={}
    for n,(p,q,r) in pos.items():
        a,l1,b0=A[n]
        assert not m.red(a*wn+l1*zn+b0*det)
        tans=m.red(sub(tangent(q))*det+sub(tangent(p.derivative(6)))*wn+sub(tangent(p.derivative(7)))*zn)
        offs=m.red(sub(r)*det**2+(sub(q.derivative(6))*wn+sub(q.derivative(7))*zn)*det+
            sub(p.derivative(6).derivative(6))*wn**2/2+
            sub(p.derivative(6).derivative(7))*wn*zn+sub(p.derivative(7).derivative(7))*zn**2/2)
        N[n]=(tans,offs)
    # Remove the two free second normal displacements.
    def remove(n,j):
        a,h,_=A[n]
        B,C=N['H30'][j],N['W30'][j]
        return m.red(det*N[n][j]-a*(L*B-l*C)-h*(f*C-F*B))
    T,O=remove('W31',0),remove('W31',1)
    def primitive(f):
        if not f:return f
        f=m.red(f*c**f.degrees()[1]*d**f.degrees()[3])
        e=f.term_content().degrees()
        assert all(not z for i,z in enumerate(e) if i not in (0,1,2,3,8)),e
        return f//f.term_content()
    print('First determinant',primitive(det).factor(),'next tangent pivot',primitive(T).factor(),flush=True)
    high={}
    for n in ('H40','H41','H42'):
        obs=primitive(m.red(remove(n,1)*T-remove(n,0)*O))
        fs=obs.factor()[1]
        other=[f for f,k in fs if f not in (6*d+x,4*c+10*d+x)]
        assert len(other)==1 and other[0].degrees()[0]==2
        cc=other[0]
        high[n]=m.r.from_dict({(0,*e[1:]):v for e,v in cc.terms() if e[0]==2})
        print(n,"quadratic c coefficient",high[n],flush=True)
    eq=(high['H40']+12*high['H41'])/128
    eq2=high['H41']/64+high['H42']/128
    assert eq2==45*d*d+6*d*x+x*x-m.g["hF"]/2
    assert eq-5*eq2==-2*d*(18*d+5*x)
    print("The two coefficient identities force x=-18d/5 and h_F=1818d²/25, impossible for variable d.",flush=True)
if __name__=='__main__':second_axial()
