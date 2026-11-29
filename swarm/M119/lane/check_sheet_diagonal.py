"""Check all nonzero h on the axis-sheet line g=h using two integer determinants."""
import re
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from check_sheet_generic import remainders, singular

# Each 122-row minor uses all rows except the following 13.
OMITTED_ROWS = [
    {17, 62, 73, 75, 79, 84, 100, 105, 108, 112, 128, 132, 134},
    {3, 6, 14, 19, 25, 47, 53, 64, 67, 71, 99, 106, 124},
]


def degree_basis(degree):
    return [(i, j, k, degree-3*i-2*j-k)
            for i in range(degree//3+1)
            for j in range((degree-3*i)//2+1)
            for k in range(degree-3*i-2*j+1)]


def terms(polynomial):
    names = ["a4k1", "a3k0", "a3k1", "h"]
    values = []
    for token in re.findall(r"[+-]?[^+-]+", polynomial.strip()):
        coeff = -1 if token.startswith("-") else 1
        exponent = [0, 0, 0, 0]
        for factor in token.lstrip("+-").split("*"):
            if factor.isdecimal():
                coeff *= int(factor)
            else:
                name, _, power = factor.partition("^")
                exponent[names.index(name)] = int(power or 1)
        i, j, k, power = exponent
        values.append((coeff, i, j, k, power + 2*i + j + 2*k))
    shift = min(power for *_, power in values)
    assert all((power-shift) % 2 == 0 for *_, power in values)
    return [(coeff, i, j, k, (power-shift)//2) for coeff,i,j,k,power in values]


def matrix(equations):
    program = (
        "ring R=(0,h),(a4k1,a3k0,a3k1),dp; short=0; number g=h; ideal E="
        + equations
        + "; int i; intvec powers=5,7,6,5,8,7,9;"
          "number scalar; list scalars;"
          "for(i=1;i<=size(E);i++){"
          " scalar=h^powers[i]*leadcoef(E[i])/leadcoef(cleardenom(E[i]));"
          " scalars[i]=scalar;"
          " E[i]=cleardenom(E[i]); }"
          "ring S=0,(a4k1,a3k0,a3k1,h),dp; short=0; ideal F=imap(R,E); "
          "list scalars=imap(R,scalars); for(int j=1;j<=7;j++){ if(deg(scalars[j])!=0){ print(\"ERROR: unexpected nonconstant content\"); }}"
          "print(F); quit;"
    )
    polys = [terms(item) for item in singular(program).strip().split(",")]
    basis = degree_basis(13)
    basis.remove((0,0,13,0))
    index = {monomial: number for number,monomial in enumerate(basis)}
    rows = []
    for poly in polys:
        degree = max(3*i+2*j+k for _,i,j,k,_ in poly)
        for multiplier in degree_basis(13-degree):
            entries = []
            for coeff,i,j,k,power in poly:
                monomial = (i,j,k,degree-3*i-2*j-k)
                column = tuple(a+b for a,b in zip(multiplier, monomial))
                if column in index:
                    entries.append(f"{index[column]} {power} {coeff}")
            rows.append(str(len(entries)) + "\n" + "\n".join(entries))
    assert len(basis) == 122 and len(rows) == 135
    return f"{len(rows)} {len(basis)}\n" + "\n".join(rows) + "\n"


def verify(equations):
    rows = matrix(equations)
    masks = "".join(" ".join(str(i) for i in range(135) if i not in omitted) + "\n"
                    for omitted in OMITTED_ROWS)
    with TemporaryDirectory(dir=".") as scratch:
        executable = Path(scratch) / "sheet_determinants"
        subprocess.run(["cc", "-O2", "sheet_determinants.c", "-lflint", "-o",
                        str(executable)], check=True)
        out = subprocess.run([str(executable), "2"], input=rows + masks,
                             capture_output=True, text=True, check=True)
        assert out.stdout.strip() == "149 Q"


if __name__ == "__main__":
    verify(remainders())
    print("The two diagonal-pencil minors have primitive gcd t^149.")
