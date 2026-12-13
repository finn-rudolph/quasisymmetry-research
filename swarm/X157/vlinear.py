from vfast import Log,source
from vrows import sub
from infty_series import Infinity
from zero_norm import coeff
from sympy import factor
class Linear(Log):
    def jets(self,N):return Infinity.jets(self,N)
    def evaluate(self,N,chosen=None):
        f=Infinity.evaluate(self,N,chosen)
        f["Ric"]=f["Ric"].subs(dict(nu=1,ni=1))
        if N==2:f['Ric']+=1
        return f
    def __init__(self,src,case):
        r,F=src
        src=r,{j:sub(r,f,c21=2*r.g['b20']*r.g['b11']) for j,f in F.items()}
        super().__init__(src,case)
