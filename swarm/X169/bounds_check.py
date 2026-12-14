"""Outward-rounded arithmetic for the scalar comparisons of reverse.md."""
from flint import arb as A,ctx
ctx.prec=160
def row(tag,v):
    print(tag,v.str(12))
def f(*vals):return map(A,vals)
l,A0,B0,C0,D0=f('.63','.34','.43','.57','.606')
w=A('2.97')
assert (A('2.5')-5/w)*A('1.8')+A('.75') > A('1.5')/(w-2)+14*((2-w)*4).exp()
assert 24*A('1.315')<32
for aa,m,h in [(A0,'3.9','1.82'),(B0,'2.55','1.40'),(C0,'.45','.45'),(D0,'.45','.104')]:
    m,h=f(m,h)
    for a in (aa,l):
        row("growth upper at "+a.str(5),(-a+(a*a+(9+m-15*a)*(9+m-15*a)/m).sqrt())/2)
        assert -a+(a*a+(9+m-15*a)*(9+m-15*a)/m).sqrt()<2*h
assert A('12.9').sqrt()/A('14.7')<A('.25')
assert 32*A('.25')/15*(A('.48')*16-A('1.12')*4-6).exp()<1
c=32*A(-6).exp()/15
assert 16*c/(1-c)<A('.09')
assert A('.09')/(18-A('.09'))<A('.01')
w=(15*l-9-l*l/4).sqrt()
a0=((A('14.91')-l/2)/w).atan()
assert a0>A('1.52') and w<A('.593')
for t,v in [('2.4','-.3'),('2.5','-.3'),('3.9','.4'),('4','.4')]:
    z=-l/2+w*(w*A(t)-a0).tan()
    assert z<A(v)
w=(3*B0-1-B0**2/4).sqrt()
a0=((3-B0/2)/w).atan()
assert w<A('.494') and a0>A('1.38')
assert -B0/2+w*(w*A('2.5')-a0).tan()<A('-.17')
assert 9-A('1.37')**2-B0*A('16.37')>0
assert A('1.63')/A('16.37')<A('.10')
assert 1-(16-B0)*A('.089')+48*A('.089')**2<0
assert A0/A('5.66')*(1-A('-2.83').exp())>A('.056')
assert A0/A('4.988')*(1-A('-4.988').exp())>A('.066')
assert 3-A0-12*A('.066')<A('1.87')
for a in (A(0),B0):
    assert 4*A('.1')*A('.1')*(A('2.1')-a)>(A('.2')-a)**2
assert 2/(2-B0)<A('1.28') and 2/(A('2.1')-B0)<A('1.2')
assert A('1.08')*A('1.28')<A('1.39') and A('1.30')+A('1.08')*A('1.2')<A('2.6')
b=A('.045')*A('1.39')/A('2.098')+A('.385')*A('2.60')/A('1.998')*A('-4.995').exp()
row('low past upper',b)
assert b<A('.034')
v=(1-A('4.4')*A('.089'))*(A('4.67')*A('.066')+A('.085'))-A('4.4')*A('.034')
row('low initial lower',v)
assert v>A('.089')
b=A('.045')*A('3.52')/A('2.30')
row('low future 16 upper',b)
# 8+2-.43-4.4-1-1.87 = 2.30
assert b<A('.070')
assert 120*(1+1/A('2.15'))*A('-34.4').exp()<A('.001')
assert (1-A('4.4')*A('.091'))*A('3.05')-A('4.4')*A('.15')>A('1.16')
assert (1-A('6.7')*A('.066'))*A('.83')-A('6.7')*A('.015')>A('.36')
assert ((1-3*A('.99')/18)**2+A('.45')*(A('1.01')/18)**2).sqrt()<A('.85')
assert (A('1.2')/A('.71')).sqrt()+(4/A('.71')).sqrt()<A('3.8')
assert (A('.01')+A('.64')/(8*D0-4)).sqrt()*(10+2*(8*l-4).sqrt())<11
for q,m,p,r,hi in [('3.1','3.8','4','4.86','.18'),('2','11','2','5.8','.25')]:
    q,m,p,r,hi=f(q,m,p,r,hi)
    b=A('.012')*q*m*(A('2.74')/r+A('15.3')/r**2)
    row('high future upper',b)
    assert b<hi and p*m*A('63.94')*(-4*r).exp()<A('.001')
print("scalar checks passed")

