from c43_drop import *
def hom(r,f,d,k):
    return group(r,cut(r,f,d),k=1,ki=-1).get(k,r.zero)
def columns(r,f,name,d,k,jets):
    h=hom(r,f,d,k)
    print(name,d,k,len(h),flush=True)
    for nm in jets.split():
        y=h.derivative(r.idx[nm])
        if y:print(nm,y if len(y)<22 else len(y),flush=True)
    if len(h)<18:print("all",h,flush=True)
def read_10():
    r,rows,F=cached()
    f=top_div(r,rows['C43'],F['Q'],13,11)
    return r,F,f
def main():
    r,F,f=read_10()
    for name,d,k in [('C',5,2),('C',5,0),('M',5,2),('M',5,0),('Q',4,2),('Q',4,0)]:
        columns(r,F[name],name,d,k,'P3 P2 T2 T3')
    for k in (4,2):
        columns(r,f,'C43',10,k,'P5 P4 P3 T5 T4 T3')
if __name__=='__main__':main()
