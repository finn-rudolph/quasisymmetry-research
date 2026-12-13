"""Series at the small-R end of a simultaneous scale."""
from faces import group, labels

def series(c,projections,mu=1,nu=0,alpha=1,through=7,mode='HAF',kappa=1):
    # P=z^-mu p, Q=z^(mu+nu) q. R=z^alpha.
    # p(0)=1, q(0)=1/2. H=4 z^alpha when nu>0.
    z,H,A,F,T=c.get('z H A F T')
    sub=dict(A=A*z**(alpha+mu-nu) if 'A' in mode else c.z,
             F=F*z**(alpha+3*mu-nu) if 'F' in mode else c.z,
             T=T*z**(5*mu-nu) if 'T' in mode else c.z,
             H=(H if nu==0 else 4)*z**(alpha-nu) if 'H' in mode else c.z)
    fs={}
    for (k,i),rows in projections.items():
        if k and not kappa:continue
        for label,v in rows.items():
            fs[label]=fs.get(label,c.z)+c.sub(v,**sub)*z**((2*mu+nu)*k)
    # Calculate coefficients efficiently by products of truncated series.
    mon={}
    for label,v in fs.items():
        f=group(c,v,{'z':1})
        for r,p in f.items():
            if r>through:continue
            terms={}
            for m,b in c.coeff(p,z=r).to_dict().items():
                m=list(m)
                jet=[]
                for i in range(8):
                    for s in ('P','Q'):
                        idx=c.idx[s+str(i)]
                        jet.extend([s+str(i)]*m[idx])
                        m[idx]=0
                terms.setdefault(tuple(jet),{})[tuple(m)]=b
            mon[label,r]={k:c.R.from_dict(d) for k,d in terms.items()}
    slots={s+str(i):[] for i in range(8) for s in 'PQ'}
    # Precompute product coefficients by convolution
    prod={():[c.one]+[c.z]*through}
    def term(jet,i):
        if i<0:return c.z
        if not jet:return prod[()][i]
        if len(jet)==1:return slots[jet[0]][i]
        r=prod.setdefault(jet,[])
        while len(r)<=i:
            j=len(r)
            v=sum((term(jet[:-1],l)*slots[jet[-1]][j-l] for l in range(j+1)),c.z)
            r.append(v)
        return r[i]
    def recur(i,p,q):
        slots['P0'].append(p)
        slots['Q0'].append(q)
        for j in range(7):
            for s,shift in [('P',-(1+j)*mu),('Q',nu+(1-j)*mu)]:
                f=slots[s+str(j)]
                r=sum((slots['P0'][i-l]*(2*(l+shift))*f[l] for l in range(i+1)),c.z)/alpha
                slots[s+str(j+1)].append(r)
        return {label:sum((b*term(jet,i-j) for j in range(i+1)
                           for jet,b in mon.get((label,j),{}).items()),c.z) for label in fs}
    def reset(i):
        for v in slots.values():del v[i:]
        for jet,v in prod.items():
            if jet:del v[i:]
    p,q=c.get('l0 y0')
    residual={}
    for i in range(through+1):
        v=recur(i,p,q) if i else recur(i,c.one,c.one/2)
        if i:
            a,b=(v['Q'],v['C'])
            m,n=c.diff(a,'l0'),c.diff(a,'y0')
            r,s=c.diff(b,'l0'),c.diff(b,'y0')
            det=m*s-n*r
            w=a-p*m-q*n
            u=b-p*r-q*s
            assert all(not c.diff(g,'l0') and not c.diff(g,'y0') for g in (w,u,m,n,r,s))
            def div(a,b):
                if not b.is_constant():
                    raise ValueError(('symbolic pivot',a,b))
                v,t=divmod(a,b)
                assert not t
                return v
            if det:
                x=div(n*u-s*w,det)
                y=div(r*w-m*u,det)
            else:
                print('free order',i,'Q pivot',m,n,'C',r,s)
                if n:
                    x=c.g['l'+str(i)]
                    y=div(-w-m*x,n)
                elif m:
                    y=c.g['y'+str(i)]
                    x=div(-w-n*y,m)
                else:x,y=c.get("l"+str(i)+" y"+str(i))
            reset(i)
            v=recur(i,x,y)
        for tag,f in v.items():
            if f:residual[tag+str(i)]=f
        if i<=3:print('  p,q',i,slots['P0'][i],slots['Q0'][i])
    replay(c,projections,slots,residual,mu,nu,alpha,through,mode,kappa)
    return residual,slots


def replay(c,projections,slots,residual,mu,nu,alpha,through,mode,kappa):
    """Repeat the calculation by truncated polynomial products.

    Use the full leading equations without the projection block scaling
    from series(). Track Laurent monomial shifts in each slot separately.
    """
    z=c.g['z']
    cap=z**(through+1)
    def poly(slot):
        return sum((v*z**i for i,v in enumerate(slots[slot])),c.z)
    env={}
    for tag,shift in [('P',-mu),('Q',mu+nu)]:
        w=poly(tag+'0')
        for i in range(8):
            name=tag+str(i)
            assert w==poly(name)
            env[name]=(shift,w)
            w=(poly('P0')*2*(z*c.diff(w,'z')+shift*w)/alpha)%cap
            shift-=mu
    for name in 'HAFT':
        value=c.g[name] if name in mode else c.z
        if value and name=='H' and nu:
            value=4*c.one
        env[name]=(0 if name=='T' else alpha,value)
    for label in 'QCMN':
        f=sum((table.get(label,c.z) for (i,j),table in projections.items()
               if kappa or i==0),c.z)
        total=c.z
        for mon,a in f.to_dict().items():
            shift=mu*labels[label]-nu
            factors=[]
            for name,d in zip(c.names,mon):
                if d:
                    v,m=env.get(name,(0,c.g[name]))
                    shift+=d*v
                    factors.extend([m]*d)
            if not all(factors) or shift>through:
                continue
            assert shift>=0
            val=a*z**shift
            for p in factors:
                val=(val*p)%cap
            total+=val
        assert total==sum((residual.get(label+str(i),c.z)*z**i
                           for i in range(through+1)),c.z),label
    print('  direct Laurent products matched through',through)

