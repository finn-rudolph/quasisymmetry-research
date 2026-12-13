from strong_poles import signed,sy,coeff,J,fac
from fast_faces import allrows,group
def get():
    r,F=allrows()
    F.pop("J0")
    return signed(r,F)
def show():
    a,F=get()
    weights={f'{z}{j}':j for z in ('R','q') for j in range(9)}
    for key,y in F.items():
        print(key,len(y),flush=True)
        tab=group(a,y,**weights)
        for j,h in tab.items():
            if j>=2:print(j,len(h),h if len(h)<34 else str(h)[:700]+'...',flush=True)
        for k in ('R','q'):
            p=y.subs({f'{k}{i}':0 for i in range(9)})
            tab=group(a,p,**weights)
            print("zero",k,max(tab),len(tab[max(tab)]),tab[max(tab)] if len(tab[max(tab)])<22 else "...",flush=True)
if __name__=='__main__':show()
