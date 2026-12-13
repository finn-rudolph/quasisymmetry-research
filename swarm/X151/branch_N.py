from top_inf import load
from jet import group
def info(r,F):
    for tag,p in F.items():
        if tag in ("Q","C","M","H"):continue
        weight={f'{z}{j}':j-1 for z in ('P','T') for j in range(9)}
        w=group(r,p,**weight)
        print(tag,[(j,len(y)) for j,y in w.items()],flush=True)
        for d,y in w.items():
            if d<1:continue
            print(d,len(y),str(y)[:830],flush=True)
            h=y.subs({f"P{j}":0 for j in range(9) if j!=1})
            h=group(r,h,**{f"T{j}":1 for j in range(9)})
            if 1 in h:print("linear T",h[1],flush=True)
def main():info(*load(3))
if __name__=='__main__':main()
