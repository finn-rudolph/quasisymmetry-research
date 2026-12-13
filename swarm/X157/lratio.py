from lcomb import Reduced
from fractions import Fraction as Q
def classify(r,p,pars,upper,j=0):
    result={}
    for mon,c in p.to_dict().items():
        e=sum(mon[r.idx[name]]*z for name,z in pars.items())
        b=mon[r.idx['m']]
        result.setdefault((int(e),int(b)),{})[mon]=c
    result={k:v for k,v in result.items() if k[0]==max(l for l,b in result if b==k[1])}
    rng=set([j,upper])
    for h,b in result:
        for k,d in result:
            if b<d and j<Q(h-k,d-b)<upper:rng.add(Q(h-k,d-b))
    ok=[]
    for t in sorted(rng):
        keys=[k for k in result if k[0]+t*k[1]==max(h+t*b for h,b in result)]
        if len(keys)>1 or t in [j,upper]:ok.append((t,keys))
    return ok,{k:r.ctx.from_dict(v) for k,v in result.items()}
if __name__=='__main__':
    r=Reduced(full=True)
    for d in [1,2,4,20]:
        print('d',d)
        for k,q in [('A*',r.der['A']),('B',r.B),('fd',r.fd),('f0',r.f0),*r.rel.items()]:
            opt,ps=classify(r,q,dict(K=2,r=-2,p0=d,t0=d,G=2,iG=-2,H=d,A=2*d+2),d+2,-2)
            print(k,' '.join(str(t)+':'+','.join(str(v) for v in tags) for t,tags in opt))
            if d in [1,20]:
                for key in sorted(set(k for t,j in opt for k in j),reverse=True):
                    print('  ',key,len(ps[key]),str(ps[key])[:160])
