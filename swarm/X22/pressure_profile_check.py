import sympy as S
h,s,sigma=S.symbols('h s sigma', real=True)
for r in range(4,11):
 f1=-sigma*s**(r+1)/(r+1)
 f2=2*sigma*h*s**(r+1)/(r+1)+2*r*sigma*s**(r+2)/((r+1)*(r+2))
 A=-sigma/(r+1); B=-4*r*sigma/((r+1)*(r+2)); C=(-3*r*sigma+2*sigma/(r+1))/((r+2)*(r+3))
 f3=A*h*h*s**(r+1)+B*h*s**(r+2)+C*s**(r+3)
 lap=lambda f:S.diff(f,h,2)+S.diff(f,s,2)
 d3=lambda f:S.diff(f,h,3)-S.diff(f,h,s,2)
 assert S.expand(lap(f1)+r*sigma*s**(r-1))==0
 assert S.expand(lap(f2)-2*r*sigma*(h+s)*s**(r-1))==0
 assert S.expand(lap(f3)+r*sigma*(h*h+4*h*s+3*s*s)*s**(r-1))==0
 tau_r=2*sigma*s**r; tau_r1=-4*sigma*s**(r+1)
 assert S.expand(d3(f2)+S.diff(tau_r,s))==0
 residual=S.expand(d3(f3)-2*S.diff(f2,h,2)+2*S.diff(f2,h,s)-2*h*S.diff(f1,h,2)-2*s*S.diff(f1,h,s)-4*S.diff(f1,h)+S.diff(tau_r1,s)+h*S.diff(tau_r,s))
 assert S.expand(residual-4*r*sigma*h*s**(r-1))==0
 assert S.expand(lap(residual)-4*r*(r-1)*(r-2)*sigma*h*s**(r-3))==0
 print('r',r,'GS and compatibility exact; uncancellable residual coefficient',4*r*(r-1)*(r-2))
