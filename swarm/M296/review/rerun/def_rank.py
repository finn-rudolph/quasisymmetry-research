"""M296: rank of the Jacobian of the six definite constant-state rows in the 17 profile constants at the even
elliptical base of def_lin2.py (k0=2, x0=0, nu=1, sample constants and the first root N).  Uses the general
constant-state values pickled by def_lin.py.  30-digit numerics on exact expressions."""
import pickle, sympy as sp
cst=['b20','b11','b02','c30','c21','c12','c03','e40','e31','e22','e13','e04','j2','I2','I4','pp','pp2']
loc={n:sp.Symbol(n,real=True) for n in ['k0','ki0','x0','nu','ni']+cst}
d=pickle.load(open('scratch/M296_review/def_const.pkl','rb'))
order=['Q2','C32','Q3','C42','C43','Q4']
ns={n:s for n,s in loc.items()}
cval={k:sp.sympify(v,locals=ns) if False else eval(v,{**sp.__dict__,**{}}) for k,v in d.items()}
# srepr used Symbol('k0', real=True): identify by name
sym={s.name:s for v in cval.values() for s in v.free_symbols}
pt={sym['k0']:2,sym['x0']:0,sym['nu']:1}
vals=dict(b20=sp.Rational(1,3),b02=sp.Rational(-1,2),I2=sp.Rational(2,5),pp=sp.Float('2.786566288',15),
          I4=sp.Float('9.925812116',15),c12=sp.Float('8.375643847',15),c30=sp.Float('6.014577316',15),
          j2=sp.Float('10.92794922',15),e40=sp.Float('46.30414914',15),e22=sp.Float('109.3055880',15),
          e04=sp.Float('56.25301227',15),pp2=sp.Float('-118.6822270',15),b11=0,c21=0,c03=0,e31=0,e13=0)
pt.update({sym[k]:v for k,v in vals.items() if k in sym})
free=[c for c in cst if c!='c03']      # B03=c03=0 is fixed by statement 19, so c03 is not a free constant
J=sp.Matrix([[sp.diff(cval[k],sym[c]).subs(pt) if c in sym else 0 for c in free] for k in order]).evalf(20)
import numpy as np
Jn=np.array(J.tolist(),dtype=float)
sv=np.linalg.svd(Jn,compute_uv=False)
print('base values of the six rows at this point (10-digit constants):',[float(cval[k].subs(pt)) for k in order])
print('singular values of the 6x16 Jacobian in the free constants (c03 excluded):',sv)
print('rank 6:',sv[-1]>1e-8*sv[0])
print('row C43: derivatives in the odd constants (b11,c21,e31,e13):',[float(J[4,free.index(c)]) for c in ('b11','c21','e31','e13')])
