"""Verify the generic stage-9 obstruction for the axis-sheet subfamily."""
import re
import subprocess
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile


def singular(program):
    output = subprocess.run(
        ["Singular", "-q"], input=program, text=True, capture_output=True, check=True
    )
    if output.stderr or re.search(r"^\s*\?", output.stdout, re.MULTILINE):
        raise RuntimeError(output.stderr + output.stdout)
    return output.stdout


def remainders():
    with NamedTemporaryFile(dir=".", prefix=".ax-sheet-", mode="w+") as target:
        command = [
            sys.executable, "alg_jets.py", "9", "--h", "h", "--g", "g",
            "--s", "(h-g/4)", "--manual", "--gb", "--axis-sheet",
            "--save-remainders", target.name,
        ]
        singular(subprocess.check_output(command, text=True))
        lines = Path(target.name).read_text().splitlines()
        assert len(lines) == 2
        equations = [poly for line in lines for poly in line.split(",")]
        assert len(equations) == 7
        return ",".join(equations)


def verify(equations):
    weights = "intvec axisWeights=3,2,1,1;"
    variables = "(a4k1,a3k0,a3k1,w),wp(3,2,1,1)"
    generic = (
        f"ring r=(0,h,g),{variables}; {weights} ideal E={equations};"
        """
        int i; poly top, value;
        for (i=1; i<=size(E); i++) {
            print(deg(E[i]));
            top=E[i]-jet(E[i],deg(E[i])-1,axisWeights);
            value=subst(subst(subst(top,a4k1,4/h^2),a3k0,2/(3*h)),a3k1,1);
            if (value!=0) {print("failed point at infinity");}
        }
        quit;
        """
    )
    assert singular(generic).split() == ["6", "8", "7", "6", "9", "8", "10"]

    sample = (
        f"ring r=32003,{variables}; number h=1; number g=1; ideal E={equations};"
        """
        int i;
        proc homogenize(poly f) {
            int d=deg(f); poly result, t;
            while (f!=0) {
                t=lead(f); result=result+t*w^(d-deg(t)); f=f-t;
            }
            return(result);
        }
        ideal H;
        for (i=1; i<=size(E); i++) { H[i]=homogenize(E[i]); }
        ideal basis=kbase(std(H),13);
        print(size(basis)); print(basis[1]);
        quit;
        """
    )
    assert singular(sample).split() == ["1", "a3k1^13"]


if __name__ == "__main__":
    verify(remainders())
    print("Verified the point at infinity and the degree-13 quotient dimension.")
