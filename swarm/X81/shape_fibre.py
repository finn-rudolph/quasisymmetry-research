"""Exclude the remaining algebraic shapes by rank on their univariate g fibres."""
from flint import nmod_poly
from sympy import primerange

def has_empty_fibres(shape, projected, g, original=()):
    """shape and projected are integral Q-mpolys in ell,g (plus dummy variables)."""
    if shape.degrees()[0]>120:return False
    facs=shape.factor()[1]
    print('shape factor degrees',[(int(q.degrees()[0]),mult) for q,mult in facs],flush=True)
    for q,_ in facs:
        # The physical root ell is positive, so a one-signed polynomial suffices.
        coeff=[c for e,c in q.terms()]
        if all(c>0 for c in coeff) or all(c<0 for c in coeff):
            print('excluded by sign',q.degrees()[0],flush=True)
            continue
        rows=[]
        for f in projected:
            f=f%q
            if f:
                low=min(e[1] for e in f.monoms())
                rows.append(f/(g**low))
        eliminated=False
        for p in primerange(40009,40400):
            def residue(c):return (int(c.p)*pow(int(c.q),-1,p))%p
            try:
                poly=nmod_poly([0],p)
                for e,c in q.terms():poly[e[0]]=residue(c)
                if poly.degree()!=q.degrees()[0]:continue
                for r,_ in poly.roots():
                    ell=int(r);common=None;attains=False
                    for f in rows:
                        gg=nmod_poly([0],p)
                        for e,c in f.terms():
                            gg[e[1]]=gg[e[1]]+residue(c)*pow(ell,e[0],p)
                        attains|=gg.degree()==f.degrees()[1]
                        if gg:common=gg if common is None else common.gcd(gg)
                    if attains and common is not None and common.degree()==0:
                        print('g-fibre full at factor degree',q.degrees()[0],'p',p,'ell',ell,flush=True)
                        eliminated=True;break
            except ValueError:continue
            if eliminated:break
        if not eliminated:
            if not original:return False
            from qslib import singular
            def source(f):return str(f).replace('ell','a')
            code='ring r=(0,a),(g,x),dp;\nminpoly='+source(q/q.leading_coefficient())+';\n'
            code+='ideal I='+','.join(source(f%q) for f in original)+';\nideal G=std(I);\n'
            code+=singular.emit('guard','reduce((g*x*(x-1))^16,G)')
            result=singular.run(code,timeout=55,max_rss_gb=0.9)
            print('exact number-field basis',q.degrees()[0],result.summary(),flush=True)
            if not result.ok or result.values.get('guard')!='0':return False
            print('zero guard remainder over the number field',flush=True)
    return True
