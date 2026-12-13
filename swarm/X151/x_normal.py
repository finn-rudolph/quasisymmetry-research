from vel import *
from zero_norm import coeff,J

def normal(N=4,M=5):
    q=Vel()
    w=dict(e=1,l=1,a=1,b=1,s=1)
    g=q.g
    rows=q.expansion(0,N,M+1,w,verbose=False)
    print("solution",[(i,len(f)) for i,f in group(q,q.solution,**w).items()])
    for f in rows[:2]:
        f=q.map(f,b=g["b"]-g["t"]*g["l"])
        for j,h in group(q,f,**w).items():
            print("power",j,len(h),h if len(h)<26 else "...",flush=True)
        print("pure",f.subs(dict(b=0,s=0)),flush=True)
    return q,rows
if __name__=='__main__':
    import sys
    normal(*map(int,sys.argv[1:]))
