"""Generate a Singular computation of homogeneous Taylor compatibility conditions."""
import sys

def script(order=7, fixed=None, prime=0):
    fixed = fixed or {}
    names = ["b","g","a"]  # b=Bz'(0), g=W(0)/4, a=-2*s0
    for k in range(2, order):
        names.extend([f"b{k}",f"r{k}",f"i{k}"])
        names.extend(f"t{k}j{j}" for j in range(1,k+1,2))
    active = [v for v in names if v not in fixed]
    print(f"ring R={prime},({','.join(['x','y','z']+active)}),dp;")
    for v in names:
        if v in fixed:
            print(f"poly {v}={fixed[v]};")
    print("""
proc primitive(poly f,poly v)
{
  matrix parts=coeffs(f,v);
  poly result;
  for(int j=1;j<=nrows(parts);j++){result=result+parts[j,1]*v^j/j;}
  return(result);
}
proc lap(poly f)
{return(diff(diff(f,x),x)+diff(diff(f,y),y)+diff(diff(f,z),z));}
proc line(poly f)
{return(subst(subst(f,y,0),z,0));}
proc chiPlane(poly force, poly initial)
{
  poly last=initial-primitive(primitive(force,z),z);
  poly result=last;
  while(deg(last,x)>=2)
  {
    last=-primitive(primitive(diff(diff(last,x),x),z),z);
    result=result+last;
  }
  return(result);
}
proc jetStage(int k)
{
  poly Q,A,Ex,Ez;
  int i,j;
  for(i=1;i<k;i++)
  {
    j=k-i;
    Q=Q+Ux[i]*Bx[j]+Uy[i]*By[j]+Uz[i]*Bz[j];
    A=A-(diff(Uy[i],x)+diff(Ux[i],y))*Bx[j]/2-diff(Uy[i],y)*By[j]
        -(diff(Uy[i],z)+diff(Uz[i],y))*Bz[j]/2;
    Ex=Ex-2*diff(Ux[i],x)*Bx[j]-(diff(Ux[i],y)+diff(Uy[i],x))*By[j]
         -(diff(Ux[i],z)+diff(Uz[i],x))*Bz[j];
    Ez=Ez-(diff(Ux[i],z)+diff(Uz[i],x))*Bx[j]-(diff(Uz[i],y)+diff(Uy[i],z))*By[j]
         -2*diff(Uz[i],z)*Bz[j];
  }
  poly P=-diff(Q,y)-A;
  return(list(Q,A,Ex,Ez,P));
}
proc checkeq(poly f,int d)
{
  list eqs;
  matrix Cy=coeffs(f,y);
  matrix Cz;
  int j,l;
  poly c;
  for(j=1;j<=nrows(Cy);j++)
  {
    Cz=coeffs(Cy[j,1],z);
    for(l=1;l<=nrows(Cz);l++)
    {
      c=subst(Cz[l,1],x,1);
      if(c!=0){eqs[size(eqs)+1]=c;}
    }
  }
  return(eqs);
}
list Ux,Uy,Uz,Bx,By,Bz;
poly c=b+g;
Ux[1]=y+c*z; Uy[1]=-x; Uz[1]=(a-c)*x;
Bx[1]=y+b*z; By[1]=x; Bz[1]=b*x;
list extra,eqs,vs;
int k,j,l,changed,ind,vi,count;
poly va,pivot,repl,f,ux0,uz0,Q,A,Ex,Ez,P,CH,rema;
list stage;
intvec weights=1,0,0;
""".replace("while(deg(last,x)>=2)","while(diff(diff(last,x),x)!=0)"))
    print("vs=list("+",".join(reversed(active))+");")
    for k in range(2,order+1):
        print(f"""
k={k};
stage=jetStage(k);
eqs=checkeq(lap(stage[5]),k-3);
extra=extra+eqs;
"Stage "+string(k)+" got "+string(size(eqs))+" nonzero equations";
count=0;
changed=1;
while(changed)
{{
  changed=0;
  for(j=1;j<=size(extra) && !changed;j++)
  {{
    f=extra[j];
    for(l=1;l<=size(vs) && !changed;l++)
    {{
      va=vs[l];
      pivot=diff(f,va);
      if(deg(pivot)==0 && pivot!=0)
      {{
        repl=va-f/pivot;
        // Can use this substitution in every preceding term.
        "solve "+string(va)+" ("+string(size(repl))+" terms)";
        for(ind=1;ind<k;ind++) {{
          Bx[ind]=subst(Bx[ind],va,repl); By[ind]=subst(By[ind],va,repl);
          Bz[ind]=subst(Bz[ind],va,repl); Ux[ind]=subst(Ux[ind],va,repl);
          Uy[ind]=subst(Uy[ind],va,repl); Uz[ind]=subst(Uz[ind],va,repl);
        }}
        for(ind=1;ind<=size(extra);ind++) {{extra[ind]=subst(extra[ind],va,repl);}}
        extra=delete(extra,j);
        vs=delete(vs,l);
        count++;
        changed=1;
      }}
    }}
  }}
}}
"unresolved "+string(size(extra));
for(j=1;j<=size(extra);j++)
{{
  if(size(extra[j])<=35){{ print(extra[j]); }}else{{"  ("+string(size(extra[j]))+" terms)";}}
}}
""")
        if k==order: break
        print(f"""
if(count){{stage=jetStage(k);}}
Q=stage[1]; A=stage[2]; Ex=stage[3]; Ez=stage[4]; P=stage[5];
CH=primitive(primitive(P,y),y)
    +chiPlane(subst(P,y,0),b{k}*x^k*z)
    +y*chiPlane(subst(diff(P,y),y,0),-r{k}*x^k-line(Q));
Bx[k]=diff(CH,x); By[k]=diff(CH,y); Bz[k]=diff(CH,z);
Uy[k]=-By[k]-Q;
ux0={'+'.join(f't{k}j{j}*x^{k-j}*z^{j}' for j in range(1,k+1,2))};
uz0=i{k}*x^k-primitive(subst(A,y,0)+diff(ux0,x),z);
Ux[k]=ux0+primitive(Ex-diff(Uy[k],x),y);
Uz[k]=uz0+primitive(Ez-diff(Uy[k],z),y);
""")
    print("quit;")

if __name__ == "__main__":
    opts=dict(a.split('=',1) for a in sys.argv[2:])
    script(int(sys.argv[1]),opts, int(opts.pop('prime',0)))
