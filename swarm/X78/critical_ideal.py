"""Classify the tD limiting system over the generic c,d plane at zero curvature reciprocal."""
from critical_speed import face,ROWS
from qslib import singular

def initial(n,extra=None):
    _,rows=extra[n] if extra and n in extra else face(n)
    out=[]
    for (_,xx,bb,mon),co in rows:
        assert not xx and not bb
        factors=[str(co)]
        for v,e in mon:
            if v=="I":
                factors[0]=str(co*(-1)**(e//2))
                continue
            assert v.startswith("Q")
            b="d" if v.startswith("Qb") else "c"
            i=int(v.lstrip("Qb"))
            factors.append((b+(str(i) if i else ''))+"^"+str(e))
        out.append("*".join(factors))
    return "+".join(out).replace("+-","-")

def main():
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--sample',action='store_true')
    ap.add_argument('--six',action='store_true')
    ap.add_argument('--order',type=int,default=2)
    a=ap.parse_args()
    extra={}
    if a.six:
        from critical_level6 import six
        extra=six()
    # State c,d and c1,d1,c2: C3 prescribes d2, then trace determines c3.
    # Use Laurent units C,D for 1/c,1/d. Sympy evaluates only the vector field;
    # Singular differentiates before generic-position specialization.
    body='ring R='+str(a.prime)+',(c,d,C,D,c1,d1,c2),dp;\n'
    body+='ideal units=c*C-1,d*D-1; ideal ug=std(units);\n'
    body+='poly d2=(c1+d1-8*d*c2-16*c1*d1)*C/8;\n'
    body+='poly c3=0;\n'
    body+='proc dtime(poly f){return(reduce(diff(f,c)*c1+diff(f,d)*d1-diff(f,C)*C^2*c1-diff(f,D)*D^2*d1+diff(f,c1)*c2+diff(f,d1)*d2+diff(f,c2)*c3,ug));}\n'
    body+='poly d3=dtime(d2);\n'
    body+='c3=reduce(-('+initial('L4_W11')+')*D/32,ug);\nd3=dtime(d2);\n'
    for j in range(4,9 if a.six else 7):
        for v in ('c','d'):
            body+=f'poly {v}{j}=dtime({v}{j-1});\n'
    body+='ideal I;\n'
    for name in (*ROWS,*extra):
        body+='poly r'+name+'=reduce('+initial(name,extra)+',ug);\n'
        if name in ('C3','L4_W11'):
            body+=singular.emit(name,'r'+name+'==0')+'\n'
        else:
            body+='I=I,r'+name+';\n'
    for j in range(a.order):
        body+='ideal N'+str(j)+'; int n'+str(j)+'; for(n'+str(j)+'=1;n'+str(j)+'<=size(I);n'+str(j)+'++){N'+str(j)+'=N'+str(j)+',dtime(I[n'+str(j)+']);}; I=I,N'+str(j)+';\n'
    body+='ring B='+(str(a.prime) if a.sample else '('+str(a.prime)+',c,d)')+',(c1,d1,c2),dp;\n'
    body+='map phi=R,'+('3,5,1/3,1/5' if a.sample else 'c,d,1/c,1/d')+',c1,d1,c2;\n'
    body+='ideal J=phi(I); option(redSB); ideal G=std(J);\n'
    body+=singular.emit("dim","dim(G)")+'\n'+singular.emit("size","size(G)")+'\n'
    # Each component is a graph or a hyperbola over the generic position field.
    body+='ideal A1=d1,c1-8*d*c2; ideal A2=8*d*c1+8*c*d1-c-d,64*d^2*c2-(c+d-8*c*d1)*(1-8*d1); ideal A3=c1,c2; ideal A4=c2,16*c1*d1-c1-d1;\n'
    body+='ideal roots=A1*A2*A3*A4; ideal ideals[1];\n'.replace(' ideal ideals[1];','')
    for j in range(1,5):
        body+=singular.emit('inside'+str(j),'size(reduce(J,std(A'+str(j)+')))')+'\n'
    body+='int j; int N=0; int q; for(j=1;j<=size(roots);j++){for(q=1;q<=16;q++){if(reduce(roots[j]^q,G)==0){break;}};if(q>N){N=q;}}\n'
    body+=singular.emit('max_power','N')+'\n'
    res=singular.run(body,timeout=90,max_rss_gb=2)
    print(res.summary(),flush=True)
    if not res.ok:print(res.error_lines[:3],flush=True);raise SystemExit(3)
    print(res.values,flush=True)
    assert int(res.values['max_power'])<=16 and res.values['C3']==res.values['L4_W11']=='1'
    assert all(res.values['inside'+str(j)]=='0' for j in range(1,5))
if __name__=='__main__':main()
