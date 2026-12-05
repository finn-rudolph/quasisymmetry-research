"""Compare exact angular slopes at the pure speed model as functions of L/V."""
import sympy as s
from pathlib import Path

def main(stem):
    rr,c,d,x=s.symbols('r c d x');y=s.Symbol('y') # y=d/c
    loc={str(v):v for v in (rr,c,d,x)}
    rows={}
    for line in Path(__file__).with_name(stem).read_text().splitlines():
        k,sep,t=line.partition(' second ')
        if sep and k in ('H41','H42','DW30','DW31','DH41','DH42'):
            v=s.sympify(t,locals=loc);rows[k]=s.factor(v.subs(d,c*y))
    rows['sum']=s.factor(rows['H41']+rows['H42'])
    roots={}
    for k,v in rows.items():
        assert not s.diff(v,x,2)
        xx=s.factor(-v.subs(x,0)/v.diff(x))
        n,d0=xx.as_numer_denom();root=s.factor(n.subs(rr,0)/d0.subs(rr,0))
        roots[k]=xx
        print(k,'root at 0',root,'first',s.factor((n.diff(rr)*d0-n*d0.diff(rr)).subs(rr,0)/d0.subs(rr,0)**2),flush=True)
    for k in rows:
        z=s.factor(roots[k]-roots['H41']);n,d0=z.as_numer_denom()
        if not n:continue
        p=s.Poly(n,rr);m=min(x0[0] for x0,b in p.terms())
        print('difference from B',k,'order',m,'coeff',s.factor(p.nth(m)/d0.subs(rr,0)),flush=True)
    print('complete')
if __name__=='__main__':
    import sys
    main(sys.argv[1])
