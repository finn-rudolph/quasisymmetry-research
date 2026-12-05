"""Project the two affine radial coefficients to the critical F=0 curve."""
from contextlib import redirect_stdout
from io import StringIO
import sympy as s
from affine_second import normal

def main():
    with redirect_stdout(StringIO()):
        K,red,co,ress=normal('critical')
    r=s.symbols('r')
    U=(r+1)/16;V=(r+1)/(16*r)
    names=K.names()
    sym={n:s.Symbol(n) for n in names}
    sym.update({'ic':1/s.Symbol('c'),'id':1/s.Symbol('d'),'U':U,'V':V})
    def expr(y):
        return s.factor(sum(s.Rational(int(cf.p),int(cf.q))*s.prod(sym[n]**i for n,i in zip(names,e) if i)
                            for e,cf in y.terms()))
    for key in ['H30','H41D','H42D']:
        for var,g in zip(('A2','T'),ress[key]):
            print(key,var,expr(g),flush=True)
    print('non4 T rank factors',s.factor((192*U*V-16*(U+V)+1)*(512*U*V-24*(U+V)+1)),flush=True)
    print('complete',flush=True)
if __name__=='__main__':main()
