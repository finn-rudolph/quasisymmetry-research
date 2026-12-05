"""Short exact obstruction to a fast spin with bounded x and wD logarithmic."""
from spin_chart import Model,pieces,idx,t,B,x,a,P,U,V,beta,one,zero,wt,layer
from super_faces import polys,NAMES,R
from irregular_jets import G

def coarse():
    pol=polys()
    pol={**pol,'trace':pol['L4_W11']+4*G['y']*pol['C3']}
    for key in ('C3','H30','W30','H40','trace'):
        groups={}
        for e,co in pol[key].terms():
            sj=[int(e[NAMES.index('s' if j==0 else 's'+str(j))]) for j in range(11)]
            yj=[int(e[NAMES.index('y' if j==0 else 'y'+str(j))]) for j in range(11)]
            i=e[0]-sum(yj);k=-sum((j+1)*(n+m) for j,(n,m) in enumerate(zip(sj,yj)))
            groups.setdefault((i,k),{})[e]=co
        if key=='trace':
            # All terms are on or above the lower hull with its unique corner at lambda=2.
            assert {ab for ab in groups if 2*ab[1]+ab[0]==-10}=={(-2,-4),(0,-5)}
            assert all(i>=-2 and k>=-5 and i+2*k>=-10 for i,k in groups)
            lower=R.from_dict(groups[-2,-4])
            assert lower==-40*G['b']*G['t']**2*G['y']**4-52*G['t']*G['x']*G['y']**2*G['y1']
            print('trace lower faces (-2,-4),(0,-5); first forcing checked')
        else:
            i0=min(i for i,k in groups);k0=min(k for i,k in groups)
            assert (i0,k0) in groups
            print(key,'unique joint minimal layer',(i0,k0))

def main():
    coarse()
    m=Model(5)
    hh=m.eval('H30'); ww=m.eval('W30'); upper=m.eval('H40')
    h1=m.E(hh); h2=m.E(h1)
    assert wt(hh)==wt(ww)==wt(upper)==2
    assert layer(ww+3*hh,2)==208*P*P
    assert layer(hh,2).subs({'P':0})==(128*a*a+32*U)/3
    assert layer(upper,2).subs({'P':0})+224*(U+4*a*a)/3==32*a*a/3
    assert wt(h1)==3 and layer(h1,3).subs({'a':0,'P':0,'U':0})==32*V/3
    assert wt(h2)==4 and layer(h2,4).subs({'a':0,'P':0,'U':0,'V':0})==-160*B*beta/3
    print('weighted forms in (a,P,U,V,B) of weights (1,1,2,3,4):')
    print('W30+3 H30 -> 208 P^2; H30|P=0 -> 32(4a^2+U)/3')
    print('H40|P=0,U=-4a^2 -> 32a^2/3')
    print('E H30 on the remaining face -> 32V/3; E^2 H30 -> -160 beta B/3')
    print('complete')
if __name__=='__main__':main()
