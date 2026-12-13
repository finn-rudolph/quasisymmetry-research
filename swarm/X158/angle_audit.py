"""Stationary points, projected rates and the high-angle comparisons.

Read the projected system as rational polynomials. For the angular limit
change each monomial's powers directly, without the SymPy substitutions.
"""
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq_mpoly, fmpq_mat


def check():
    old='y v a b s u z c m H'.split()
    names=old+'x q l C d i h'.split()
    ctx=fmpq_mpoly_ctx.get(names)
    g=dict(zip(names,ctx.gens()))
    y,t,a,b,s,U,V,F,B,G,x,q,l,c,d,j,h=ctx.gens()
    one,zero=ctx.constant(1),ctx.constant(0)
    rows={}
    for line in Path(__file__).with_name('shift.txt').read_text().splitlines():
        if line.startswith('form '):
            _,k,val=line.split(' ',2)
            rows[k]=fmpq_mpoly(val,ctx)
    def sub(f,**kw):
        return f.compose(*(kw.get(k,p)*one for k,p in g.items()))
    def E(f):
        return sum(rows[k]*f.derivative(i) for i,k in enumerate(old[:-1]))
    v=a-b*t
    assert E(2*a+y/2-B/4)==(2-2*a-v)*(2*a+y/2-B/4)
    assert E(F)*B-E(B)*F==2*(F+t*B)*B
    assert E(U*B+F*V)==(2-4*a-4*v)*(U*B+F*V)
    assert E(a)==a*(2-v)-2*a*a-(v*y+B)/4
    print('W, D0, common clock and a rates agree')
    for name,Y,T,A,D,S,P,Q,L,M in [
          ('P',0,1,0,2,-4,0,0,0,0),
          ('E',0,1,2,4,-8,0,0,48,0),
          ('D',0,j,0,0,0,0,0,0,0),
          ('B1',-4,1,1,1,0,0,0,F,0),
          ('B2',-4,1,1,2,-2,0,0,0,0),
          ('B3',-4,1,1,3,-6,0,0,0,0),
          ('Q',-4,1,1,5*one/3,-10*one/9,32*one/27,32*one/27,0,0),
          ('D4',0,1,one/2,3*one/2,-3*one/2,0,0,-4,4),
          ('D8',y,1,1,3,-6,0,0,-8-2*y,8+2*y)]:
        data=dict(zip(old,(Y,T,A,D,S,P,Q,L,M)))
        for key,f in rows.items():
            val=sub(f,**data)%(j*j+1)
            assert not val, (name,key,val)
        rate=2*(1-A) if name in ('P','D') else 2*D
        print('stationary',name,'outgoing rate',rate)
    # Restrict U=V=0, q=tb, l=ts, c=-F/(tB), x=t^(-2).
    def collect(k,r):
        out=zero
        for m,z in rows[k].to_dict().items():
            Y,T,A,D,S,P,Q,L,M,H=m[:10]
            if P+Q:
                continue
            deg=r+D+S-T-L
            assert deg>=0 and not deg%2
            out+=z*y**Y*a**A*q**D*l**S*(-c)**L*B**(L+M)*G**H*x**(deg//2)
        return out
    Da,Ds,R,N=[collect(k,r) for k,r in [('a',0),('s',1),('R',2),('N',2)]]
    v=a-q
    rest=x*(2*q*q+2*q*l-10*a*q-6*a*l-2*l)
    rate=a*a+(v-2)*a+Da-4*v-8-q*q*x+(2*q-l)*x
    assert 4*(Ds-rest)==y*rate+B*(3*a-q*x)
    print('large Y comparison is an exact identity before taking limits')
    # Higher cancellations with B=2Y+8a. i denotes 1/Y.
    def coef(f,degree):
        val=sub(f,m=2*y+8*a,q=a+2-d*j)%(y*j-1)
        assert val.degrees()[0]<=degree
        return ctx.from_dict({(0,)+m[1:]:z for m,z in val.to_dict().items() if m[0]==degree})
    assert coef(R,2)==-(4*G-7)*(x-1)/2
    d0=-4*a*a*x-4*a*a-16*a*x+16*a-4*l*x-16*x
    assert coef(Ds,1)==(d0-d)/16
    high=sub(coef(N,2),H=7*one/4,d=d0)
    assert high==(x-1)*(2*a*a+8*a+l+8)*(6*a*x+2*c+x-3)/30
    print('large Y quartic and quintic coefficients agree')
    # At the pole test the linear system directly over Q at h=1,3,6.
    # The first five equations are regular. Multiply the l equation by x.
    rt=q*(1-x)
    f=[Da,l+(rt-v)*q,2*(1-a)*y,2*c-2-c*rt,-2*x*rt,Ds+x*l*rt,R,N]
    keys=['a','q','y','C','x','l']
    data=dict(zip(keys,(1,3,-8,-2,0,-15)))
    cols=[a,q,y,c,x,l]
    def lin(p):
        val=sub(p,m=2*y+8*a,H=one/4)
        assert not sub(val,**data)
        # Keep the linear part around the specified point.
        return sub(val,**{k:val0+g[k] for k,val0 in data.items()})
    r=[]
    for i,p in enumerate(f):
        z=lin(p)+(h*cols[i] if i<5 else zero)
        r.append([sub(z.derivative(names.index(k)),**dict.fromkeys(keys,0)) for k in keys])
    def det(indices,at):
        return fmpq_mat([[sub(v,h=at).to_dict().get((0,)*len(g),0)
                          for v in r[i]] for i in indices]).det()
    for n in range(6):
        assert det(range(6),n)==4*(n-6)*(n-3)*(n-1)**2
    # The degree is at most five by the first five rows.
    vals=[-5*det([0,1,2,3,6,7],n)/192 for n in (1,3,6)]
    assert vals==[112,-3600,-36288]
    print('pole matrix by rational evaluations, second scaled minor',vals)
    print('Angular comparisons passed')


if __name__=='__main__':
    check()
