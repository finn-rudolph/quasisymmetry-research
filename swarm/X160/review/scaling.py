"""Check every face and every frozen jet with independent scale variables.

lambda = t^((2m-g)/2), v=t^((g-beta)/2), z=t^(beta/2).
Use K=1/z^2 so z is an independent inverse curvature. Keeping v,z free
retains the exact H*ell relation. Powers of all three encode the whole cone.
"""
from disk import equations
from flint import fmpq_mpoly_ctx, Ordering

class Weights:
    def __init__(self,r):
        self.r=r
        names='u v z iu iv iz e J S A F T Ac Fs a1 b1 d1'.split()
        names+=[name for name in r.names if name not in 'z w j f df X k L a b c d a3 b3 c3 d3'.split() and name[0]!='T']
        names+=[f'Q{i}' for i in range(10)]
        self.names=names
        self.ring=fmpq_mpoly_ctx.get(names,Ordering.lex)
        self.g=dict(zip(names,self.ring.gens()))
        self.zero=self.ring.constant(0)
        self.one=self.ring.constant(1)
        u,v,z,iu,iv,iz,e,J,S,A,F,T,Ac,Fs,a1,b1,d1,n,h=self.get(
            'u v z iu iv iz e J S A F T Ac Fs a1 b1 d1 n h')
        self.rules=[u*iu-1,v*iv-1,z*iz-1,e**2-1,J**2+1,n*h-1]
        speed=iu*iv*iz
        omega=J*n*speed
        env=dict(X=J*n*(S+z*z),k=iz,L=z)
        # Use independent amplitudes before imposing any polarization.
        env.update(a=omega**3*u*u*z*z*A,b=omega**3*u*u*z*z*Ac,
                   d=J*omega**5*u*u*z*z*F,c=J*omega**5*u*u*z*z*Fs,
                   a3=omega**7*u*u*a1,b3=omega**7*u*u*b1,
                   c3=omega**7*u*u*T,d3=omega**7*u*u*d1)
        for i in range(10):
            P,Q=self.get(f'P{i} Q{i}')
            env[f'P{i}']=omega**(i+1)*P
            env[f'T{i}']=-J*omega**(i+1)*(P-u*u*Q)
        self.env={name:self.red(value) for name,value in env.items()}
        self.pol=dict(Ac=-J*e*A,Fs=J*e*F,a1=self.zero,b1=self.zero,d1=-J*e*T)
        P,Q=self.get('P0 Q0')
        c=v*z
        speed0=P-c*(S+z*z)
        self.flow=dict(v=v*speed0,z=-z*speed0,S=c*(S*S-1)+2*z*z*Q,
                       A=(2*speed0+e*c)*A,F=(2*speed0+2*e*c)*F,T=3*e*c*T)
        for name in 'PQ':
            for i in range(9):
                self.flow[name+str(i)]=self.g[name+str(i+1)]

    def get(self,s):
        return [self.g[x] for x in s.split()]

    def red(self,f):
        for p in self.rules: f%=p
        return f

    def move(self,p,names,env):
        assert all(d<=0 or name in env or name in self.g for name,d in zip(names,p.degrees()))
        return self.red(p.compose(*(env.get(name,self.g.get(name,self.zero)) for name in names)))

    def rows(self,source):
        u,v,z,J,h,iz=self.get('u v z J h iz')
        out={}
        for i,s in enumerate('QCMN',2):
            a=self.move(source[s],self.r.names,self.env)
            f=self.red(a*dict(Q=self.one,C=-J,M=iz**2,N=self.one)[s]*
                       (-J*h)**(i+2)*(u*v*z)**i*(v*z)**2)
            assert max(f.degrees()[3:6])<=0
            # Raised thresholds for Q,C and products of two early oscillators.
            for mon in f.to_dict():
                freq=sum(mon[self.names.index(k)] for k in ['A','Ac','F','Fs'])
                if s in 'QC' or freq>1:
                    assert mon[2]>=2*freq
                assert all(i%2==0 for i in mon[:2]) or mon[2]>0
            out[s]=self.move(f,self.names,self.pol)
            print(s,'complete polynomial in independent scale variables',len(f))
        return out

    def trunc(self,p):
        j,k=[self.names.index(name) for name in ['F','T']]
        return self.ring.from_dict({m:a for m,a in p.to_dict().items()
            if m[1]+m[2]+2*(m[j]+m[k])<=4})

    def D(self,p):
        return self.trunc(self.red(sum(v*p.derivative(self.names.index(name))
                                        for name,v in self.flow.items())))

    def compare(self,rows,source):
        # Import the lane's predicted polynomials only after export.
        from faces import Sign
        from scale import leading
        from normal import model
        a=Sign()
        direct={}
        for tag,v in source.items():
            env={name:a.g.get(name,a.z) for name in self.r.names}
            for i in range(10):
                env['T'+str(i)]=a.J*(a.g['Q'+str(i)]-a.g['P'+str(i)])
            direct[tag]=a.red(v.compose(*(env[name] for name in self.r.names)))
        chart,actual,_=model(source=(a,direct))
        blocks=leading(chart,chart.faces(a,direct))
        u,v,z,J,h,e,S,A,F=self.get('u v z J h e S A F')
        env=dict(A=-(S+e)*A,F=-(S+e)*F,H=v*v*h*h)
        for s in 'QCMN':
            f=rows[s]
            # z=0 as a formal polynomial retains terms at every possible face.
            predicted=sum(self.move(d[s],chart.names,env)*u**(2*k)
                          for (k,i),d in blocks.items() if s in d)
            assert not self.red(predicted-f.subs({'z':0})),s
            print(s,'all faces agree')
        # At u=1 the frozen derivative fixes v*z. Clear (S+e)^2.
        env.update(c=v*z)
        for s,last in zip('QCMN',[5,4,4,2]):
            p=self.trunc(rows[s].subs({'u':1}))
            for i in range(last+1):
                if i: p=self.D(p)
                rounded=self.zero
                a=actual[s+str(i)]
                for j in range(3):
                    q=chart.coeff(a,l=j)
                    rounded+=self.move(q,chart.names,env)*z**(2*j)*(S+e)**(2-j)
                assert not self.red(rounded-p*(S+e)**2),(s,i)
            print(s,'frozen derivatives 0 through',last,'agree including mixed terms')

if __name__=='__main__':
    try:
        r,source=equations()
        w=Weights(r)
        rows=w.rows(source)
        w.compare(rows,source)
        print('All scale tests passed.')
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
