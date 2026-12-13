"""Diagonal parts of X152's signed residue rows at s=-I*n."""
import sys
sys.path.insert(0,'swarm/X152')
from signed import signed, normal, sy

def run():
    s,ff=signed()
    F=normal(s,ff)
    v,H,L,w,A,D,Z=s.get("v U G V A D Z")
    mp={'P'+str(i):s.z for i in range(1,7)}
    for k in 'CMN':
        z=s.sub(F[k],A=s.z,Z=s.z,**mp)
        for tag,c,values in [('m=-1',-s.one,dict(U=s.z,V=3*L,D=-20*L)),
                             ('m=-2/3',-2*s.one/3,dict(G=s.z,V=s.z,D=8*H/27))]:
            actual=s.sub(z,v=c,**values)
            print(k,tag,actual,flush=True)
    print('done')
if __name__=='__main__':
    try:run()
    except Exception:
        import traceback; traceback.print_exc(); raise SystemExit(3)
