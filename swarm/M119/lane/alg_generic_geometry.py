"""Emit the projective component, tangent-space and length checks for exact generic layers."""
import sys
from alg_components import top_forms
forms=top_forms(sys.argv[1],4)
assert len(forms)==10
ring='ring r=(0,h,g,s),(A,B,C,D,E,t,U),dp; number iiG=1/g;number iiH=1/h;number iiS=1/s;number iiE=1/(2*h+s);'
print(ring)
for i,f in enumerate(forms):
    terms=[]
    for m,c in f.items():
        if m[-1]>=2:continue
        coefficient='('+''.join(c).lstrip('+')+')'
        terms.append(coefficient+'*'+'*'.join(f'{v}^{j}' for v,j in zip('ABCDEt',m)))
    print(f'poly f{i}='+'+'.join(terms)+';')
print('ideal I='+','.join('f'+str(i) for i in range(len(forms)))+';ideal S=subst(I,t,0);ideal J;')
print('poly d4=2*(1-U^2)/(3*h);poly b4=4*(1-3*U^2+2*U^3)/(h^2);poly a4=(8*h^2*b4-54*h^2*d4^2)/(3*h^3);')
subs=[('I',('U','0','3','1','0')),('II',('0','0','3*U','U','1')),
      ('III',('0','0','24*U/7','U','1')),('IV',('a4','b4','6*d4','d4','1'))]
for label,root in [('V','4*h/(2*h-g)'),('VI','2*h/s')]:
    z=f'({root})'
    subs.append((label,(f'((2/3)*{z}^4-{z}^3)/h^3',f'{z}^2/h^2',f'{z}^2/h',f'({z}^2-{z})/(3*h)','1')))
for label,coords in subs:
    v='S'
    for n,a in zip('ABCDE',coords):v=f'subst({v},{n},{a})'
    print(f'J={v}; "component {label} residual count";size(simplify(J,2));')
# Dehomogenize E=1 and take the matrix on the five local coordinates A,B,C,D,t.
print('I=subst(I,E,1);matrix M=jacob(I);M=subst(subst(subst(subst(subst(M,A,0),B,0),C,-4/s),D,-4/(3*s)),t,0); "moving-point rank";rank(M);quit;')
