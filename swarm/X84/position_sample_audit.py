from position_samples import *
def main():
    model=Model();pp=inputs();p5=[model.row(k) for k in keys]
    orig='ring X=0,(r,i,u,v,z),dp; short=0; ideal J='+','.join(map(str,p5))+';\n'
    orig+='ring R=0,(r,u,v,z),dp; short=0; poly ratio=r; ideal I='+','.join(map(str,pp.values()))+';\n'
    orig+='ring C=0,(u,v,z),dp; short=0; option(redSB); map ee=X,2,-1/3,u,v,z; map e=R,2,u,v,z; ideal A=ee(J);ideal B=e(I); int j; poly p; poly q; for(j=1;j<=size(A);j++){p=A[j];q=B[j]; print("ROW "+string(j)+" "+string(leadcoef(q)*p==leadcoef(p)*q));};\n'
    orig+='ideal a0=std(A);ideal b0=std(B); print("ORIG "+string(a0));print("CLEAR "+string(b0));int n;map ev;for(n=2;n<4;n++){ev=R,n,u,v,z;print("LOOP "+string(ev(ratio))+" "+string(std(ev(I))));};\n'
    out=singular.run(orig,timeout=50,max_rss_gb=2)
    if not out.ok:print(out.error_lines[:3]);raise SystemExit(3)
    for line in out.output.splitlines():
        if line.startswith(('ROW','ORIG','CLEAR','LOOP')):print(line)
    print('complete')
if __name__=='__main__':main()
