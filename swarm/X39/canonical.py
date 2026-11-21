# Last updated 2026-11-21 14:18 by X39 (Codex)
"""Test a four-column canonical image and factor degree-to-degree defects.
Run: swarm/sw run X39 swarm/X39/canonical.py [maxstage].
Exact identities with h,g,s and the low jet symbolic; uses the referee engine.
"""
from pathlib import Path
import sys
from math import comb
import sympy as sp
saved=sys.argv[:]
sys.argv=[sys.argv[0]]
ns={'__name__':'prior_definitions'}
src=Path('swarm/X39/prior/p1_line_derivative.py').read_text()
exec(compile(src.split("print('engine head executed")[0], 'prior_definitions','exec'),ns)
sys.argv=saved
E=type('Prior',(),ns)
Lmax=int(saved[1]) if len(saved)>1 else 14
h,g,s=sp.symbols('h g s')
H=h+2*s
def cv(p): return sp.sympify(str(p))
def simp(p): return sp.cancel(p)
def b(n,j): return comb(n,j) if 0<=j<=n else 0
previous=None
first=None
for L in range(9,Lmax+1):
    m=L-7
    cols,zt=E.columns(L)
    def q(nam,a,j,c): return cv(cols[nam].get((a,j,c),E.ZERO))
    px=q('X0',m,0,3)
    pk=q('K',m,1,2)/(m+1)
    shift=simp((q('X0',m,1,2)/px+6*H)/(m+1))
    def u(j): return simp(q('X0',m+2-j,j,1)/px-shift*q('K',m+2-j,j,1)/pk)
    # Remove 12H² y² Re(zeta)^m; solve remaining r² Re(zeta)^m modulo harmonic and x-only.
    v2=simp(u(2)-12*H*H)
    v4=simp(u(4)+12*H*H*b(m,2))
    aa,ee=sp.symbols('aa ee')
    sol=sp.solve([aa*(1-b(m,2))-ee*b(m+2,2)-v2,
                  aa*(b(m,4)-b(m,2))+ee*b(m+2,4)-v4],(aa,ee))
    a=simp(sol[aa]); e=simp(sol[ee]); f=simp(u(0)-a-e)
    if first is None: first=a
    residuals=[]
    for j in range(0,m+3,2):
        sign=(-1)**(j//2)
        harm=sign*b(m,j)
        harm_before=(-1)**((j-2)//2)*b(m,j-2) if j>=2 else 0
        expected=12*H*H*harm_before+a*(harm+harm_before)+e*sign*b(m+2,j)+(f if j==0 else 0)
        if simp(u(j)-expected)!=0: residuals.append((j,sp.factor(simp(u(j)-expected))))
    vbad=[]
    for j in range(1,m+2,2):
        actual=simp(q('X0',m+1-j,j,2)/px-shift*q('K',m+1-j,j,2)/pk)
        expected=-6*H*(-1)**((j-1)//2)*b(m,j-1)
        if simp(actual-expected)!=0: vbad.append(j)
    kbad=[]
    # K's U includes arbitrary harmonic and x-only gauges.
    ku={j:simp(q('K',m+2-j,j,1)/pk+2*H*((-1)**(j//2)*b(m,j)+((-1)**((j-2)//2)*b(m,j-2) if j>=2 else 0))) for j in range(0,m+3,2)}
    ke=simp(-ku[2]/b(m+2,2)); kf=simp(ku[0]-ke)
    for j,v in ku.items():
        if simp(v-ke*(-1)**(j//2)*b(m+2,j)-(kf if j==0 else 0))!=0:kbad.append(j)
    print('L',L,'m',m,'canonical U residuals',residuals,'V failures',vbad,'K failures',kbad,flush=True)
    # Corrected Appell remainder; zero at j=0,2,4 by the chosen gauge.
    predicted=[]
    for j,res in residuals:
        want=sp.Rational(12*(j-4)*(j-2),j*(j-1))*(-1)**(j//2)*b(m,j-2)*(s-h)*(5*h+4*s)
        predicted.append(simp(res-want)==0)
    beta=3*(5*h+4*s)*(g-4*h+4*s)
    law=simp(a-(3*first+(m-2)*beta)/(m+1))==0
    assert all(predicted) and law and not vbad and not kbad
    # Also ensure all expected nonzero remainder entries were tested.
    assert {j for j,r in residuals}==set(range(6,m+3,2))
    print('corrected canonical model and a_m degree law: PASS',flush=True)
    print('a_m =',sp.factor(a),flush=True)
    if previous is not None:
        beta=sp.factor(simp((m+1)*a-m*previous))
        print('beta_m =',beta,flush=True)
    previous=a
print('DONE',flush=True)
