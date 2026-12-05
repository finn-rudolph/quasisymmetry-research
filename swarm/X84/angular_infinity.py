"""Linearized angular equations when P exceeds the other first-order scales."""
from angular_system import angular,w,a,l,f,j,o,K
import sympy as s

def main(engine):
    fs=angular(engine,5,2)
    z={w:1,a:0,l:0,f:0,j:0}
    keys=['W','B','B2','Z','DW','DB','DB2','DZ']
    for name,gs,var in [('W only',keys,[a,l,f,j]),('regular H',['H','DH','DDH']+keys,[a,l,f,j]),
                         ('omega4',keys,[a,l,j])]:
        mat=s.Matrix([[v.diff(i).subs(z) for i in var] for v in (fs[k] for k in gs)])
        print(name,'matrix',list(zip(gs,mat.tolist())),'null',mat.nullspace(),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
