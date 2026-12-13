from lcomp import *
r=Reduced()
comp=chart(r)
rows=initial(comp,maxstep=1)+h*initial(comp,maxstep=0,powh=1)
for base in [0,-L/2,-L/4]:
    print('base',base)
    pt=[base,0 if base!=-L/4 else -L**2/16]
    for ii,co,R in expansion(rows,pt,[q,z,h],1):
        for k in [h,q,z]:print(k,N(R.diff(k)[2:,:]))
    if base!=-L/4:
        for ii,co,R in expansion(rows.subs(q,0),pt,[z,h],2):
            if ii==2:print('hz',N(R.diff(h).diff(z)[2:,:]))
