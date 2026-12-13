from section import *
def small(deg=5,N=10,wh=2):
    v=Expand()
    v.init(1,0,wh)
    S=dict(m=0,y=0,c=0)
    v.field={j:f.subs(S) for j,f in v.field.items()}
    v.R=v.R.subs(S)
    v.jets(deg,N)
    v.inputs=[f.subs(S) for f in v.inputs]
    v.solve(deg)
    v.summarize(deg)
if __name__=='__main__':
    import sys
    small(*map(int,sys.argv[1:]))
