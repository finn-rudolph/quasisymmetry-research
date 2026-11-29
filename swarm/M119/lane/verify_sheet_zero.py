"""Check the stage-nine axis-sheet obstruction for h=0, all nonzero g.

Run in the repository directory with Python 3, Singular and a C compiler with
FLINT 3. Everything, including temporary files, stays in the current directory.
"""
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def singular(source):
    text = subprocess.run(["Singular", "-q"], input=source, text=True,
                          capture_output=True, check=True).stdout
    if any(line.lstrip().startswith("?") for line in text.splitlines()):
        raise RuntimeError(text)
    return text


# For each degree, solve every equation having a new variable as its linear
# leading monomial. The lexicographic variable order is that of alg_jets.py.
SOLVE = """
proc advance(list E)
{
    poly f; int k,n;
    while(1)
    {
        n=0;
        for(k=1;k<=size(E);k++)
        {
            f=reduce(E[k],K);
            if(deg(lead(f))==1)
            {
                print("PIV "+string(leadcoef(f)));
                K=K+ideal(f/leadcoef(f)); attrib(K,"isSB",1); n++;
            }
        }
        if(n==0){break;}
    }
    for(k=1;k<=size(E);k++){f=reduce(E[k],K); if(f!=0){print("EQ "+string(f));}}
}
"""

# The 45-row minors use the basis indices in the order built below.
MINORS = """
53 44 55 5 45 51 35 7 23 20 1 36 39 12 0 38 14 52 47 41 33 29 42 11 3 17 15 10 21 27 28 4 43 46 9 34 50 6 40 18 8 49 13 37 22
25 55 22 9 2 5 38 45 23 39 53 54 18 10 3 11 19 15 34 49 50 26 43 33 21 12 29 35 32 46 37 40 20 42 14 17 47 0 27 44 1 52 6 13 24
15 29 9 21 4 6 53 26 22 24 8 35 40 18 41 30 46 7 20 31 51 45 43 12 39 14 11 0 48 1 33 17 36 28 34 50 32 25 27 49 37 2 44 13 38
17 46 10 3 20 32 24 22 26 7 19 13 6 28 11 36 55 52 47 31 1 18 5 2 21 44 51 39 42 29 27 33 48 9 25 45 41 53 43 12 14 35 16 49 0
"""




def transformed(numerator):
    # A=g*a3k0, S=g², Q=a3k1. Remove a common g power before factoring out parity.
    terms = []
    for term in re.findall(r"[+-]?[^+-]+", numerator):
        coefficient = -1 if term.startswith("-") else 1
        exponents = dict(g=0, a3k0=0, a3k1=0)
        for factor in term.lstrip("+-").split("*"):
            if factor.isdecimal():
                coefficient *= int(factor)
            else:
                variable, _, power = factor.partition("^")
                exponents[variable] = int(power or 1)
        i, q = exponents["a3k0"], exponents["a3k1"]
        terms.append((coefficient, i, exponents["g"]-i, q))
    shift = min(j for c, i, j, q in terms)
    assert all((j-shift) % 2 == 0 for c, i, j, q in terms)
    return [(c, i, (j-shift)//2, q) for c, i, j, q in terms]


def verify():
    with TemporaryDirectory(dir=".") as scratch:
        temp = Path(scratch)
        raw_path = temp/"raw"
        args = ["alg_jets.py", "9", "--axis-sheet", "--gb", "--manual", "--h", "0",
                "--g", "g", "--s", "(-g/4)", "--save-remainders", str(raw_path)]
        source = subprocess.check_output([sys.executable, *args], text=True)
        log = singular(source)
        expected = {"(g)*a4k2","(-2*g)*a5k2","12*a6k2","-80*a7k2","40*a8k2"}
        first_pivots = {line for line in log.splitlines()
                        if re.fullmatch(r"(?:\([^)]+\)|[-0-9/]+)\*a[0-9]+k[0-9]+", line)}
        assert first_pivots == expected
        raw = raw_path.read_text().splitlines()
        assert len(raw)==3
        variables = sorted(set(re.findall(r"a\d+k\d+", ",".join(raw))),
                           key=lambda v: (-int(v[1:v.index("k")]), int(v.split("k")[1])))
        high = ",".join(v for v in variables if v not in ("a3k0","a3k1"))
        data = f"ring R=(0,g,a3k0,a3k1),({high}),lp; short=0; ideal K=0;\n"+SOLVE
        for i,line in enumerate(raw):
            data += f"list E{i}={line}; advance(E{i});\n"
        log = singular(data+"quit;").splitlines()
        pivots = [line[4:] for line in log if line.startswith("PIV ")]
        assert pivots == ["(288*a3k1+12)/(g)", "(128*a3k1+4)/(g)", "(-32*a3k1-2)",
                          "(-1920*a3k1-80)/(g)", "(-32*a3k1-2)/5", "(960*a3k1+40)/(g)",
                          "(32*a3k1+2)"]
        equations = [transformed(line[3:].split("/")[0].strip("()"))
                     for line in log if line.startswith("EQ ")]
        assert len(equations)==7

        monomials = [(a,degree-a) for degree in range(9) for a in range(degree+1)]
        index = {m:i for i,m in enumerate(monomials)}
        rows, texts = [], []
        for equation in equations:
            texts.append("+".join(f"{c}*A^{i}*S^{j}*Q^{k}" for c,i,j,k in equation))
            degree = max(i+j for c,i,j,k in equation)
            for a,b in monomials:
                if a+b <= 8-degree:
                    rows.append([(index[i+a,j+b],k,c) for c,i,j,k in equation])
        assert (len(rows),len(monomials))==(56,45)
        data = "56 45\n"
        for row in rows:
            data += str(len(row))+"\n"+"".join(f"{i} {j} {c}\n" for i,j,c in row)
        exe = temp/"det"
        subprocess.run(["cc","-O2","sheet_determinants.c","-lflint","-o",str(exe)],check=True)
        out = subprocess.run([str(exe)],input=data+MINORS,text=True,
                             capture_output=True,check=True).stdout
        assert set(out.splitlines())=={"29 Q","1 14*Q^2-21*Q+5","23 8*Q+1",
                                       "30 24*Q+1","34 16*Q+1","61 32*Q+1"}
        print(out.strip())

        # The three nonpivot root conditions retain all reductions made above.
        cases = ["Q","8*Q+1","14*Q^2-21*Q+5"]
        script = "ring z=0,(A,S,Q,t),dp;ideal I="+",".join(texts)+";\n"
        for i,case in enumerate(cases):
            script += f"ideal B{i}=std(I+ideal(S*t-1,{case})); print(B{i}[1]==1);\n"
        assert singular(script+"quit;").strip().splitlines()==["1"]*3

        # At a vanishing pivot, start from the equations before that division.
        names = ",".join(variables)
        script = f"ring r=(0,g),({names}),dp; ideal X="+",".join(raw)+";\n"
        script += "for(int k=1;k<=size(X);k++){X[k]=g^30*X[k];}\n"
        script += f"ring s=0,({names},g,t),dp;ideal Y=imap(r,X);\n"
        script += "for(k=1;k<=size(Y);k++){while(reduce(Y[k],std(ideal(g)))==0){Y[k]=Y[k]/g;}}\n"
        for i,d in enumerate((16,24,32)):
            script += f"ideal C{i}=std(subst(Y,a3k1,-1/{d})+ideal(g*t-1)); print(C{i}[1]==1);\n"
        assert singular(script+"quit;").strip().splitlines()==["1"]*3
        print("All six exceptional conditions excluded over the rationals.")


if __name__=="__main__":
    verify()
