"""Bounded shifted tilt s, V=Ds-s^2-n^2 and possibly singular L at k=0."""
from slow_red import *
def main(mmax=3,cut=0):
    r,F=raw(mmax)
    for name,f in F.items():
        b=group(r,f,**weights(0,2,0,2))
        print(name,len(f),[(i,len(u)) for i,u in b.items()],flush=True)
        h=b[max(b)]
        print("front",h if len(h)<40 else "...",flush=True)
        u=group(r,f,ki=1,k=-1)
        print("h",[(i,len(z)) for i,z in u.items()],flush=True)
        h=u[max(u)]
        if len(h)<=28:print("direct",h,flush=True)
    M=max(j for j in range(1,11) if any(f.degrees()[r.idx[f"V{j}"]]>0 for f in F.values()))
    fs=forms(r,F,M)
    for name,f in F.items():
        if name=="Q2" or name=="H":continue
        w=weights(0,2,0,2)
        y=reduce(r,f,fs,cut)
        p=group(r,y,**w)
        print("reduced",name,len(y),[(i,len(u)) for i,u in p.items()],flush=True)
        h=p[max(p)]
        if len(h)<=46:print("top reduced",h,flush=True)
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
