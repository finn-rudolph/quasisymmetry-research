"""Exact finite angular ideals. Retain the first differentiated rows after W31."""
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[2]))
import sympy as s
from qslib import singular as sg
from angular_system import angular,w,a,l,f,j,o,K

def std(expr,variables,characteristic):
    pol=[s.Poly(s.cancel(x).as_numer_denom()[0],*variables).clear_denoms()[1].primitive()[1].as_expr()
         for x in expr if x!=0]
    names=list(map(str,variables))
    body=[sg.ring(characteristic,names),sg.ideal(pol,names),
          'option(redSB); ideal G=std(I);',sg.emit('basis','G'),sg.emit('dim','dim(G)')]
    ret=sg.run('\n'.join(body),timeout=160,max_rss_gb=2)
    if not ret.ok:
        print('unfinished',ret.reason,ret.errors[-350:],ret.output[-550:],flush=True)
        raise SystemExit(3)
    value=ret.values['basis']
    print('dim',ret.values['dim'],'chars',len(value),'basis',value[:3500],flush=True)
    return value

def main(engine,mode,characteristic):
    fs=angular(engine,5,2);z=s.Symbol('zz')
    keys=['W','B','B2','Z','DW','DB','DB2','DZ']
    if mode=='triple':
        sub={l:1,o:4-j*f/a**2}
        h=fs['H'].subs(sub)
        kap=s.factor(-h.subs(K,0)/h.diff(K))
        print('H pivot',s.factor(h.diff(K)),flush=True)
        sub[K]=kap
        keys+=['DH','DDH']
        guard=a*f*j
        var=[w,a,j,f,z]
    elif mode=='four_triple':
        sub={l:1,o:4,f:0}
        guard=a*j;var=[w,a,j,z]
    elif mode=='four_ea':
        sub={a:1,o:4,f:0,l:0}
        guard=j;var=[w,j,z]
    elif mode=='four_e':
        sub={j:1,o:4,f:0,l:0,a:0}
        guard=s.Integer(1);var=[w,z]
    elif mode=='four_a':
        sub={a:1,l:0,f:0,j:0,o:4}
        guard=s.Integer(1);var=[w,z]
    elif mode=='four_le':
        sub={l:1,o:4,f:0,a:0}
        guard=j;var=[w,j,z]
    elif mode=='four_la':
        sub={l:1,o:4,f:0,j:0}
        guard=a;var=[w,a,z]
    else:raise ValueError(mode)
    vals=[s.factor(fs[k].subs(sub,simultaneous=True)) for k in keys]
    print(mode,characteristic,'rows',[(k,len(s.Poly(v.as_numer_denom()[0],*var).terms())) for k,v in zip(keys,vals)],flush=True)
    std([*vals,guard*z-1],var,characteristic)
    print('complete',flush=True)

if __name__=='__main__':
    for mode in sys.argv[2].split(','):
        main(sys.argv[1],mode,int(sys.argv[3]))
