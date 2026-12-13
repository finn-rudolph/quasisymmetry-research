"""C43 projections keeping exact tails at large k."""
from pole import *
from reduced import reduce,step
import sys
def info(r,f,name,details=0):
    tab=blocks(r,f)
    print(name,len(f),flush=True)
    for c in (0,1):
        m,u=faces(tab,1,c)
        print("c",c,"degree",m,"blocks",[(z,len(tab[z])) for z in sorted(u)],flush=True)
    for j in sorted(set(k[0] for k in tab),reverse=True):
        a,c=max(((v,u) for k,v,u in tab if k==j))
        o=tab[(j,a,c)]
        print("power",j,"weight",a,"size",len(o),str(o) if details and len(o)<12 else '...',flush=True)
def build():
    r,rows=raw(4)
    F=reduce(r,rows)
    F["M"]=step(r,F)
    return r,rows,F
def main(mode=1):
    r,rows,F=build()
    f=rows["C43"]
    info(r,f,"raw",1)
    for name in ["C","M"]:info(r,F[name],name,0)
    if mode:
        forms=prepare(r,rows,8)
        if mode>=2:
            f=basic_reduce(r,f,forms,4,verbosity=1)
            info(r,f,"after Q",1)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
