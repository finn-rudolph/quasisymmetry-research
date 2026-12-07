import sys, itertools
sys.path.insert(0, "../rows")
import laurent
from laurent import ALL, CHART, CONST
L = laurent.load("../rows")
idx = {n:i for i,n in enumerate(ALL)}
it,ic,id_,ia,iu,iv,ie = [idx[k] for k in CHART]
rows = [L.chart[n] for n in laurent.ROWS]
def topconsts(f, w):
    best=None; S=set(); n=0
    for ex in f:
        dg = ex[it]*w[0]+ex[ic]*w[1]+ex[id_]*w[2]+(ex[ia]+ex[iu]+ex[iv]+2*ex[ie])*w[3]
        if best is None or dg>best: best=dg; S=set(); n=0
        if dg==best:
            n+=1
            for k in CONST:
                if ex[idx[k]]: S.add(k)
    return best, n, S
res=[]
for wv in (1,0):
  for w in itertools.product(range(-2,3), repeat=3):
    if wv==0 and (w==(0,0,0) or max(abs(x) for x in w)>1): continue
    ww = w+(wv,)
    allc=set(); nt=[]
    for f in rows:
        b,n,S = topconsts(f, ww); allc|=S; nt.append(n)
    res.append((len(allc), ww, sorted(allc), nt))
res.sort()
for r in res:
    print(r[1], r[2], r[3])
