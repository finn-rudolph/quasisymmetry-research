"""Exact checks for PROOF.md. Run with Python 3 and Singular on PATH."""

import itertools
import os
import re
import subprocess
import sys
from collections import defaultdict
from fractions import Fraction

sys.dont_write_bytecode = True
from jet_equations import recurrence


def singular(source):
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
    result = subprocess.run(["Singular", "-q"], input=source+"\nquit;\n", text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            env=env, check=True)
    if "?" in result.stdout:
        raise RuntimeError(result.stdout[:2500])
    return result.stdout.strip().splitlines()


def expect_zero(source):
    output = singular(source)
    if output != ["0"]:
        raise AssertionError(str(output)[:1500])


def low_order():
    source = recurrence(4)
    gformula = "-2*c2+8*(h-s)*d2+4*a2-16*s^2*h+20*s*h^2-4*h^3-4*h"
    obstruction = ("8*h*c2-32*d2^2+(32*h^2-96*s*h-4)*d2"
                   "-64*s^2*h^2+48*s*h^3-8*s*h-2*s*g")
    expect_zero(source+f"print(size(baseG-({gformula}))"
                       f"+size(lowZ+2*s*(baseG-g)-({obstruction})));")


def repeated_root():
    # h=0 and 16*s*g=1. Equation (3) fixes d2 at the double root.
    source = recurrence(sub={"h":0, "d2":"-1/16", "g":"invs/16"},
                        units=["s"], shifted=True, order="acvd", rewrite=True, cutoff="c4")
    eqs = singular(source+"for(ix=1;ix<=size(E);ix++){print(E[ix]);}")
    assert len(eqs) == 5
    small = "ring r=0,(v2,c2,s,invs),dp; ideal K="+",".join(eqs+["s*invs-1"])+";"
    expect_zero(small+"print(reduce(1,slimgb(K)));")


def zero_strain_branches():
    # h=s=0, negative root of the stage-five constraint
    source = recurrence(sub={"h":0, "s":0, "d2":"-1/8"},
                        units=["g"], order="cdva", cutoff="v3")
    expect_zero(source+"print(reduce(1,std(E+unitsIdeal)));")

    # h=s=d2=0. A necessary polynomial with a strictly positive factor.
    source = recurrence(sub={"h":0, "s":0, "d2":0},
                        units=["g"], order="cdva", cutoff="v3")
    coeff = [12113533971,3415486800807,138198043643760,
             -284621823707648,1181821871160320,5930762943995904]
    assert coeff[3]**2 < 4*coeff[2]*coeff[4]
    positive = "+".join(f"({c})*g^{2*i}" for i,c in enumerate(coeff))
    expect_zero(source+f"print(reduce((4*a2-g)*({positive}),std(E+unitsIdeal)));")

    source = recurrence(sub={"h":0, "s":0, "d2":0, "a2":"g/4"},
                        units=["g"], order="cdva")
    expect_zero(source+"print(size(reduce(c2,I))+size(reduce(v2,I))"
                       "+size(reduce(d3,I))+size(reduce(v3,I)));")

    # h nonzero, s=d2=0. The stage-five identities fix c2 and a2.
    branch = {"s":0, "d2":0, "c2":0, "a2":"h^3+h+g/4"}
    source = recurrence(sub=branch, units=["h","g","v2"], order="cvda", cutoff="d4")
    expect_zero(source+"print(reduce(1,std(E+unitsIdeal)));")
    source = recurrence(6, sub=dict(branch,v2=0), units=["h","g"], order="cvda")
    expect_zero(source+"print(size(reduce(d3,I))+size(reduce(v3,I)));")


def parse_terms(line, names):
    """Read Singular's expanded polynomial in the six indicated variables."""
    result = defaultdict(Fraction)
    for term in re.findall(r"[+-]?[^+-]+", line):
        coef = -1 if term.startswith("-") else 1
        exponent = dict.fromkeys(names, 0)
        for factor in term.lstrip("+-").split("*"):
            if factor[0].isdigit():
                coef *= Fraction(factor)
            else:
                var, _, power = factor.partition("^")
                deg = int(power or 1)
                if var.startswith("inv"):
                    var, deg = var[3:], -deg
                exponent[var] += deg
        result[tuple(exponent.values())] += coef
    return {k:v for k,v in result.items() if v}


def projection_inputs(part):
    if part == 1:
        source = recurrence(shifted=True, units=["h","s","g"], order="acvd", cutoff="c4")
        variable = "v2"
    else:
        source = recurrence(shifted=True, sub={"s":0}, units=["h","g","d2"],
                            order="cvad", rewrite=True, cutoff="v3")
        variable = "a3"
    output = singular(source+"for(ix=1;ix<=size(E);ix++){print(E[ix]);}")
    assert len(output) == 5
    names = (variable, "d3", "d2", "h", "s", "g")
    polynomials = []
    for line in output:
        p = parse_terms(line, names)
        min_x = min(index[2] for index in p)
        assert part == 2 or min_x == 0
        polynomials.append({(v,y,x-min_x,h,s,g):q for (v,y,x,h,s,g),q in p.items()})
    return polynomials


def d3_bound(p, q):
    """Degree bound in Y for the Sylvester determinant eliminating V."""
    def row_degrees(poly):
        row = {}
        for v,y,*_ in poly:
            row[v] = max(row.get(v,-1), y)
        return row
    a,b = row_degrees(p),row_degrees(q)
    rows = [{i+k:w for k,w in row.items()}
            for row,count in [(a,max(b)),(b,max(a))] for i in range(count)]
    return max(sum(row[j] for row,j in zip(rows,cols))
               for cols in itertools.permutations(range(len(rows)))
               if all(j in row for row,j in zip(rows,cols)))


def monomial(coef, names, powers):
    return "*".join([str(coef)] +
                    [f"{v}^{e}" for v,e in zip(names,powers) if e])


def modular_projection(part, polys):
    prime = 32003
    assert all(prime % k for k in range(2, 180))
    hsg = (2,1,3) if part == 1 else (1,0,2)
    lines = [f"ring r={prime},(v,y,x),lp;",
             "intvec wy=leadexp(y); intvec wv=leadexp(v); intvec wx=leadexp(x);",
             "ideal E; ideal Q; poly f; poly t; poly divisor=0; int errors=0;"]
    for i,p in enumerate(polys,1):
        values = defaultdict(int)
        for (v,y,x,*param),c in p.items():
            val = c.numerator * pow(c.denominator, -1, prime)
            for z,n in zip(hsg,param):
                val = val * pow(z,n,prime) % prime
            values[v,y,x] += val
        expr = "+".join(monomial(c%prime, "vyx", idx)
                        for idx,c in values.items() if c % prime)
        lines.extend([f"E[{i}]={expr};",
                      f"if(deg(E[{i}],wv)!={max(k[0] for k in p)}){{errors++;}}"])
    degrees_v = [3,3,2,2,1] if part == 1 else [1,2,2,1,1]
    degrees_y = [12,8,6,8,6,4,7,6,4,4] if part == 1 else [5,5,7,3,5,5,3,4,4,3]
    assert [max(key[0] for key in p) for p in polys] == degrees_v
    k = 0
    for i,p in enumerate(polys):
        for j,q in enumerate(polys[:i]):
            k += 1
            bound = d3_bound(q,p)
            assert bound == degrees_y[k-1]
            lines.extend([f"Q[{k}]=resultant(E[{j+1}],E[{i+1}],v);",
                          f"if(deg(Q[{k}],wy)!={bound}){{errors++;}}"])
    pair = (10,9) if part == 1 else (10,7)
    degree = 48 if part == 1 else 29
    for i in range(1, k+1):
        for j in range(1,i):
            lines.append(f"f=resultant(Q[{j}],Q[{i}],y);")
            if (i,j) == pair:
                lines.append(f"if(deg(f,wx)!={degree}){{errors++;}}")
                if part == 2:
                    lines.append("t=f/x^5; if(t*x^5!=f || subst(t,x,0)==0){errors++;} f=t;")
            lines.append("divisor=gcd(divisor,f);")
    lines.append("if(deg(divisor)!=0){errors++;} print(errors);")
    expect_zero("\n".join(lines))


def endpoint(part, polys, at_zero=False):
    """Truncated Sylvester determinant for the distinguished S in the proof."""
    ids = (2,3,4) if part == 1 else (0,3,4)
    limit = (8 if part == 1 else 4) if not at_zero else 5
    lines = ["ring r=0,(u,h,s,g),dp;", f"ideal trunc=u^{limit};",
             'attrib(trunc,"isSB",1); proc red(poly p){return(reduce(p,trunc));}']

    def save(name, expr):
        lines.append(f"poly {name}=red({expr});")
        return name

    # pol[v,y] is a polynomial in u and the parameters. Common Laurent
    # monomials in the parameters can be removed from the whole polynomial.
    coeff = []
    for l,index in enumerate(ids):
        p = polys[index]
        top = max(4*v+3*y+x for v,y,x,*_ in p)
        assert top == ((9,9,6) if part == 1 else (8,8,6))[l]
        mins = [min(idx[i] for idx in p) for i in range(3,6)]
        sums = defaultdict(list)
        for (v,y,x,*param),c in p.items():
            u = x if at_zero else top-4*v-3*y-x
            if u < limit:
                powers = [u] + [z-m for z,m in zip(param,mins)]
                sums[v,y].append(monomial(c,"uhsg", powers))
        coeff.append({k:save(f"c{l}v{k[0]}y{k[1]}", "+".join(ts)) for k,ts in sums.items()})

    # First resultants against b*V+c. The input has V-degree 2 or 1.
    bc = coeff[-1]
    ypolys = []
    for l,p in enumerate(coeff[:2]):
        sums = defaultdict(list)
        for (v,y),entry in p.items():
            deg = 2 if part == 1 else 1
            factors = [[(j,t) for (i,j),t in bc.items() if i==index]
                       for index in ([0]*v+[1]*(deg-v))]
            for terms in itertools.product(*factors):
                idx = y+sum(j for j,_ in terms)
                sign = "-" if v%2 else ""
                sums[idx].append(sign+"*".join([entry]+[t for _,t in terms]))
        ypolys.append({i:save(f"p{l}y{i}", "+".join(ts)) for i,ts in sums.items()})

    # Determinant by row expansion, storing a minor for each column subset.
    deg = 4 if part == 1 else 3
    minors = {0:"1"}
    for row in range(2*deg):
        sums = defaultdict(list)
        for mask,minr in minors.items():
            for j,entry in ypolys[row//deg].items():
                col = j+row%deg
                if mask & (1<<col):
                    continue
                sign = "-" if (mask>>col).bit_count()%2 else ""
                sums[mask | (1<<col)].append(sign+minr+"*"+entry)
        minors = {m:save(f"minor{m}", "+".join(ts)) for m,ts in sums.items()}
    lines.append(f"print(size({minors[(1<<(2*deg))-1]}));")
    expect_zero("\n".join(lines))


def main():
    low_order()
    print("Stage-five identities verified.", flush=True)
    repeated_root()
    print("The double-root case of part (i) verified.", flush=True)
    zero_strain_branches()
    print("The h=0 and d2=0 branches of part (ii) verified.", flush=True)
    for part in (1,2):
        polys = projection_inputs(part)
        endpoint(part, polys)
        if part == 2:
            endpoint(part, polys, at_zero=True)
        modular_projection(part, polys)
        print(f"Generic obstruction for part {part} verified.", flush=True)


if __name__ == "__main__":
    main()
