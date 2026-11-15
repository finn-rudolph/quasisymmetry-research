import flint
from flint import arb,ctx
ctx.dps=80
x=arb(2).sqrt()
print('flint',flint.__version__,'ctx',ctx)
print('sqrt2',x,'lower',x.lower(),'upper',x.upper())
print('methods',[v for v in dir(x) if any(t in v for t in ('bound','lower','upper','exact','man_exp','str','contains','mid','rad'))])
for nm in ('lower','upper','man_exp','str','mid_rad_10exp','contains'):
    print(nm,getattr(arb,nm,None).__doc__ if hasattr(arb,nm) else None)
print('bound types',type(x.lower()),type(x.upper()))
print('bounds manexp',x.lower().man_exp(),x.upper().man_exp())
from flint import arb_poly
print('poly products',[v for v in dir(arb_poly) if any(t in v for t in ('mul','trunc'))])
print('BOOLEAN zero, radius1, smallradius:',[bool(v) for v in (arb(0),arb(0,1),arb('0 +/- 1e-100'))])
print('EXACT ZERO comparisons:',[v==0 for v in (arb(0),arb(0,1),arb('0 +/- 1e-100'),arb(1))])
