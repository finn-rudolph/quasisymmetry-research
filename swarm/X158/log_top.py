"""Inspect the scaled rows at logarithmic curvature poles."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X151'))
from pole7 import build,group
def main():
    a,F=build(True)
    g=a.g
    for name,f in F.items():
        print(name,len(f))
        for c in [0,1]:
            layers=group(a,f,k=1,ki=-1,**{f'T{i}':c for i in range(10)})
            print('spin',c, sorted(((w,len(h)) for w,h in layers.items()),reverse=True)[:5])
            for w in sorted(layers,reverse=True):
                if w<5:break
                h=layers[w]
                print('weight',w,len(h))
                if len(h)<=45: print(h)
                b=divmod(h,g['x']**2+g['nu']**2)[1]
                print('reduced by x^2+n^2',len(b), b if len(b)<45 else '-')
if __name__=='__main__':main()
