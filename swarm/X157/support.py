from lproject import *
from collections import defaultdict
def supports(r):
    rows=polys(r)+([r.rel['E']] if 'E' in r.rel else [])+[r.f0,r.fd]
    shifts=[(4,1),(5,-1),(5,0),(5,1)]+([(6,2)] if 'E' in r.rel else [])+[(3,1),(3,2)]
    for name,p,(a,c) in zip('BCDb'+('E' if 'E' in r.rel else '')+'fg',rows,shifts):
        pows=defaultdict(list)
        for mon,coef in p.to_dict().items():
            U=lambda j:int(mon[r.idx[j]])
            de=a-U('H')-U('p0')-U('t0')-U('m')-2*U('A')
            dg=c+U('K')-U('r')+U('G')-U('iG')+U('A')
            pows[de,dg].append((mon,coef))
        print(name)
        for P in sorted(pows):
            j,h=P
            n=len(pows[P])
            ll=min(int(i[r.idx['m']]) for i,k in pows[P])
            if j<2*h:
                print(P,ll,n,str(r.ctx.from_dict(dict(pows[P])))[:300])
        print('slope=',sorted([(j,h) for j,h in pows if j==2*h]))
if __name__=='__main__':supports(Reduced(full=True))
