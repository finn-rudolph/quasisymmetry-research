"""Mixed AT coefficients on the ordinary intermediate affine pair, extracted from the full exact forms."""
from pathlib import Path
import sympy as s
def main(stem):
    r,c,d,x=s.symbols('r c d x')
    raw=Path(__file__).with_name(stem).read_text()
    assert raw.endswith('complete\n')
    loc={str(v):v for v in (r,c,d,x)}
    mixed={};axes=[]
    for line in raw.splitlines():
        key,sep,t=line.partition(' second ')
        if not sep or key not in ('H41','H42','DW30','DW31','DH41','DH42'):continue
        form=s.sympify(t,locals=loc)
        mix=s.factor(form.diff(x))
        assert not mix.has(x)
        num=s.factor(mix.as_numer_denom()[0])
        pol=s.Poly(num,c,d)
        # The rates r are differential constants. If the coefficients of c,d do not
        # all vanish, these homogeneous forms force d/c constant and d/c=1/r.
        powers={i+j for (i,j),coef in pol.terms()}
        print(key,'position degrees',powers,'other symbols',num.free_symbols-{r,c,d},flush=True)
        assert len(powers)==1 and num.free_symbols<={r,c,d}
        coeff=s.factor(s.gcd_list(pol.coeffs()))
        diagonal=s.factor(num.subs({c:1,d:1/r}))
        print('coeff gcd',coeff,'along d/c=1/r',diagonal,flush=True)
        mixed[key]=coeff;axes.append(diagonal.as_numer_denom()[0])
    print('common rate factor for variable d/c',s.factor(s.gcd_list(list(mixed.values()))),flush=True)
    print('common rate factor for d/c=1/r',s.factor(s.gcd_list(axes)),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
