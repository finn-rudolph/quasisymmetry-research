"""Eliminate bounded half-speed poles with rational resultants."""
from slow_elim import *
import time
def eliminate(a,j):
    gs=a.gs
    if j==3:
        # b20 is (B-N)/2, so Ric2 has constant coefficient of N.
        g=gs.copy()
        g['b20']=(g['b20']-g['N'])/2
        a.pol={k:prim(h.compose(*g.values())) for k,h in a.pol.items()}
        print(a.pol['Ric2'],flush=True)
        a.change('Ric2','N')
        triples=[[a.pol[k] for k in ['Q3','M4','M5']]]
        w='b20'
    else:
        a.change('J1','N')
        m,r,q,v=[a.pol[k] for k in ['M1','Ric2','Q3','M4']]
        print(m,r,flush=True)
        ib=a.ix['b20']
        h=prim(m.resultant(r,ib))
        triples=[[h,prim(f.resultant(q,ib)),prim(f.resultant(v,ib))] for f in [m,r]]
        w='L'
    accum=a.c.constant(0)
    for h,u,v in triples:
        for p in [h,u,v]:
            print('poly',len(p),list(p.degrees())[-4:],flush=True)
        for t in (u,v):
            f=prim(h.resultant(t,a.ix[w]))
            print('resultant',len(f),list(f.degrees())[-4:],flush=True)
            accum=prim(f.gcd(accum))
        print('gcd',str(accum)[:300],flush=True)
    return accum
def test(j=3):
    src=load(2)
    a=Elim(*get(src,j,5 if j==3 else 4,False,True))
    a.easy()
    return eliminate(a,j)
if __name__=='__main__':test(*map(int,sys.argv[1:]))
