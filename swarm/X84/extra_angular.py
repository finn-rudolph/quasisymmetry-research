"""Additional angular equations from the raw combinations whose terms of weight four cancel.
Coefficients in the moving position d are required individually.
"""
from functools import lru_cache
import sympy as s
from angular_system import angular,reduce_dim, w,a,l,f,j,o,K,c,d,V,P,A,L,F,e,k
from conic_weight import Stationary,solve
from conic_limits import symbols

@lru_cache(None)
def extra(engine,order):
    ch=Stationary(engine,order);r=ch.r;g=r.g
    z,res=solve(ch,['H30','W30','H31','H32','H33','H41','H42','H43','H44'])
    fs={'sum':res['H41']+res['H42'],'43':res['H41']+3*res['H43'],'44':res['H42']+2*res['H44'],
        'H31':res['H31'],'H32':res['H32'],'H33':res['H33']}
    out={}
    for key,val in fs.items():
        for h in range(5):assert not r.hom(val,h),(key,h,r.hom(val,h))
        h=next((h for h in range(5,order+1) if r.hom(val,h)),None)
        if h is None:continue
        p=symbols(ch,r.hom(val,h).subs({'T':0}))
        v=s.factor(p.subs({P:w,A:a/c,L:l,F:V*f,e:j/(c**2*V),k:K/c}).subs(s.Symbol('lFG'),
                                                                                   ((4-o)*K/c-o*s.Symbol('omG'))/2))
        v=s.expand(v)
        for power,coef in s.collect(v,d,evaluate=False).items():
            coef=s.factor(coef)
            if coef:
                out[key+str(power)]=coef
                print(key,'weight',h,'d power',power,'other symbols',sorted(map(str,coef.free_symbols-{c,V,w,a,l,f,j,o,K})),flush=True)
    return out

def main(engine):
    fs=extra(engine,5)
    for title,sub in [('F=A survivor',{a:1,l:0,j:0,f:-12,w:0}),
                      ('F=L axial',{a:0,l:1,j:0,w:0}),('F=L affine',{a:0,l:1,j:0,w:(1-f)/16})]:
        print(title,[(k,s.factor(v.subs(sub))) for k,v in fs.items()],flush=True)
    print('complete')
if __name__=='__main__':
    import sys
    main(sys.argv[1])
