"""Two-variable monomial transform at critical cancellation. K=k^2."""
from first import build as rates
from full import build
from fpoles import Sign
from meridian import Meridian
from collections import defaultdict


class Scale(Meridian):
    def __init__(self,extra=''):
        jets=' '.join(t+str(i) for t in 'PQ' for i in range(10))
        super().__init__('J e z u v m w E D ca cd ca3 cc3 '+jets+' '+extra)
        j,e=self.get('J e')
        self.rules[:0]=[j*j+1,e*e-1]

    def change(self,s,p):
        # z=d=K(X/n+I)/j; u=1/p0=2K/a_+, m=ell=1/K,
        # v=K/p0^2=K u^2. Initially use only m,u.
        j,e,z,u,v,m,f,w,E=self.get('J e z u v m D w E')
        # Opposite phases cost clock^{-2i} for index i. Include them
        # before collecting any powers. E normalizes the index-one cubic.
        ca,cd,ca3,cc3=self.get('ca cd ca3 cc3')
        r=(m*u)**2
        env=dict(X=self.n*j*(m*z-e),
                 a=2*(1+ca*r),b=-2*j*e*(1-ca*r),
                 d=j*f*(1+cd*r**2),c=-e*f*(1-cd*r**2),
                 c3=w*(1+cc3*r**3),d3=-j*e*w*(1-cc3*r**3),
                 a3=E*u**4*(1+ca3*r),b3=-j*e*E*u**4*(1-ca3*r))
        out={}
        for lab,d in zip('QCMN',(2,3,4,5)):
            tab=defaultdict(lambda:self.z)
            for idx,co in p[lab].to_dict().items():
                g={k:i for k,i in zip(s.names,idx) if i}
                K=g.pop('k',0)-g.pop('L',0)
                assert not K%2
                L=1-K//2-int(lab=='M')
                loss=d
                val=self.one*co
                for k,i in g.items():
                    if k[0] in 'PQ' and k[1:].isdigit():
                        a=1 if k[0]=='P' else -1
                        loss-=(int(k[1:])+a)*i
                        L-=int(k[0]=='Q')*i
                    if k in 'a b c d a3 b3 c3 d3'.split():
                        L-=i
                        loss-=dict(a=1,b=1,c=3,d=3,a3=5,b3=5,c3=5,d3=5)[k]*i
                    val*=env.get(k,self.g.get(k))**i
                assert loss>=0
                tab[loss,L]+=val
            total=self.z
            for (loss,L),f0 in tab.items():
                a=self.red(f0)
                while L<0 and a and not a.subs(dict(m=0)):
                    a,rem=divmod(a,m)
                    assert not rem
                    L+=1
                if not a:continue
                if L<0:
                    assert loss+2*L>=0,(lab,loss,L)
                    a*=v**(-L)
                    loss+=2*L
                    L=0
                total+=a*u**loss*m**L
            out[lab]=self.red(total)
            for nm in 'ca cd ca3 cc3 E'.split():
                h=self.diff(out[lab],nm)
                assert not h.subs(dict(u=0))
                assert not self.diff(h,'u').subs(dict(u=0))
            print('regular',lab,len(total),'terms, opposite phases and index-one cubic absent through order one',flush=True)
        return out


def getdata(extra=''):
    r,F=build()
    s=Sign()
    data={k:s.change(r,v) for k,v in F.items()}
    c=Scale(extra)
    table=c.change(s,data)
    return c,table


def degenerate():
    c,table=getdata()
    j,e,z,v,f,w,P,P1=c.get('J e z v D w P0 P1')
    face={k:c.sub(p,m=c.z,u=c.z,**{'Q'+str(i):c.z for i in range(10)})
          for k,p in table.items()}
    assert face['Q']==2*(P1+2*P)/3
    c.d=dict(P0=2*(P-1))
    a=P
    env={}
    for i in range(10):
        env['P'+str(i)]=a
        a=P*(c.D(a)-2*(i+1)*a)
    C=c.red(-j*c.sub(face['C'],**env))
    assert C==-2*P*(P-1)**2-f/2
    print('Q, -j C with Q_i=0',face['Q'],C)
    val={k:c.sub(c.sub(p,**env),P0=c.one,D=c.z) for k,p in face.items()}
    gamma=c.g['b02']-c.g['b20']+j*e*c.g['b11']+3*c.one/2
    for k in 'MN':print(k,'at P=1,D=0',val[k])
    assert val['M']==-24*(z-1)-2*v*gamma
    assert c.sub(val['N'],z=c.one,v=c.z)==3*w/5
    print('degenerate branch checked')


if __name__=='__main__':degenerate()
