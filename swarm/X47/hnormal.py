# Last updated 2026-11-27 06:36 by X47
"""Compute normal equations about the exceptional hypersurface of the two h-blow-up charts."""
from functools import reduce
from pathlib import Path
import pickle,sys
from flint import fmpq
from qslib import singular
from structure import polynomials
from hstrict import strict

def chart_rows(path,chart):
    ns,ctx,rows=polynomials(path)
    return ns,ctx,strict(ctx,rows,chart)

def pole(path):
    ns,ctx,fs=chart_rows(path,'pole')
    q=fmpq(1,24)
    coeff=[]
    for i in (0,7):
        f=fs[i]
        assert not f.subs({'g':0,'z':q})
        subs={'g':0,'z':q,'h':0}
        coeff.append([f.derivative(ns.index(n)).subs(subs) for n in ('z','g')])
    det=coeff[0][0]*coeff[1][1]-coeff[1][0]*coeff[0][1]
    print('two normal rows at c=0,z=1/24,b=0',[[str(c) for c in row] for row in coeff], 'det',det.factor(),flush=True)
    assert len(det)==1 and all(not j or ns[i]=='s' for i,j in enumerate(det.degrees()))
    c=det.leading_coefficient()
    assert int(c.p)%65521 and int(c.q)%65521

def finite(path,save,stats=True):
    ns,ctx,fs=chart_rows(path,'finite')
    h=ctx.gen(3)
    vals=[f.subs({'h':0}) for f in fs]
    common=reduce(lambda a,b:a.gcd(b),vals)
    ms=common.term_content()
    F=common/ms
    co=[f/F for f in vals]
    c=co[7]
    print('boundary generator',F.factor(),'coefficient of row 7',c.factor(),flush=True)
    assert len(c)==1 and all(not j or ns[k] in ('s','z') for k,j in enumerate(c.degrees()))
    # Each new polynomial follows from the exact strict transform as h!=0. Use only its h^0 piece here.
    f1=[f.derivative(3).subs({'h':0}) for f in fs]
    rows=[F]
    full=[fs[7]]
    for j,v in enumerate(fs):
        if j==7: continue
        q=c*f1[j]-co[j]*f1[7]
        new=(c*v-co[j]*fs[7])/h
        assert q==new.subs({'h':0})
        content=new.term_content()
        e=tuple(k if ns[i] in ('s','z') else 0 for i,k in enumerate(content.monoms()[0])) if new else (0,)*6
        if new: new=new/ctx.from_dict({e:1})
        if new:
            new=new/new.leading_coefficient()
            full.append(new); rows.append(new.subs({'h':0}))
    pack=[{tuple(map(int,m)):(int(c.p),int(c.q)) for m,c in f.terms()} for f in full]
    Path(save).write_bytes(pickle.dumps((ns,pack)))
    if not stats:
        return
    gs=[f for f in rows if f]
    print('first normal elimination',len(gs),'nonzero rows', 'common',reduce(lambda a,b:a.gcd(b),gs).factor(),flush=True)
    vs=['x','z','w','s','g','iv']; p=65521
    sc=[singular.ring(p,vs),'option(redSB);',singular.ideal(gs,char=p),'ideal J=I,iv*s*z*(8*z-1)-1;',
        'ideal B=std(J);',singular.emit('dim','dim(B)'),singular.emit('n','size(B)'),
        'LIB "primdec.lib"; list L=minAssGTZ(J);',singular.emit('primes','string(L)')]
    ans=singular.run('\n'.join(sc),timeout=100,cores='4-7',max_rss_gb=2.7)
    print(ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    if not ans.ok: raise SystemExit(3)

if __name__=='__main__':
    pole(sys.argv[1]); finite(sys.argv[1],sys.argv[2])
