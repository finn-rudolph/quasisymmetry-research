"""The two reciprocal charts of the angular section, keeping the first forcing."""
from first_p import First
from first import build,delta


def lift():
    q=First('u')
    q.lift(True)
    t,a,b,s,y,c,m,X,C,D,U,j,ni,Pi=(q.g[k] for k in 'v a b s y c m H u z x J ni Pi'.split())
    R,raw=build()
    def forced(p,d):
        p=delta(R,p,'a b')
        total=q.zero
        names=dict(X=X,h=ni,pp=q.pdict['pp'],c21=q.pdict['c21'])
        for mon,co in p.to_dict().items():
            w={l:i for l,i in zip(R.names,mon) if i}
            i,k,ki=w.pop('Gi',0),w.pop('k',0),w.pop('L',0)
            aa,bb=w.pop('a',0),w.pop('b',0)
            v,A,B,S=[w.pop(nm,0) for nm in ('Y','A','W','W1')]
            t0=d-w.pop('p',0)-v-A-B-2*S-aa-bb
            l0=i-(k-ki)//2
            y0=i-aa-bb
            pairs=max(-y0,-l0,0)
            assert t0>=2*pairs
            t0-=2*pairs;l0+=pairs;y0+=pairs
            scalar=q.one*co
            for nm,exp in w.items():
                scalar*=(names[nm] if nm in names else q.g[nm])**exp
            total+=scalar*(-j*t)**v*a**A*(j*b)**B*(j*s)**S*C**aa*D**bb*(1-t*t)**pairs*c**t0*m**l0*y**y0
        return q.red(total)
    add={'a':forced(R.d['A'],2),'s':q.red(-j*forced(R.d['W1'],3)),
         'R':forced(R.red(raw*R.k**2*R.g['Gi']),4)}
    assert not any(f.degrees()[q.idx[k]]>0 for f in add.values() for k in ['x','K'])
    def base(f):
        return q.map(f,x=c*X,K=Pi*ni*X**3*c**2*y**2*(1-t*t))
    rows={k:base(q.R0 if k=='R' else q.FF[k]) for k in add}
    return q,rows,add


def graded(q,f,w):
    parts={}
    for mon,co in f.to_dict().items():
        total=sum(i*w.get(k,0) for i,k in zip(mon,q.names))
        parts.setdefault(total,{})[mon]=co
    return {i:q.ctx.from_dict(t) for i,t in parts.items()}


def check():
    q,rows,add=lift()
    t,a,b,s,y,c,m,X,C,D,U,j,ni,Pi=(q.g[k] for k in 'v a b s y c m H u z x J ni Pi'.split())
    for k in rows:
        print(k,'addition',len(add[k]),add[k] if len(add[k])<20 else '',flush=True)
        inv=dict(u=-1,z=-1,m=1)
        lim=graded(q,add[k],inv)
        assert min(lim)>=(-1 if k=='R' else 0)
        print(k,'C infinite at c=0',min(lim),lim[min(lim)].subs(dict(c=0)),flush=True)
        if k=='R':
            assert not (lim[-1].subs(dict(c=0))-j*(X*ni*C-D)*(t*t*b*y/4-t*a*a-t*a*y/4+t*b*b-2*a*b+2*b-s-t*m*C/4))
            assert not lim[-1].derivative(q.idx['c']).subs(dict(v=0,b=0,c=0))
            rest=lim.get(0,q.zero).subs(dict(v=0,a=0,b=0,s=0,c=0))
            assert rest==(m*C)**2/4+10*m*C
            print('rest at C infinity',rest,flush=True)
        else:
            rest=lim[0].subs(dict(v=0,a=0,b=0,s=0,c=0))
            assert rest==(-m*C/4 if k=='a' else q.zero)
            print('rest at C infinity',rest)
        w=dict(v=-1,b=1,s=1,a=1,c=2,m=5,y=2,u=-3,z=-3,x=-2)
        wt=graded(q,rows[k]+add[k],w)
        d=min(wt)
        assert d==(-2 if k=='R' else 1)
        lead=wt[d].subs(dict(v=1))
        goal={'a':(2+b)*a,'s':2*b*b+(2*b-2)*s+(b-2)*y,
              'R':-8*b-32+j*(X*ni*C-D)*(b*b+2*b-s+b*y/4-a*a-m*C/4-c*X/2)}
        assert lead==goal[k]
        print(k,'t infinite',d,lead,flush=True)
        if k=='R':
            # In the second chart ell is divisible by 1/C.
            assert min(graded(q,rows[k]+add[k],inv))>=-1
    print('both charts pass')


if __name__=='__main__':check()
