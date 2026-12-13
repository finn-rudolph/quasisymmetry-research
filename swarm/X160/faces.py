"""Signed faces of the X152 reduced disk rows.

Coordinates x=jn(S+1/K), I=j e, D=jn*d, K=k^2.
Rows divided by (jn)^(d+2) (B/(tK))^d t^(-gamma), with pilot factors.
Slots P_i, Q_i remove (jn)^(1+i) (B/(tK))^(i+1 or i-1)
and for Q also t^(-gamma). Keep H=t^gamma/n^2 in slope zero.
"""
import sys
sys.path.insert(0,'swarm/X152')
from fpoles import Sign
from transfer import raw, reduced, lower, group, weights
from meridian import Meridian
from flint import fmpq

labels=dict(zip("QCMNAB",(2,3,4,5,6,8)))


def get_rows(use='QCMN'):
    r,raws=raw()
    F=reduced(r,raws)
    for s,k in zip('NAB',['43','42','Q4']):
        if s in use:
            name='C'+k if k[0]=='4' else k
            F[s]=lower(r,F,raws[name],'drop'+k)
    a=Sign()
    return a,{s:a.change(r,F[s]) for s in use}


class Chart(Meridian):
    def __init__(self,extra=""):
        jets=' '.join(s+str(i) for s in ('P','Q','y','l') for i in range(11))
        super().__init__('J e S A C H M R F T V b c B z '+jets+' '+extra)
        self.J,self.e,self.S,self.A,self.C,self.H=self.get("J e S A C H")
        self.K=self.k**2
        self.rules[:0]=[self.J**2+1,self.e**2-1]
        K,S,e,A,C,H=self.K,self.S,self.e,self.A,self.C,self.H
        self.Z=-(S+e)*K
        self.G=C+H*K/4+A*K*(6+self.Z)/48
        self.d=dict(k=self.k,L=-self.L)
        for i in range(10):
            for v in 'yl':
                self.d[v+str(i)]=self.g[v+str(i+1)]
        self.block=['y10','l10']

    def faces(self,a,rows,loss=2,keep=('all',)):
        J,e,S,A,C,H,n,L=self.get("J e S A C H n L")
        F,T,V=self.get('F T V')
        K=self.K
        env=dict(X=J*n*(S+L**2),a=(J*n)**3*A,d=J*(J*n)**5*F,
                 c3=(J*n)**7*T,a3=(J*n)**7*V)
        env.update(b=-J*e*env['a'],c=J*e*env['d'],d3=-J*e*env['c3'],b3=-J*e*env['a3'])
        for i in range(10):
            env['P'+str(i)]=(J*n*L**2)**(i+1)*self.g['P'+str(i)]
            env['Q'+str(i)]=(J*n)**(i+1)*(K if i==0 else L**(2*(i-1)))*self.g['Q'+str(i)]
        env={k:self.red(v) for k,v in env.items()}
        w=weights(1,1,0,x=0)
        w.update(a=1,b=1,c=3,d=3,a3=5,b3=5,c3=5,d3=5)
        w.update({'Q'+str(i):i-1 for i in range(10)})
        slope=dict.fromkeys('a b c d a3 b3 c3 d3'.split(),1)
        slope.update({'Q'+str(i):1 for i in range(10)})
        out={}
        for label,f in rows.items():
            d=labels[label]
            factor=dict(Q=1,C=-J,M=K,N=1,A=n,B=n*n)[label]*(-J*self.h)**(d+2)*K**d
            for wt,u in group(a,f,w).items():
                l=d-wt
                for r,v in group(a,u,slope).items():
                    assert l>=0 and l>=2*r-2,(label,l,r)
                    if l>loss or ('all' not in keep and (l,r) not in keep):continue
                    zz=self.red(factor*v.compose(*(env.get(i,self.g.get(i,self.z)) for i in a.names)))
                    if r==0: zz=self.red(zz*H*n*n)
                    out.setdefault((l,r),{})[label]=zz
        return out

    def linjets(self):
        S,A,C,M,R,b,c,e=self.get('S A C M R b c e')
        K,g=self.K,self.G
        # M=(S^2-1)*B'/B + e/delta, R=(S^2-1)*C'+gamma*e/delta*C
        # b=B'/B, c=C'. Results at nominal (1,1),(2,2), perturbation.
        def der(f,m):
            if m==1:
                return self.red((S*S-1)*self.diff(f,'S')+R*self.diff(f,'C')+
                               (e-M)*A*self.diff(f,'A'))
            return self.red(self.diff(f,'S')+c*self.diff(f,'C')-b*A*self.diff(f,'A'))
        y,l=self.get("y0 l0")
        p,q=self.one,g/2
        pp,qq=y,(l-g*y)/2
        pu,qu,pv,qv=[self.z]*4
        base,pert,lin,quad={},{},{},{}
        for i in range(10):
            for env,u,v in [(base,p,q),(pert,pp,qq),(lin,pu,qu),(quad,pv,qv)]:
                env['P'+str(i)],env['Q'+str(i)]=u,v
            def E(f,j): return self.D(f)-2*j*f
            P,Q=E(p,i+1),E(q,i-1)
            pp,qq=E(pp,i+1)+y*P,E(qq,i-1)+y*Q
            pu=E(pu,i+1)-(S*K+1)*P+K*(i+1)*M*p
            qu=E(qu,i-1)-(S*K+1)*Q+K*(der(q,1)+(i-1)*M*q)
            pv=E(pv,i+1)+K*g*(i+1)*b*p
            qv=E(qv,i-1)+K*g*(der(q,2)+(i-1)*b*q)
            p,q=P,Q
        return base,pert,lin,quad

    def linear(self,faces):
        base,pert,lin,quad=self.linjets()
        out={}
        for label in faces[0,1]:
            def face(l,r):
                return faces.get((l,r),{}).get(label,self.z)
            f=face(0,1)+face(0,0)
            val=self.sub(f,**base)
            assert not self.sub(val,F=self.z,T=self.z,V=self.z),(label,val)
            env=dict(F=self.z,T=self.z,V=self.z)
            u=self.sub(f,**env)
            grad={v:self.sub(self.diff(u,v),**base) for v in base}
            def var(y): return self.red(sum((grad[v]*y[v] for v in base),self.z))
            coeff=var(pert)
            assert self.sub(coeff,l0=self.one)-self.sub(coeff,l0=self.z)==0
            fo=var(lin)+self.sub(face(1,1)+face(1,0),**env,**base)
            so=var(quad)+self.sub(face(2,2),**env,**base)
            out[label]=[coeff,val,fo,so]
        return out

    def splitK(self,p):
        K=self.K
        out={}
        for i,a in sorted(group(self,p,dict(k=1,L=-1)).items()):
            assert i%2==0
            out[i//2]=self.red(a*(self.L**i if i>=0 else self.k**(-i)))
        return out

    def dump(self,p):
        for i,v in self.splitK(p).items():
            print(' K^',i,':',v)


def demo():
    a,rows=get_rows(sys.argv[1] if len(sys.argv)>1 else 'QCMN')
    c=Chart()
    faces=c.faces(a,rows)
    for tag,F in sorted(faces.items()):
        print(tag,{k:len(v) for k,v in F.items()})
    out=c.linear(faces)
    for label,(pert,osc,lin,quad) in out.items():
        print(label,'variation')
        c.dump(pert)
        print('osc:')
        c.dump(osc)
        print('loss 1:')
        c.dump(lin)
        print('loss 2-gamma:')
        c.dump(quad)
    print('Passed.')

if __name__=='__main__':
    try:demo()
    except Exception:
        import traceback
        traceback.print_exc()
        sys.exit(3)
