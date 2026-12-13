"""Basis and products for mixed poles."""
from slow_elim import *
from principal import run as runsg,sg
def basis(a,char=65521,tm=50,keys=None,guard=False):
    hs=[h for k,h in a.pol.items() if keys is None or k in keys]
    nv=[k for k in a.names if any(a.der(h,k) for h in hs)]
    fs=[str(h) for h in hs]
    if guard:
        nv=['u']+nv
        fs.append('u*N-1')
    print('input',nv,'sizes',[len(y) for y in hs],flush=True)
    text=sg.ring(char,nv,'dp')+"\n"+"ideal J="+",\n".join(fs)+";\n"
    text+="option(redSB);ideal G=std(J);\n"
    text+=sg.emit("dim","dim(G)")+sg.emit("size","size(G)")+sg.emit("vdim","vdim(G)")+sg.emit("basis","G")
    res=runsg(text,tm)
    for k,v in res.values.items():print(k,v[:720],flush=True)
    return res.values['basis']
def test(j=3,depth=4,char=65521,tm=55):
    a=Elim(*own(j,depth))
    a.easy()
    for keys in [[k for k in a.pol if k[0] in "RQMJ" and (len(k)<=2 or k=="Ric2")],list(a.pol)]:
        g=basis(a,char,tm,keys)
        if g=='1':break
    if g!='1':basis(a,char,tm,guard=True)
if __name__=='__main__':test(*map(int,sys.argv[1:]))
