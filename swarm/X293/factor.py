"""Divide the two long first-variation equations by the three scalar identities."""
exec(open("swarm/X293/linear.py").read().split("t,Y,Z,")[0])
j,t,d,Y,h,dy,da,ds,du,dv,r,dw,eps=sp.symbols('j t d Y h dy da ds du dv r dw eps')
g=dict(a=-1+eps*da,b=j*(-1-2*t),s=j*(-1+t)+eps*ds,u=eps*du,v=eps*dv,y=Y+eps*dy,w=-32*t**2+eps*dw,d=d,h=h)
Z,H,P,M,S=da-r,4*da-3*r,du+j*dv,du-j*dv,-j*ds
for name in ['spin','pressure']:
 f=sp.expand(sp.diff(form(name),eps).subs(eps,0))
 if name=='spin':
    f=-j*f+16*S-16*((4*t+14)*H-36*Z)
    f-=((128-16*Y)*t**2+(36*Y-80)*t+24*Y-40)*P+((16*Y-128)*t**2+(68*Y-336)*t+40*Y-72)*M
 else:
    f-=((640*t**2+640*t-224)*H+(-1536*t**2-1536*t-72)*Z+(-256*t+64)*S-12*dw)
    f-=(256*t**3+(32*Y+768)*t**2+(120*Y-528)*t+28-126*Y)*P+(-256*t**3+32*Y*t**2+(1488-8*Y)*t+204-154*Y)*M
 q,rem=sp.reduced(sp.expand(f),[j**2+1,d*Y+12,d*dy-12*r],j,d,Y,dy,r,t,da,du,dv,ds,h,dw)
 print(name)
 for a in q: print(sp.collect(sp.factor(a),[du,dv,da,ds]))
 print('residual',rem)
