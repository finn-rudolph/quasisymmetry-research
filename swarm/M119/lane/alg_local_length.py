"""Singular program for the length of the truncated local ring at the common curve point."""
from alg_components import top_forms
from sys import argv
forms=top_forms(argv[1],4)
field=argv[2] if len(argv)>2 else '0'
print('ring r=('+field+',h,g,s),(A,B,C,D,t),ds; number iiG=1/g;number iiH=1/h;number iiS=1/s;number iiE=1/(2*h+s); short=0;')
for i,qq in enumerate(forms):
 terms=[]
 for ex,c in qq.items():
  m=ex[:4]+ex[-1:]
  if sum(m)>6:continue
  terms.append('('+''.join(c).lstrip('+')+')*'+'*'.join(f'{v}^{k}' for v,k in zip('ABCDt',m)))
 print(f'poly f{i}='+'+'.join(terms)+';')
assert len(forms)==10
print('option(redSB); ideal I9=f0,f1,f2,f3,f4,t^4; ideal K9=std(I9+maxideal(7));')
print('"stage 9 local length";size(kbase(K9)); ideal R=reduce(ideal(f5,f6,f7,f8,f9),K9);')
print('ideal K=std(K9,R); "stage 10 local length"; size(kbase(K));')
print('ideal check=reduce(ideal(f0,f1,f2,f3,f4,f5,f6,f7,f8,f9,t^4)+maxideal(7),K);')
print('"input remainders";size(simplify(check,2));quit;')
