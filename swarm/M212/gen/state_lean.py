"""M212: writes lean-pressure/QS/Proofs/MomentFieldState.lean from the sympy certificates."""
import re, sys
import sympy as sp
w,x,y,m,h,u,nu,E,g,lam,C,al,be,p0,p1,p2,p3 = sp.symbols('w x y m h u nu E g lam C al be p0 p1 p2 p3')
r = x**2+y**2
consts = {'E':'cE','g':'cg','lam':'cl','C':'cC','al':'ca','be':'cb','p0':'c0','p1':'c1','p2':'c2','p3':'c3'}
def lean(e, usym='u'):
    s = sp.sstr(sp.expand(e), order='lex').replace('**','^')
    for k,v in sorted(consts.items(), key=lambda t:-len(t[0])):
        s = re.sub(r'\b%s\b' % k, v, s)
    s = re.sub(r'\bnu\b', 'w⁻¹', s)
    s = re.sub(r'\bu\b', usym, s)
    return s
def wrap(s, ind=4, width=96):
    toks = s.split(' ')
    lines, cur = [], ' '*ind
    for t in toks:
        if len(cur) + len(t) + 1 > width and cur.strip():
            lines.append(cur.rstrip()); cur = ' '*ind
        cur += t + ' '
    lines.append(cur.rstrip())
    return '\n'.join(lines)
S = r*h + w*y/2
G = g - (h+lam)*S
DG = -u*S - (h+lam)*(r*u)
Phi = w*(p1 + 2*p2*m + p3*(m**2 + nu**2)) - al
h2l = DG*nu + G*(-(2*w*x)*nu**2) - C*((h-2*y)*x) - ((2*y*nu)*(r*u) + m*Phi)
h2r = w*(p0 + 2*p1*m + p2*(m**2+nu**2)) - be
Dst = r*h + E*y + lam*r/2
A1 = x*(lam*r + w*y/2 - C*w/2)
A0 = x*(lam*w*y/2 - g + C*w*y)
Pm = p0 + 3*p1*m + 3*p2*m**2 + p3*m**3
R = (w**2*Pm + p2 + p3*m - be*w - al*w*m)/2
L = r*x*h**2 + A1*h + A0 - R
target = sp.expand(Dst*u - L + (w/2)*(h2l - h2r))
Q, rem = sp.reduced(target, [w*nu - 1, x**2 + y**2 - E + w/4], nu, x, y, w, m, h, u, E, g, lam, C, al, be, p0, p1, p2, p3, order='lex')
assert rem == 0
def Dc(f):
    return sp.expand(sp.diff(f,w)*2*w*x + sp.diff(f,x)*((2*y-h)*y-w/4) + sp.diff(f,y)*(h-2*y)*x + sp.diff(f,m)*2*y*nu)
DA1, DA0 = Dc(A1), Dc(A0)
Rw, Rm = sp.diff(R,w), sp.diff(R,m)
Dr = -w*x/2
B2 = -w*x**2/2 + r*(2*y**2 - w/4)
psi0 = sp.expand(r*(B2*h**2 + DA1*h + DA0))
psi1 = sp.expand(2*r**2*x*h + r*A1 - r*(h*Dr + E*(h-2*y)*x + lam*Dr/2) - Dst*w*x/2)
pieces = {
 'psiQ2': ('(cl cC w x y : K)', psi0.coeff(h,2)),
 'psiQ1': ('(cg cl cC w x y : K)', psi0.coeff(h,1)),
 'psiQ0': ('(cg cl cC w x y : K)', psi0.coeff(h,0)),
 'psiS1': ('(cE x y : K)', psi1.coeff(h,1)),
 'psiS0': ('(cE cl cC w x y : K)', psi1.coeff(h,0)),
 'rForceW': ('(ca cb c0 c1 c2 c3 w m : K)', Rw),
 'rForceM': ('(ca c1 c2 c3 w m : K)', Rm),
}
out = []
for name,(args,e) in pieces.items():
    out.append(f"/-- Generated piece `{name}` of X156 §2 (`swarm/M212/gen/state_lean.py`). -/\n"
               f"def {name} {args} : K :=\n{wrap(lean(e))}\n")
defs = '\n'.join(out)
qnu = wrap(lean(Q[0], '(D h)'), 6)
qen = wrap(lean(Q[1], '(D h)'), 6)
tmpl = open(sys.argv[1]).read()
open(sys.argv[2],'w').write(tmpl.replace('@@DEFS@@', defs).replace('@@QNU@@', qnu).replace('@@QEN@@', qen))
print('ok')
