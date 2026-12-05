"""Project the intermediate half-wall cubics onto affine rates and profile constants."""
from halfwall import run
from contextlib import redirect_stdout
from io import StringIO
import sympy as s
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2]))
from qslib import singular as sg

def prepare(engine):
    with redirect_stdout(StringIO()):field,H,forms=run(engine,'full')
    r,h,c,d,b,g,ll,mm,chi,o,z=s.symbols('r h c d b omG lGG mGGG chi omF zi')
    loc={str(v):v for v in (r,h,c,d,b,g,ll,mm,chi,o,z)}
    U,V=(1+r)/16,(1+h)/16
    S1=s.factor(192*U*V-16*(U+V)+1);S2=s.factor(512*U*V-24*(U+V)+1)
    guards=[r+1,h+1,r*h-1,S1.as_numer_denom()[0],S2.as_numer_denom()[0],o-4]
    def strip(p):
        p=s.cancel(p).as_numer_denom()[0]
        if p==0:return p
        pol=s.Poly(p,r,h,o,chi,domain='QQ').clear_denoms()[1].primitive()[1]
        for u in guards:
            v=s.Poly(u,r,h,o,chi,domain='QQ')
            while not pol.rem(v):pol=pol.exquo(v)
        return pol.as_expr()
    coeff=[];diag=[]
    for k,y in forms.items():
        if not y.n:continue
        orig=s.sympify(str(y.n).replace('^','**'),locals=loc)
        if k in ('H31','H32','H33'):
            print('separate lower row',k,'terms',len(y.n),flush=True)
            continue
        simp=s.expand(orig.subs({b:1,g:0,ll:0,mm:chi}))
        assert not s.expand(orig-simp.subs(chi,b*(g**3+3*g*ll+mm))),k
        pol=s.Poly(simp,c,d)
        assert len({sum(k) for k,_ in pol.terms()})==1
        vals=[strip(y) for y in pol.coeffs()]
        for py in vals:
            if py and py not in coeff and -py not in coeff:coeff.append(py)
        val=strip(simp.subs({c:1,d:(1+h)/(1+r)}))
        if val and val not in diag and -val not in diag:diag.append(val)
    print('guards',guards,'coefficient shapes',[s.Poly(t,r,h,o,chi).degree_list() for t in coeff],
          'diagonal shapes',[s.Poly(t,r,h,o,chi).degree_list() for t in diag],flush=True)
    return [r,h,o,chi,z],guards,coeff,diag,H

def solve(engine,target,char):
    var,guards,cc,dd,H=prepare(engine);r,h,o,chi,z=var
    pol=cc if target=='coeff' else dd
    pol+=[s.prod(guards)*z-1]
    names=list(map(str,var))
    script=[sg.ring(char,names,name='rateRing'),sg.ideal(pol,names),'option(redSB); ideal G=std(I);',sg.emit('dim','dim(G)'),sg.emit('size','size(G)'),sg.emit('basis','G')]
    ret=sg.run('\n'.join(script),timeout=120,max_rss_gb=2)
    if not ret.ok:
        print('unfinished',ret.reason,flush=True);return 3
    print('dim',ret.values['dim'],'size',ret.values['size'],'length',len(ret.values['basis']),
          'basis',ret.values['basis'][:2100],flush=True)
    print('complete',flush=True)
    return 0
if __name__=='__main__':sys.exit(solve(sys.argv[1],sys.argv[2],int(sys.argv[3])))
