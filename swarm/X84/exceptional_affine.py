"""Regular coordinates at the two pole values of the F/L affine W solve."""
import sympy as s
from l_cubic import jet3
from l_interior import branch
from angular_system import angular,w,a,l,f,j,o,K

def main(engine):
    fs=angular(engine,5,2)
    rows={k:s.expand(fs[k].subs({l:1,K:0,j:(4-o)*a**2/f})) for k in ['W','B','DB','DB2','DW','Z','H']}
    w0=(1-f)/16;wx=branch(rows,w0);print('W slopes',wx[1],wx[2],flush=True)
    for key in ['B','DB','DB2','DW','Z','H']:
        n=2 if key=='H' else 3
        yy=jet3(rows[key],w0,wx,n)
        print(key,'at -1/3 using n as parameter',s.factor(s.limit(yy/wx[1]**n,f,-s.Rational(1,3))),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
