import sys
from circle import search
import numpy as np
def main(n=2,q1=.8,q2=2.7,samples=50):
    for Q in np.linspace(q1,q2,samples):
        C,found=search(n,Q,spacing=75)
        e=[]
        for x,y,l,r,z,s in found:
            if x<1e-6 or y<1e-5 or y>np.pi-1e-5: continue
            dh=l*r*(np.sinh(x)**(-2))
            if l*r>0:
                print("CANDIDATE",n,Q,x,y,l,r,z,s,flush=True)
            e.append(abs(dh))
        print('%.6f %d %d %.4g'%(Q,len(found),len(e),min(e,default=0)),flush=True)
if __name__=='__main__':
    main(*([int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])] if len(sys.argv)>1 else []))
