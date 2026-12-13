"""Direct scale check, with physical differentiation before any truncation.

Recompute Cartesian disk rows and verify the reduced equations by elimination.
Then use speed v, norm w and curvature K as three independent symbols in
the unrearranged, unsigned jet equations, also for the frozen derivatives.
"""
import sys
from flint import fmpq_mpoly_ctx, Ordering
from cartesian import check_rows
from faces import Sign
from normal import model
from scale import leading


class Direct:
    def __init__(self,c,s):
        self.c=c
        names=c.names+['speed','speedinv','norm','norminv']
        ctx=fmpq_mpoly_ctx.get(names,Ordering.lex)
        self.g=g=dict(zip(names,ctx.gens()))
        v,vi,w,wi=ctx.gens()[-4:]
        self.vi,self.wi=vi,wi
        S,J,n,h,k,L,e=(g[q] for q in 'S J n h k L e'.split())
        self.inverse=-J*h
        self.rules=[v*vi-1,w*wi-1,k*L-1,n*h-1,J*J+1,e*e-1]
        a=(J*n)**3*v*w*L**2*g['A']
        d=J*(J*n)**5*v**3*w*L**2*g['F']
        u=(J*n)**7*v**5*w*g['T']
        env=dict(X=J*n*(S+L**2),a=a,b=-J*e*a,d=d,c=J*e*d,
                 a3=ctx.constant(0),b3=ctx.constant(0),c3=u,d3=-J*e*u)
        for i in range(10):
            p=g['P'+str(i)]*v**(i+1)
            q=g['Q'+str(i)]*(v**(i-1) if i else vi)*w
            env['P'+str(i)]=(J*n)**(i+1)*p
            env['T'+str(i)]=n*(J*n)**i*(p-q)
        self.subs=[self.red(env.get(k,g.get(k,ctx.constant(0)))) for k in s.names]
        self.represented=[k in env or k in g for k in s.names]
        self.J=J

    def red(self,p):
        for r in self.rules:
            p=p%r
        return p

    def collect(self,f,tag,d):
        # D^i of the physically multiplied equation. d is d_row+i.
        assert all(v<=0 or ok for v,ok in zip(f.degrees(),self.represented))
        p=f.compose(*self.subs)
        if tag=='C':
            p*=-self.J
        p=self.red(p*self.inverse**(d+2)*self.vi**d*self.wi)
        c=self.c
        j,k=c.idx['k'],c.idx['L']
        blocks={}
        for exp,value in p.to_dict().items():
            v,vi,w,wi=exp[-4:]
            assert not (exp[j]-exp[k])%2
            key=v-vi,w-wi,(exp[j]-exp[k])//2
            exponent=list(exp[:-4])
            exponent[j]=exponent[k]=0
            row=blocks.setdefault(key,{})
            assert tuple(exponent) not in row
            row[tuple(exponent)]=value
        return {key:c.R.from_dict(b) for key,b in blocks.items()}

    def compare(self,f,tag,d,index,expected,table):
        blocks=self.collect(f,tag,d+index)
        c=self.c
        n,S,e,A,F,L,H,l,t=c.get('n S e A F T H l c')
        full={}
        second=c.z
        for (a,b,k),x in blocks.items():
            # scale v^a w^b K^k. At w=v^2, c=1/v, write the result
            # as a product of c, H and 1/K, leaving c-power 0 or 1.
            loss=-a-2*b
            assert loss>=max(0,2*k),(tag,index,a,b,k)
            h,r=divmod(loss,2)
            if 2*h+r-k<=2:
                second+=t**r*(n**2*H)**h*((S+e)*l)**(h-k)*x
            if index==0:
                assert a<=0
                if loss==2*k:
                    # Only such terms can be on a positive-beta face.
                    assert k>=0 and b+k>=0
                    full[b+k,k]=full.get((b+k,k),c.z)+x*(n**2*H)**k

        def mapped(y):
            return c.sub(y,A=-(S+e)*A,F=-(S+e)*F)
        if index==0:
            for key in set(table)|set(full):
                want=mapped(table.get(key,{}).get(tag,c.z))
                have=c.red(full.get(key,c.z))
                assert have==want,(tag,key,len(have-want))
            print(tag,'direct leading scales matched',len(full),'blocks',flush=True)
        # Filter F and L too, after substituting the three scalar powers.
        indices=[c.idx[x] for x in ['F','T','c','l','H']]
        keep={k:v for k,v in second.to_dict().items() if sum(k[i] for i in indices)<=2}
        have=c.red(c.R.from_dict(keep))
        want=mapped(expected)
        q,r=divmod(want,t**2)
        want=c.red(q*n**2*H*(S+e)*l+r)
        assert have==want,(tag,index,len(have-want),str(have-want)[:200])
        print(tag,index,'raw',len(f),'degree <=2',len(have),'matched',flush=True)


def run():
    s,F=check_rows()
    # Compare to the regular symbolic pipeline, reusing the checked
    # unsigned inputs. The direct calculation itself acts on s,F only.
    a=Sign()
    G={tag:a.change(s,x) for tag,x in F.items()}
    c,fs,jet=model(source=(a,G))
    table=leading(c,c.faces(a,G,loss=99),False)
    direct=Direct(c,s)
    for tag,d,mx in zip('QCMN',[2,3,4,5],[5,4,4,2]):
        f=F[tag]
        if tag=='M':
            f=s.red(s.k**2*f)
        for j in range(mx+1):
            if j:
                f=s.D(f)
            direct.compare(f,tag,d,j,fs[tag+str(j)],table)
    print('all scale and physical prolongation checks passed')


if __name__=='__main__':
    try:run()
    except Exception:
        import traceback;traceback.print_exc()
        sys.exit(3)
