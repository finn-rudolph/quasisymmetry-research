#!/usr/bin/env python3
"""Exact checks for PROOF.md. Run with Python 3 and Singular on PATH."""
from contextlib import contextmanager
import argparse
import itertools
import math
import os
import tempfile
from pathlib import Path
import re
import subprocess
from fractions import Fraction


def singular(program):
    result = subprocess.run(["Singular", "-q"], input=program + '\nquit;\n',
                            text=True, capture_output=True, check=True)
    output = result.stdout + result.stderr
    if '?' in output or 'AX-CHECK-FAILED' in output or 'AX-DONE' not in output:
        errors = [line for line in output.splitlines() if '?' in line or 'AX-CHECK-FAILED' in line]
        raise RuntimeError('\n'.join(errors[:8]) if errors else output[-3000:])
    return output.splitlines()


# Spatially homogeneous polynomials are stored in lists indexed by degree.
JET_PROCS = r"""
proc prim(poly f, poly v)
{
    matrix c=coeffs(f,v);
    poly h;
    for(int j=1;j<=nrows(c);j++){h=h+c[j,1]*v^j/j;}
    return(h);
}
proc lap(poly f){return(diff(diff(f,x),x)+diff(diff(f,y),y)+diff(diff(f,z),z));}
proc lineval(poly f){return(subst(subst(f,y,0),z,0));}
proc plane(poly f, poly initial)
{
    poly term=initial-prim(prim(f,z),z);
    poly result=term;
    while(diff(diff(term,x),x)!=0){
        term=-prim(prim(diff(diff(term,x),x),z),z);
        result=result+term;
    }
    return(result);
}
proc stage(int k)
{
    poly Q,A,Ex,Ez;
    int i,j;
    for(i=1;i<k;i++){
        j=k-i;
        Q=Q+Ux[i]*Bx[j]+Uy[i]*By[j]+Uz[i]*Bz[j];
        A=A-(diff(Uy[i],x)+diff(Ux[i],y))*Bx[j]/2-diff(Uy[i],y)*By[j]
            -(diff(Uy[i],z)+diff(Uz[i],y))*Bz[j]/2;
        Ex=Ex-2*diff(Ux[i],x)*Bx[j]-(diff(Ux[i],y)+diff(Uy[i],x))*By[j]
             -(diff(Ux[i],z)+diff(Uz[i],x))*Bz[j];
        Ez=Ez-(diff(Ux[i],z)+diff(Uz[i],x))*Bx[j]-(diff(Uz[i],y)+diff(Uy[i],z))*By[j]
             -2*diff(Uz[i],z)*Bz[j];
    }
    Q=jet(Q,bound,wt); A=jet(A,bound-1,wt);
    Ex=jet(Ex,bound-2,wt); Ez=jet(Ez,bound-2,wt);
    return(list(Q,A,Ex,Ez,-diff(Q,y)-A));
}
proc coefficient(poly f, int j, int l)
{
    matrix cy=coeffs(f,y);
    if(nrows(cy)<=j){return(0);}
    matrix cz=coeffs(cy[j+1,1],z);
    if(nrows(cz)<=l){return(0);}
    return(subst(cz[l+1,1],x,1));
}
"""


def equations(m, fixed):
    """Return the coefficients selected in the proof, grouped by level."""
    last = 2*m
    variables = ["b", "g", "a"]
    for k in range(2, last):
        variables.extend([f"b{k}", f"r{k}", f"i{k}"])
        variables.extend(f"t{k}j{l}" for l in range(1, k+1, 2))
    names = ["x", "y", "z"] + [v for v in variables if v not in fixed]
    lines = [f"ring R=0,({','.join(names)}),dp;",
             "option(noredefine);",
             "intvec wt=2,1,2; wt[nvars(R)]=0;",
             f"int bound={2*m+2};"]
    lines.extend(f"poly {v}={fixed[v]};" for v in variables if v in fixed)
    lines.extend([JET_PROCS, """
list Bx,By,Bz,Ux,Uy,Uz,st;
poly c=b+g;
Bx[1]=y+b*z; By[1]=x; Bz[1]=b*x;
Ux[1]=y+c*z; Uy[1]=-x; Uz[1]=(a-c)*x;
poly ec,v,pivot,repl,Q,A,Ex,Ez,P,chi,ux0,uz0,compat;
"""])
    labels = []
    for k in range(2, last+1):
        lines.append(f"st=stage({k});")
        if 4 <= k <= m+1:
            # The z^l equation at y=0 determines the z^(l+2) datum.
            lines.append("compat=lap(st[5]);")
            for l in range(1,k-2,2):
                lines.extend([f"v=t{k-1}j{l+2}; ec=coefficient(compat,0,{l});",
                              "pivot=diff(ec,v);",
                              'if(deg(pivot)!=0 || pivot==0){ERROR("AX-CHECK-FAILED plane pivot");}',
                              "repl=v-ec/pivot;",
                              f"Ux[{k-1}]=subst(Ux[{k-1}],v,repl);",
                              f"Uz[{k-1}]=subst(Uz[{k-1}],v,repl);",
                              "compat=subst(compat,v,repl);"])
            lines.append(f"st=stage({k});")
        lines.append("compat=lap(st[5]);")
        for j in range(1, k-2):
            group = k-2-(j-1)//2
            if group > m:
                continue
            for l in range((j+1)%2, k-2-j, 2):
                name = f"f{k}y{j}z{l}"
                labels.append((group,k,j,l,name))
                lines.append(f"poly {name}=coefficient(compat,{j},{l});")
        if k == last:
            continue
        ux0 = '+'.join(f"t{k}j{l}*x^{k-l}*z^{l}" for l in range(1,k+1,2))
        lines.append(f"""
Q=st[1]; A=st[2]; Ex=st[3]; Ez=st[4]; P=st[5];
chi=prim(prim(P,y),y)+plane(subst(P,y,0),b{k}*x^{k}*z)
    +y*plane(subst(diff(P,y),y,0),-r{k}*x^{k}-lineval(Q));
chi=jet(chi,bound+1,wt);
Bx[{k}]=diff(chi,x); By[{k}]=diff(chi,y); Bz[{k}]=diff(chi,z);
Uy[{k}]=jet(-By[{k}]-Q,bound,wt);
ux0={ux0};
uz0=i{k}*x^{k}-prim(subst(A,y,0)+diff(ux0,x),z);
Ux[{k}]=jet(ux0+prim(Ex-diff(Uy[{k}],x),y),bound-1,wt);
Uz[{k}]=jet(uz0+prim(Ez-diff(Uy[{k}],z),y),bound-1,wt);
""")
    for group,k,j,l,name in sorted(labels):
        lines.append(f'print("EQ {group} "+string({name}));')
    lines.append('print("AX-DONE");')
    answer = {i: [] for i in range(2,m+1)}
    for line in singular('\n'.join(lines)):
        if line.startswith('EQ '):
            _, group, expr = line.split(' ',2)
            answer[int(group)].append(expr)
    if sum(map(len, answer.values())) != len(labels):
        raise RuntimeError("Missing equations")
    if [len(answer[i]) for i in answer] != [1, 2, 5, 8, 13][:m-1]:
        raise RuntimeError("Unexpected compatibility equation count")
    return answer


# All divisions in trim and eliminateLinear use known nonzero quantities.
ELIM_PROCS = r"""
proc trim(poly f)
{
    if(f==0){return(f);}
    poly d=gcd(f,units);
    while(deg(d)>0){f=f/d;d=gcd(f,units);}
    return(f/leadcoef(f));
}
proc plug(poly f,poly v,poly n,poly d)
{
    matrix cc=coeffs(f,v);
    poly h;
    for(int i=1;i<=nrows(cc);i++){h=h+cc[i,1]*n^(i-1)*d^(nrows(cc)-i);}
    return(trim(h));
}
proc eliminateLinear(ideal J,poly v)
{
    int i,pos,best;
    poly f,p;
    for(i=1;i<=ncols(J);i++){
        f=J[i];p=diff(f,v);
        if(p!=0 && diff(p,v)==0 && deg(trim(p))==0){
            if(pos==0 || size(f)<best){pos=i;best=size(f);}
        }
    }
    if(pos==0){ERROR("AX-CHECK-FAILED missing pivot "+string(v));}
    f=J[pos];p=diff(f,v);
    poly n=p*v-f;
    ideal K;
    for(i=1;i<=ncols(J);i++){
        if(J[i]!=0 && i!=pos){K[ncols(K)+1]=plug(J[i],v,n,p);}
    }
    return(simplify(K,2));
}
"""


def reduced_equations(groups, case):
    raw = list(itertools.chain.from_iterable(groups.values()))
    variables = sorted(set(re.findall(r'\b[a-z]\w*', ' '.join(raw))) | {'q','a','b','g'})
    code = [f"ring R=0,({','.join(variables)}),dp;", "option(noredefine);"]
    if case == "cubic":
        for lev in (3,4,5):
            code.append(f"ideal e{lev}="+','.join(groups[lev])+";")
        code.append(r"""
poly v1=4*b*g;
poly v2=192*b^3+176*b^2*g-34*b*g^2+g;
poly v3=-96*b^2*g-102*b*g^2+3*g;
if(e3[1]!=(96*b^2+96*b*g-12)*r3+6*g*i3+(16*b-2*g)*t3j1 ||
   e3[2]!=(-240*b^2-244*b*g+24)*r3-11*g*i3+(-32*b+11*g/3)*t3j1)
   {ERROR("AX-CHECK-FAILED cubic coefficient matrix");}
ideal crosscheck=subst(subst(subst(e3,r3,v1),i3,v2),t3j1,v3);
if(size(simplify(crosscheck,2))!=0){ERROR("AX-CHECK-FAILED null vector");}
ideal I=e4,e5;
I=subst(subst(subst(I,r3,v1*q),i3,v2*q),t3j1,v3*q);
""")
        for k in (4,5):
            for v in (f"r{k}",f"i{k}",f"t{k}j1"):
                code.append(f"I=subst(I,{v},q*{v});")
        code.append("""
for(int j=1;j<=ncols(I);j++){
    if(subst(I[j],q,0)!=0){ERROR("AX-CHECK-FAILED divisibility");}
    I[j]=I[j]/q;
}
if(subst(I[3],b,0)!=-6*g){ERROR("AX-CHECK-FAILED b=0");}
poly units=b*g;
""")
        order = ["r4","t4j1","i4","q","r5","t5j1","i5","b3"]
    elif case == "quadratic":
        code.append("ideal I="+','.join(raw)+";")
        for k in range(3,7):
            for v in (f"r{k}",f"i{k}",f"t{k}j1"):
                code.append(f"I=subst(I,{v},{v}*t2j1);")
        code.append("""
for(int j=1;j<=ncols(I);j++){
    if(subst(I[j],t2j1,0)!=0){ERROR("AX-CHECK-FAILED divisibility");}
    I[j]=I[j]/t2j1;
}
poly units=b*t2j1;
""")
        order = ["i3","t3j1"]
        for k in range(4,7):
            order.extend([f"r{k}",f"t{k}j1",f"i{k}",f"b{k-1}"])
    else:
        raise ValueError(case)
    code.append(ELIM_PROCS)
    code.extend(f'I=eliminateLinear(I,{v});' for v in order)
    code.extend(['for(int k=1;k<=ncols(I);k++){print("POLY "+string(I[k]));}',
                 'print("AX-DONE");'])
    return [s[5:] for s in singular('\n'.join(code)) if s.startswith("POLY ")]


def parse_polynomial(poly, variables):
    terms = {}
    for word in re.findall(r'[+-]?[^+-]+',poly):
        coeff = Fraction(-1 if word.startswith('-') else 1)
        powers = [0]*len(variables)
        for token in word.lstrip('+-').split('*'):
            if token[0].isdigit():
                coeff *= Fraction(token)
            else:
                name,_,power = token.partition('^')
                powers[variables.index(name)] = int(power or '1')
        terms[tuple(powers)] = coeff
    return terms


def scaled(poly, variables, weights):
    """Replace v_j by b^w_j V_j, remove a Laurent monomial, and set p=b^2."""
    terms = parse_polynomial(poly, variables)
    exps = [(e[0]+sum(w*j for w,j in zip(weights,e[1:])),*e[1:]) for e in terms]
    least = min(e[0] for e in exps)
    out = []
    for e,coeff in zip(exps,terms.values()):
        if (e[0]-least)%2:
            raise ValueError("Inconsistent parity")
        powers = ((e[0]-least)//2,*e[1:])
        out.append(str(coeff)+''.join(f'*{v}^{i}' for v,i in zip(['p']+variables[1:],powers) if i))
    return '+'.join(out).replace('+-','-')


def low_order():
    groups = equations(4,{})
    f,g = groups[2][0],groups[3][0]
    if not set(re.findall(r'\b[a-z]\w*',f)) <= {'a','b','g','b2','r2','i2','t2j1'}:
        raise RuntimeError("Unexpected line data in the first compatibility equation")
    variables = sorted(set(re.findall(r'\b[a-z]\w*',f+' '+g)))
    code = (f"ring R=0,({','.join(variables)}),dp; poly f={f}; poly h={g};"
            'if(diff(f,i2)!=2*g || diff(h,i3)!=6*g){ERROR("AX-CHECK-FAILED low pivots");}'
            'if(subst(f,a,0)!=(32*b^2+32*b*g-4)*r2-32*r2^2+2*g*i2+(8*b-g)*t2j1)'
            '{ERROR("AX-CHECK-FAILED degree two relation");} print("AX-DONE");')
    singular(code)
    print("low-order compatibility verified",flush=True)


def cubic():
    groups = equations(5,dict(a=0,r2=0,i2=0,t2j1=0))
    reduced = reduced_equations(groups, "cubic")
    if len(reduced)!=5:
        raise RuntimeError("Cubic equation count")
    polys = [scaled(p,["b","g","b2"],[-1,-1]) for p in reduced]
    singular("ring R=0,(b2,g,p,w),dp; ideal I="+','.join(polys)+
             '; I[ncols(I)+1]=w*p*g-1; option(redSB); ideal G=slimgb(I);'
             'if(G[1]!=1){ERROR("AX-CHECK-FAILED cubic basis");} print("AX-DONE");')
    print("cubic case verified",flush=True)


def quadratic():
    groups = equations(6,dict(a=0,r2=0,i2=0,g="8*b"))
    reduced = reduced_equations(groups,"quadratic")
    if len(reduced)!=14:
        raise RuntimeError("Quadratic equation count")
    polys = [scaled(p,["b","b2","r3","t2j1"],[1,-1,1]) for p in reduced]
    singular("ring R=0,(b2,r3,t2j1,p),dp; option(redSB); ideal I="+','.join(polys)+
             '; ideal G=slimgb(interred(I));'
             'if(reduce(p^2,G)!=0){ERROR("AX-CHECK-FAILED quadratic remainder");} print("AX-DONE");')
    print("quadratic case verified",flush=True)


def choose_multipliers(polys, variables, case):
    # A modular lift is used only to choose monomial multipliers.
    target_names = ['1'] if case=='i' else ['r2','t2j1']
    target_ideal = ','.join(target_names)
    code = (f"ring R=32003,({','.join(variables)}),dp; short=0; "
            f"ideal I={','.join(polys)}; matrix H=lift(I,ideal({target_ideal}));"
            'for(int j=1;j<=nrows(H);j++){print("H "+string(H[j,1]));} print("AX-DONE");')
    multipliers = [parse_polynomial(s[2:],variables) for s in singular(code) if s.startswith('H ')]
    if len(multipliers)!=len(polys):
        raise RuntimeError("Invalid lift size")
    return multipliers


def rational_matrix(polys, variables, case, executable):
    target_names = ['1'] if case=='i' else ['r2','t2j1']
    multipliers = choose_multipliers(polys,variables,case)
    equations = []
    for f in polys:
        coeffs = parse_polynomial(f,variables)
        denominator = math.lcm(*(c.denominator for c in coeffs.values()))
        equations.append({m:int(c*denominator) for m,c in coeffs.items() if c})
    rows = []
    monomials = set()
    for f,h in zip(equations,multipliers):
        for m,coefficient in h.items():
            if not coefficient:
                continue
            row = {tuple(x+y for x,y in zip(m,e)):v for e,v in f.items()}
            rows.append(row)
            monomials.update(row)
    index = {m:i for i,m in enumerate(sorted(monomials))}
    targets = [index[tuple(int(v==t) for v in variables)] for t in target_names]
    data = [f'{len(rows)} {len(index)} {sum(map(len,rows))} {len(targets)}',
            ' '.join(map(str,targets))]
    for i,row in enumerate(rows):
        data.extend(f'{i} {index[m]} {c}' for m,c in row.items())
    subprocess.run([executable],input='\n'.join(data),text=True,check=True)


def elimination_data(case):
    if case=='i':
        order=['b2','b3','t3j1']
        for k in range(4,7):
            order.extend([f'r{k}',f'b{k}',f'i{k}',f't{k}j1'])
        remaining=['i2','t2j1','r2','r3','i3']
    else:
        order=['i2','i3','t3j1']
        for k in range(4,7):
            order.extend([f'r{k}',f't{k}j1',f'i{k}'])
        remaining=['r2','r3','t2j1','b2','b3','b4','b5']
    return order,remaining


def linear_system(raw, variables, units, order):
    code = [f"ring R=0,({','.join(variables)}),dp; short=0; poly units={units};",
            ELIM_PROCS, "ideal I="+','.join(raw)+";"]
    code.extend(f'I=eliminateLinear(I,{v});' for v in order)
    code.extend(['for(int k=1;k<=ncols(I);k++){print("F "+string(I[k]));}',
                 'print("AX-DONE");'])
    return [s[2:] for s in singular('\n'.join(code)) if s.startswith('F ')]


def point_polynomials(case):
    groups = equations(6,dict(b=1,g=1,a=int(case=='i')))
    raw = list(itertools.chain.from_iterable(groups.values()))
    variables = sorted(set(re.findall(r'\b[a-z]\w*',' '.join(raw))))
    order,remaining = elimination_data(case)
    return linear_system(raw,variables,'1',order),remaining


@contextmanager
def rank_executable(source="rank_check.c", options=()):
    directory = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory(dir=directory) as work:
        exe = Path(work)/'rank_check'
        subprocess.run(['cc','-O2','-pipe',*options,str(directory/source),'-lflint','-lgmp','-o',exe],
                       check=True,env={**os.environ,'TMPDIR':work})
        yield exe


def points():
    with rank_executable() as exe:
        for case in ("i","ii-a"):
            polys,remaining=point_polynomials(case)
            rational_matrix(polys,remaining,case,exe)
            print(f'{case} parameter point verified',flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case',nargs='?',choices=['low','cubic','quadratic','points','all'],default='all')
    case = parser.parse_args().case
    if case in ('low','all'): low_order()
    if case in ('cubic','all'): cubic()
    if case in ('quadratic','all'): quadratic()
    if case in ('points','all'): points()
