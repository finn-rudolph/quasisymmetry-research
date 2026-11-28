"""Coefficient recurrence from PROOF.md. Generate a calculation in Singular."""

from itertools import product


def indices(degree, parity):
    """Monomials ordered by increasing z exponent, then increasing y exponent."""
    for k in range(degree + 1):
        for j in range((parity - k) % 2, degree - k + 1, 2):
            yield degree - j - k, j, k


def shift(index, direction, step):
    moved = list(index)
    moved[direction] += step
    return tuple(moved)


def derivative(poly, direction):
    return {shift(i, direction, -1): f"{i[direction]}*{coef}"
            for i, coef in poly.items() if i[direction]}


def add_product(terms, left, right, sign=""):
    for (i, a), (j, b) in product(left.items(), right.items()):
        index = tuple(x + y for x, y in zip(i, j))
        terms.setdefault(index, []).append(f"{sign}({a})*({b})")


def poly_sum(terms):
    return "+".join(terms) or "0"


def x_component_parameter(n, j):
    return f"c{n}" if j == 1 else f"w{n}y{j}"


def recurrence(nmax=8, *, sub=None, units=(), order="cvda",
               shifted=False, rewrite=False, cutoff=None):
    """Return Singular source. I and ES contain necessary equations.

    sub fixes branch values. Each name in units is assumed nonzero.
    cutoff selects residual equations supported on the smaller lex variables.
    """
    sub = sub or {}
    names = []
    for n in range(nmax, 1, -1):
        names.extend(x_component_parameter(n, j)
                     for j in reversed(range(3, n + 1, 2)))
        for letter in order:
            i = n - 1 if shifted and letter == 'v' else n
            if i >= 2:
                names.append(f"{letter}{i}")
    if shifted:
        names.insert(0, f"v{nmax}")
    names.extend(["g", "s", "h"])
    names.extend("inv" + name for name in units)

    def param(name):
        if shifted and name.startswith("d") and int(name[1:]) >= 3:
            v = "v" + str(int(name[1:]) - 1)
            return f"({sub.get(name,name)}-({sub.get('h','h')})*({sub.get(v,v)}))"
        return str(sub.get(name, name))

    inverse_eqs = ",".join(f"{x}*inv{x}-1" for x in units) or "0"
    lines = [f"ring R=0,({','.join(names)}),lp;", "option(redSB);",
             f"ideal unitsIdeal={inverse_eqs}; ideal I=unitsIdeal; ideal ES=0;",
             'attrib(I,"isSB",1); poly rr;', 'proc rel(poly p) {',
             'p=reduce(p,I);']
    if rewrite:
        lines.append('if(size(ES)>0){ ideal D=I+ES; attrib(D,"isSB",1); p=reduce(p,D); }')
    lines.append('if(p==0){ return(); }')
    if units:
        lines.extend(['poly lm=leadmonom(p); poly orig=lm; poly mscale=1;'])
        for x in units:
            for a, b in ((x, "inv" + x), ("inv" + x, x)):
                lines.append(f"while((lm/{a})*{a}==lm){{lm=lm/{a}; mscale=mscale*{b};}}")
        lines.append('if(deg(lm)==1 && lm!=orig){p=reduce(p*mscale,I);}')
    lines.extend(['if(deg(leadmonom(p))==1){',
                  'I[size(I)+1]=p/leadcoef(p); attrib(I,"isSB",1);',
                  '}else{ ES[size(ES)+1]=p; }', '}'])

    def table(label, expressions):
        result = {}
        for index, expr in expressions.items():
            name = label + "j" + "j".join(map(str, index))
            lines.append(f"poly {name}={expr};")
            result[index] = name
        return result

    def collapse(label, terms):
        return table(label, {i: poly_sum(vals) for i, vals in terms.items()})

    B, U = [None], [None]
    for n in range(1, nmax + 1):
        cterms = {}
        hterms = [{} for _ in range(3)]
        for r in range(1, n):
            for j in range(3):
                add_product(cterms, U[r][j], B[n-r][j])
                for l in range(3):
                    add_product(hterms[j], U[r][l], derivative(B[n-r][j], l))
                    add_product(hterms[j], B[r][l], derivative(U[n-r][j], l), "-")
        C = collapse(f"C{n}", cterms)
        H = [collapse(f"H{n}m{j}", ts) for j, ts in enumerate(hterms)]
        D = table(f"D{n}", {
            i: f"-(({H[2].get(i,0)})+{i[2]+1}*({C.get(shift(i,2,1),0)}))/2"
            for i in indices(n-1, 1)})
        for i in indices(n-3, 1):
            lap = poly_sum(f"{(i[l]+1)*(i[l]+2)}*{D[shift(i,l,2)]}" for l in range(3))
            if n == 4 and i == (0, 0, 1):
                lines.append(f"poly lowZ={lap};")
            lines.append(f"rel({lap});")

        chi = {}
        for index in indices(n+1, 1):
            i, j, k = index
            if k >= 2:
                expr = f"{D[shift(index,2,-2)]}/{k*(k-1)}"
            elif j >= 2:
                low = shift(index, 1, -2)
                other = chi[shift(low, 0, 2)]
                expr = f"-({(i+2)*(i+1)}*{other}+({D[low]}))/{j*(j-1)}"
            elif k == 0:
                expr = param("h" if n == 1 else f"a{n}")
            else:
                expr = "1" if n == 1 else f"-({param(f'd{n}')})-({C.get((n,0,0),0)})"
            chi.update(table(f"P{n+1}", {index: expr}))

        bn = [table(f"B{n}m{j}", derivative(chi, j)) for j in range(3)]
        B.append(bn)
        un = [{}, {}, table(f"U{n}m2", {
            i: f"-{bn[2][i]}-({C.get(i,0)})" for i in indices(n, 0)})]
        for l in range(2):
            for index in indices(n, 1-l):
                i, j, k = index
                if k:
                    rhs = H[l].get(shift(index, 2, -1))
                    expr = bn[l][index] + (f"+({rhs})/{k}" if rhs else "")
                elif l == 0:
                    expr = param("h" if n == 1 else x_component_parameter(n, j))
                elif j == 0:
                    expr = f"2*({param('s')})-({param('h')})" if n == 1 else param(f"v{n}")
                else:
                    expr = f"-({i+1}*{un[0][i+1,j-1,0]}+{un[2][i,j-1,1]})/{j}"
                un[l].update(table(f"U{n}m{l}", {index: expr}))
        U.append(un)

        if n == 3:
            F = [None]
            for m in range(1, 4):
                terms = {i: [f"2*{val}"] for i, val in B[m][2].items()}
                for r in range(1, m):
                    for j in range(3):
                        add_product(terms, B[r][j], B[m-r][j])
                F.append(collapse(f"F{m}", terms))
            terms = {}
            for r in range(1, 3):
                for j in range(3):
                    add_product(terms, B[r][j], derivative(F[3-r], j))
            g1 = poly_sum([F[3][1,1,1]] + terms[1,1,0])
            lines.extend([f"poly baseG={g1};", f"rel(baseG-({param('g')}));"])

    if cutoff:
        lines.extend(['int ix; int changed=1;',
                      'while(changed){changed=0; ES=simplify(reduce(ES,I),2);',
                      'for(ix=1;ix<=size(ES);ix++){rr=reduce(ES[ix],I);',
                      'if(deg(leadmonom(rr))==1){I[size(I)+1]=rr/leadcoef(rr);',
                      'attrib(I,"isSB",1);changed=1;}}}',
                      'ideal E;',
                      f'for(ix=1;ix<=size(ES);ix++){{if(leadmonom(ES[ix])<{cutoff})'
                      '{E[size(E)+1]=ES[ix];}}'])
    return "\n".join(lines) + "\n"
