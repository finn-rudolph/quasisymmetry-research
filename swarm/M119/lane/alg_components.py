"""Collect localized Laurent coefficients by jet monomial and homogenizing degree."""
from pathlib import Path
import re
vs=['a4k0','a4k1','a4k2','a3k0','a3k1']
w=(4,3,2,2,1)
def top_forms(path, layers=1):
 forms=[]
 for line in Path(path).read_text().strip().splitlines():
  for raw in line.split(','):
   groups={}
   for t in re.findall('[+-]?[^+-]+',raw):
    cf=[];ex=[0]*5
    for v in t.lstrip('+-').split('*'):
     name,*power=v.split('^')
     if name in vs:ex[vs.index(name)]=int(power[0]) if power else 1
     else:cf.append(v)
    deg=sum(x*y for x,y in zip(w,ex))
    groups.setdefault(deg,{}).setdefault(tuple(ex),[]).append(('-' if t.startswith('-') else '+')+('*'.join(cf) if cf else '1'))
   qq={ex + ((max(groups)-d,) if layers>1 else ()):coeff for d,part in groups.items() if d>max(groups)-layers for ex,coeff in part.items()}
   forms.append(qq)
 return forms
