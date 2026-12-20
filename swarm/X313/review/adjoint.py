"""Forward tests from review/disk.py. Compare to the lane only at the output."""
from disk import Frenet, A, b, w, wi, Ki, K, u, v, zero, I, names, D, R, normal, var, coeff, ctx
import sys, traceback

def impulses(a):
    f=Frenet(a)
    f.rate[2]=f.rate[4]=zero
    f.sb[4]=f.sj[4]=zero
    labels=[(h,i) for h,m in zip('TXdf',[5,5,4,4]) for i in range(m+1)]
    positions={idx:t for idx,t in enumerate(labels,12)}
    inputs={h:sum((var[names[ix]]*u**((5 if h in 'TX' else 4)-i)*v**i
                    for ix,(s,i) in positions.items() if h==s),zero) for h in 'TXdf'}
    result={}
    # In the scalar version shifts in D and b/K are at most 1, in b at most 2.
    # x, s, c and final projection can together move an exponent at most 5.
    for k in range(-7,10):
        for e in (0,1):
            t,X,d,forcing=[inputs[h]*b**e*(K**k if k>=0 else Ki**(-k)) for h in 'TXdf']
            t=t/5
            x=normal(X/2+D(t)+f.n*R(t)/2)
            y=normal(d-x.derivative(7)+f.sig*x.derivative(8)).integral(8)
            f.shape[5]=x,y,t
            curl=normal(f.residual(5,'curl')+forcing/6)
            y+=normal(6*coeff(curl,u=3,v=1)*Ki*wi/(20*a))*u**5
            f.shape[5]=x,y,t
            curl=normal(f.residual(5,'curl')+forcing/6)
            assert not coeff(curl,u=3,v=1)
            f.rows={'Q5':4*f.n*coeff(curl,u=4,v=0),
                    'C52':coeff(curl,u=2,v=2),'C53':coeff(curl,u=1,v=3)}
            for name,p in f.tests().items():
                for m,c in p.to_dict().items():
                    assert sum(m[12:])==1
                tab=result.setdefault(name,{})
                for ix,(h,i) in positions.items():
                    z=p.derivative(ix)
                    if z:tab[h,i,k,e]=z
    return result

def check(a):
    expected=impulses(a)
    raw=Frenet(a).raw()
    # Read lane functions only for the comparison.
    import projection
    other=projection.Disk(a)
    def remap(p):
        return ctx.from_dict({tuple(m[other.names['B' if s=='b' else s]] for s in names):c for m,c in p.to_dict().items()})
    other.prepare()
    for i in range(2,5):other.step(i)
    other.forward(4)
    check=projection.Project(other)
    check.sources(True)
    check.shapes(True)
    observed=check.contract()
    assert set(raw)==set(expected)==set(observed)
    for name,p in raw.items():
        tab=expected[name]
        assert tab=={k:remap(z) for k,z in check.weights[name].items()}
        assert p==remap(observed[name])
        print(name,'raw polynomial and all',len(tab),'weights match')
        if name=='B':
            for e in (1,0):
                print('  Euler weights',*(str(tab['T',2*i+1-e,1-e,e]) for i in range(3)))
    if a==2:
        assert all(not z for key,z in check.slots.items() if key[0]=='X' and key[2:]==(0,0))
if __name__=='__main__':
    try:
        if not __debug__: raise RuntimeError('Assertions required')
        for a in (1,2):check(a)
    except Exception:
        traceback.print_exc()
        sys.exit(3)
