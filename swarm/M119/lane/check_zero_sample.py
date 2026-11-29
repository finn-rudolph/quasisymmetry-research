"""Prove the unrestricted stage-10 obstruction at (h,g,s)=(0,1,1)."""
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from verify_sheet_zero import singular


def source(rows, q=None):
    variables = set(re.findall(r'a\d+k\d+', ','.join(rows.values()))) - {'a3k1'}
    ordered = sorted(variables, key=lambda x: (-int(x[1:x.index('k')]), int(x.split('k')[1])))
    field = '(0,a3k1)' if q is None else '0'
    code = f"ring r={field},({','.join(ordered)}),lp; short=0; poly h=0; poly g=1; poly s=1; poly iiG=1;\n"
    if q is not None:
        code += f"poly a3k1={q};\n"
    for (k,j), text in rows.items():
        code += f"poly E{k}x{j}={text};\n"
    return code


def row(k,j):
    if j!=8:
        return f'E{k}x{j}'
    return f'(E{k}x8+'+('1' if k==9 else '3/5')+f'*E{k}x7)'


def eliminate(rows):
    pivots = [(7,2,'a4k1'), (7,1,'a5k2'), (8,2,'a5k1'), (7,3,'a6k2'),
              (8,1,'a5k0'), (9,2,'a6k1'), (8,3,'a7k2'), (9,1,'a6k0'),
              (10,2,'a7k1'), (9,7,'a8k2'), (10,1,'a7k0')]
    expected = ["(128*a3k1+4)","(-672*a3k1+120)","(-512*a3k1-16)","-48",
                "(-1920*a3k1-80)","(768*a3k1+24)","320","(960*a3k1+40)",
                "(-7680*a3k1-240)","-160","(-13440*a3k1-560)"]
    code = source(rows)+"ideal K; poly f; ideal polys;\n"
    for k,j,v in pivots:
        code += f"f=reduce(E{k}x{j},K); print(string(leadcoef(f))); print(leadmonom(f)=={v}); "
        code += "K=K+ideal(f/leadcoef(f)); attrib(K,\"isSB\",1);\n"
    for k in (9,10):
        for j in (3,4,5,6,8):
            code += f"polys=polys+ideal(cleardenom(reduce({row(k,j)},K)));\n"
    code += """ring b=0,(a4k0,a4k2,a3k0,a3k1),dp;short=0;ideal E=simplify(imap(r,polys),2);
    int j;for(j=1;j<=size(E);j++){print("EQ "+string(E[j]));}quit;"""
    out = singular(code).splitlines()
    audit = [x for x in out if not x.startswith(('EQ ','//'))]
    assert audit==[item for pivot in expected for item in (pivot,'1')], audit
    return [x[3:] for x in out if x.startswith('EQ ')]


EXCLUDE = [
    ({10,12,17,18,32,35,39,55,66,68,72,77,79,90,91,96,98,102,103,107,115,116,122,124,130,132,133},
     {28,44,50,54,90,100,101}),
    ({0,7,13,16,24,29,30,34,40,53,55,57,65,75,77,89,92,97,98,99,102,115,120,124,126,132,139},
     {29,44,53,58,62,64,100})]


def check_minors(polys, temp):
    variables = ('a4k0','a4k2','a3k0','a3k1')
    monomials = [(a,b,c) for a in range(4) for b in range(11-3*a) for c in range(11-3*a-b)]
    index = {m:j for j,m in enumerate(monomials)}
    rows = []
    for f in polys:
        terms = []
        for term in re.findall(r'[+-]?[^+-]+',f):
            names = dict.fromkeys(variables,0)
            coeff = -1 if term.startswith('-') else 1
            for factor in term.lstrip('+-').split('*'):
                if factor.isdecimal(): coeff *= int(factor)
                else:
                    var,_,power = factor.partition('^')
                    names[var] = int(power or 1)
            terms.append((coeff,*(names[x] for x in variables)))
        degree = max(3*a+b+c for _,a,b,c,q in terms)
        for a,b,c in monomials:
            if 3*a+b+c <= 10-degree:
                rows.append([(index[a+x,b+y,c+z],q,coef) for coef,x,y,z,q in terms])
    assert (len(rows),len(index))==(140,120)
    data = ['226 113']
    bounds = []
    for drop_rows,drop_columns in EXCLUDE:
        cols = [i for i in range(120) if i not in drop_columns]
        positions = {j:i for i,j in enumerate(cols)}
        weights = [4*monomials[j][0]+2*sum(monomials[j][1:]) for j in cols]
        upper = -sum(weights)
        for i,entries in enumerate(rows):
            if i in drop_rows: continue
            block = [(positions[j],q,c) for j,q,c in entries if j in positions]
            upper += max(q+weights[j] for j,q,c in block)
            data.append(str(len(block)))
            data.extend(f"{j} {q} {c}" for j,q,c in block)
        bounds.append(upper)
    assert bounds==[761,801]
    for j, bound in enumerate(bounds):
        data.append(str(bound))
        data.append(' '.join(str(i) for i in range(113*j,113*(j+1))))
    exe = temp/'det'
    subprocess.run(['cc','-O2','-fopenmp','sheet_determinants.c','-lflint','-o',str(exe)],check=True)
    out = subprocess.run([str(exe),'2','bounded'],input='\n'.join(data),text=True,
                         capture_output=True,check=True).stdout.strip()
    assert set(out.splitlines())=={"2 2*Q-3","2 8*Q+1","59 24*Q+1","105 28*Q-5","275 32*Q+1"}
    print(out,flush=True)


def main():
    with TemporaryDirectory(dir='.') as scratch:
        temp=Path(scratch)
        path=temp/'raw'
        code=subprocess.check_output([sys.executable,'alg_jets.py','10','--raw-residuals',str(path)],text=True)
        singular(code)
        rows={(k,j):e for k,l in enumerate(path.read_text().splitlines(),5)
              for j,e in enumerate(l.split(','),1)}
        polys=eliminate(rows)
        assert len(polys)==10
        # Compute the dimension in degree 10 of the quotient modulo U^3.
        code="ring r=(0,a3k1),(a4k0,a4k2,a3k0,U),wp(3,1,1,1);ideal E="+','.join(polys)+";\n"
        code += """E=homog(E,U);int i;
        for(i=1;i<=size(E);i++){E[i]=subst(E[i],U,0)+U*subst(diff(E[i],U),U,0)+U^2*subst(diff(diff(E[i],U),U),U,0)/2;}
        degBound=10;ideal K=std(E+ideal(U^3));print(size(kbase(K,10)));quit;"""
        assert singular(code).strip().splitlines()[-1]=='7'
        check_minors(polys,temp)
        for q in ('3/2','-1/8'):
            s="ring R=0,(a4k0,a4k2,a3k0),dp; poly a3k1="+q+"; ideal E="+','.join(polys)+";print(std(E)[1]==1);quit;"
            assert singular(s).strip()=='1'
        for q in ('-1/24','5/28','-1/32'):
            code=source(rows,q)
            eq=[(k,j) for k,j in rows if k>=7 and (k,j)!=(10,7)]
            # Retain E97 independently. The last row E108+(3/5)E107 cancels a new mode.
            code+='list ev='+','.join(row(k,j) if k==10 and j==8 else f'E{k}x{j}' for k,j in eq)+';\n'
            code+='''ideal K; int i,changed;poly f;
            while(1){changed=0;for(i=1;i<=size(ev);i++){f=reduce(ev[i],K);
                if(deg(lead(f))==1){K=K+ideal(f/leadcoef(f));attrib(K,"isSB",1);changed++;}}
                if(changed==0){break;}}
            for(i=1;i<=size(ev);i++){f=reduce(ev[i],K);if(f!=0){print("EQ "+string(cleardenom(f)));}}
            quit;'''
            fs=[l[3:] for l in singular(code).splitlines() if l.startswith('EQ ')]
            vs=sorted(set(re.findall(r'a\d+k\d+',','.join(fs))))
            s='ring R=0,('+','.join(vs)+'),dp;ideal E='+','.join(fs)+';print(slimgb(E)[1]==1);quit;'
            assert singular(s).strip()=='1'
        print('All five exceptional cases have the rational unit ideal.')


if __name__=='__main__':
    main()
