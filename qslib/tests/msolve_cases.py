"""Shared tables for the msolve tests: inputs the linter must reject (ERRORS), inputs outside the canonical form
that msolve 0.11 reads correctly (TOLERATED), and what msolve 0.11.0 really does with the rejected ones (PITFALLS).
test_msolve_format.py checks the linter on them (no msolve needed); test_msolve_live.py runs msolve on them."""

# every entry: (name, file text, the error code the linter must give)
ERRORS = [
    ("coefficient-not-first", "x,z\n65521\nz*16*x-1,\nx-3\n", "coefficient-not-first"),
    ("two-numbers", "x,z\n65521\n2*3*x-1,\nz\n", "coefficient-not-first"),
    ("rational-char-p", "x\n65521\n2/3*x-1\n", "rational-in-char-p"),
    ("undeclared", "x,y\n65521\nx-1,\nz-2\n", "undeclared-variable"),
    ("double-star", "x,y\n65521\nx**2-y,\ny-2\n", "power-operator"),
    ("product", "x,y\n65521\n(x-1)*(y-2),\nx-1\n", "parenthesis"),
    ("guard-with-parentheses", "sat,k3v0\n32003\nsat*(-12*k3v0)-1\n", "parenthesis"),
    ("guard-factor", "sat,x,w\n0\nsat*x*w*(w-1)-1\n", "parenthesis"),
    ("empty-list", "x,y\n65521\n", "no-polynomials"),
    ("empty-list-blank", "x,y\n65521\n\n\n", "no-polynomials"),
    ("zero-polynomial", "x\n65521\n0\n", "zero-coefficient"),
    ("zero-coefficient", "x,y\n65521\ny-1+0*x,\nx-5\n", "zero-coefficient"),
    ("like-terms", "x,y\n65521\nx+x-2,\ny-2\n", "like-terms"),
    ("like-constants", "x,y\n65521\nx-1+1+y,\ny-2\n", "like-terms"),
    ("x-times-x", "x,y\n65521\nx*x-4,\ny-2\n", "repeated-variable"),
    ("x2-times-x", "x,y\n65521\nx^2*x-8,\ny-2\n", "repeated-variable"),
    ("leading-plus", "x,y\n65521\n+x-1,\ny-2\n", "leading-plus"),
    ("juxtaposition", "x,y\n65521\n2x-4,\ny-4\n", "syntax"),
    ("decimal", "x\n65521\n1.5*x-3\n", "syntax"),
    ("scientific", "x\n65521\n1e3*x-3\n", "syntax"),
    ("double-minus", "x,y\n65521\nx--1,\ny-4\n", "double-sign"),
    ("plus-minus", "x,y\n0\n2*x+-3*y,\ny-2\n", "double-sign"),
    ("sign-after-star", "x,y\n65521\n2*-x+y,\ny-4\n", "syntax"),
    ("negative-exponent", "x,y\n65521\nx^-1*y-2,\nx-7\n", "syntax"),
    ("exponent-zero", "x,y\n65521\nx^0-y,\nx-7\n", "exponent"),
    ("exponent-16-bit", "x,y\n65521\nx^65536-y,\ny-1\n", "exponent"),
    ("degree-16-bit", "x,y\n65521\nx^30000*y^30000-1,\ny-1\n", "exponent"),
    ("blank-first-line", "\nx,y\n65521\nx-1,\ny-2\n", "header"),
    ("comment-first-line", "#c\nx,y\n65521\nx-1,\ny-2\n", "header"),
    ("comment-in-body", "x,y\n65521\n#c\nx-1,\ny-2\n", "syntax"),
    ("duplicate-declaration", "x,x\n65521\nx-1\n", "header"),
    ("bad-name", "x,2y\n65521\nx-1\n", "header"),
    ("no-characteristic", "x,y\nx-1,\ny-2\n", "header"),
    ("one-line", "x,y", "header"),
    ("composite-characteristic", "x,y\n65520\nx-1,\ny-2\n", "characteristic"),
    ("characteristic-too-large", "x,y\n2147483659\nx-1,\ny-2\n", "characteristic"),
    ("first-coefficient-2^31", "x\n65521\n2147483648*x-1\n", "coefficient-ge-2^31"),
    ("later-coefficient-2^63", "x,y\n65521\ny-1+9223372036854775808*x,\ny-2\n", "coefficient-ge-2^31"),
    ("coefficient-p", "x,y\n65521\n65521*x+y-1,\nx-5\n", "zero-mod-p"),
    ("division-by-number", "x,y\n0\nx/2-1,\ny-2\n", "division"),
    ("empty-entry", "x,y\n65521\nx-1,,\ny-2\n", "empty-polynomial"),
    ("non-ascii", "x,y\n65521\nx\u22121,\ny-2\n", "syntax"),            # U+2212 MINUS SIGN
    ("trailing-operator", "x,y\n65521\nx-,\ny-2\n", "syntax"),
    ("trailing-star", "x,y\n65521\nx*,\ny-2\n", "syntax"),
    ("lonely-sign", "x,y\n65521\n-,\ny-2\n", "syntax"),
    ("number-after-power", "x,y\n65521\nx^2^3-1,\ny-2\n", "syntax"),
]



# inputs msolve 0.11 reads correctly (pinned in test_msolve_live.py): no error; (text, warning codes expected)
TOLERATED = [
    ("spaces", "x,y\n65521\nx*y - 3* x + 5,\n - 3*x + 6\n", set()),
    ("tabs", "x,y\n65521\nx\t-\t1,\ny-2\n", set()),
    ("implicit-one", "x,y\n65521\nx^2*y-y,\ny-2\n", set()),
    ("negative-coefficients", "x,y\n65521\n-3*x+y,\n-y+2\n", set()),
    ("spaces-in-variable-line", "x, y\n65521\nx-1,\ny-2\n", set()),
    ("power-one", "x,y\n65521\nx^1*y^1-6,\ny-2\n", set()),
    ("nested-names", "x,x1,x10,s,sat,v,k3v0\n65521\nx*x1+x10,\ns*sat-v*k3v0\n", set()),
    ("char0-rational", "x,y\n0\n2/3*x-1,\ny-1/2\n", set()),
    ("unreduced", "x\n65521\n65522*x-3\n", {"unreduced-coefficient"}),
    ("two-per-line", "x,y\n65521\nx-1,y-2\n", {"layout"}),
    ("split-polynomial", "x,y\n65521\nx\n-1,\ny-2\n", {"layout"}),
    ("trailing-comma", "x,y\n65521\nx-1,\ny-2,\n", {"layout"}),
    ("blank-line", "x,y\n65521\nx-1,\n\ny-2\n", {"layout"}),
    ("blank-line-after-header", "x,y\n65521\n\nx-3,\ny-2\n", {"layout"}),
    ("indented", "x,y\n65521\n  x-3,\n\ty-2\n", set()),
    ("trailing-spaces", "x,y  \n65521\nx-3  ,\ny-2  \n", set()),
    ("crlf", "x,y\r\n65521\r\nx-1,\r\ny-2\r\n", {"layout"}),
    ("no-final-newline", "x,y\n65521\nx-1,\ny-2", {"layout"}),
    ("unused-variable", "x,y,w\n65521\nx-1,\ny-2\n", {"unused-variable"}),
    ("duplicate", "x,y\n65521\nx-1,\ny-2,\nx-1\n", {"duplicate-polynomial"}),
    ("constant", "x\n65521\n5,\nx\n", {"constant-polynomial"}),
]



P = 65521

# What msolve 0.11.0 does with inputs outside the strict grammar (observed 2026-11-18).  Each entry:
#   (name, file text, variables of the intended system, intended polynomials as sympy-readable text, behaviour)
# behaviour "misread": msolve exits with status 0 and prints a complete answer that differs from the answer for the
# intended system; "none": msolve gives no answer (error exit, crash, no output, or it does not terminate).
PITFALLS = [
    ("coefficient-not-first", "x,z\n65521\nz*16*x-1,\nx-3\n", "x,z", ["16*z*x-1", "x-3"], "misread"),
    ("coefficient-not-first-char0", "x,z\n0\nz*16*x-1,\nx-3\n", "x,z", ["16*z*x-1", "x-3"], "misread"),
    ("rational-char-p", "x\n65521\n2/3*x-1\n", "x", ["2*x/3-1"], "misread"),
    ("undeclared-variable", "x,y\n65521\nx-1,\nz-2\n", "x,y,z", ["x-1", "z-2"], "misread"),           # [1]
    ("double-star", "x,y\n65521\nx**2-y,\ny-2\n", "x,y", ["x**2-y", "y-2"], "misread"),
    ("product", "x,y\n65521\n(x-1)*(y-2),\nx-1\n", "x,y", ["(x-1)*(y-2)", "x-1"], "misread"),          # [1]
    ("guard-with-parentheses", "sat,x\n65521\nsat*(-12*x)-1,\nx-3\n", "sat,x", ["sat*(-12*x)-1", "x-3"], "misread"),
    ("like-terms", "x,y\n65521\nx+x-2,\ny-2\n", "x,y", ["2*x-2", "y-2"], "misread"),
    ("like-terms-coefficients", "x,y\n65521\n2*x+3*x-5,\ny-2\n", "x,y", ["5*x-5", "y-2"], "misread"),
    ("like-terms-char0", "x,y\n0\nx+x-2,\ny-2\n", "x,y", ["2*x-2", "y-2"], "misread"),
    ("like-constants", "x,y\n65521\nx-1+1+y,\ny-2\n", "x,y", ["x+y", "y-2"], "misread"),
    ("x-times-x", "x,y\n65521\nx*x-4,\ny-2\n", "x,y", ["x**2-4", "y-2"], "misread"),
    ("x-times-x-char0", "x,y\n0\nx*x-4,\ny-2\n", "x,y", ["x**2-4", "y-2"], "misread"),
    ("x2-times-x", "x,y\n65521\nx^2*x-8,\ny-2\n", "x,y", ["x**3-8", "y-2"], "misread"),
    ("zero-coefficient", "x,y\n65521\ny-1+0*x,\nx-5\n", "x,y", ["y-1", "x-5"], "misread"),
    ("juxtaposition", "x,y\n65521\n2x-4,\ny-4\n", "x,y", ["2*x-4", "y-4"], "misread"),                 # [1]
    ("decimal", "x\n65521\n1.5*x-3\n", "x", ["3*x/2-3"], "misread"),
    ("scientific", "x\n65521\n1e3*x-3\n", "x", ["1000*x-3"], "misread"),
    ("double-minus", "x,y\n65521\nx--1,\ny-4\n", "x,y", ["x+1", "y-4"], "misread"),
    ("plus-minus", "x,y\n65521\n2*x+-3*y,\ny-5\n", "x,y", ["2*x-3*y", "y-5"], "misread"),
    ("plus-minus-char0", "x,y\n0\n2*x+-3*y,\ny-5\n", "x,y", ["2*x-3*y", "y-5"], "misread"),
    ("sign-after-star", "x,y\n65521\n2*-x+y,\ny-4\n", "x,y", ["-2*x+y", "y-4"], "misread"),
    ("blank-first-line", "\nx,y\n65521\nx-1,\ny-2\n", "x,y", ["x-1", "y-2"], "misread"),              # [1]
    ("comment-in-body", "x,y\n65521\n#c\nx-1,\ny-2\n", "x,y", ["x-1", "y-2"], "misread"),             # [1]
    ("first-coefficient-2^31", "x\n65521\n2147483648*x-1\n", "x", ["2147483648*x-1"], "misread"),
    ("first-constant-2^31", "x\n65521\n2147483648+x\n", "x", ["2147483648+x"], "misread"),
    ("first-coefficient-2^32", "x\n65521\n4294967299*x-1\n", "x", ["4294967299*x-1"], "misread"),
    ("later-coefficient-2^63", "x,y\n65521\ny-1+9223372036854775808*x,\ny-2\n", "x,y",
     ["y-1+9223372036854775808*x", "y-2"], "misread"),
    ("later-coefficient-2^64", "x,y\n65521\ny-1+18446744073709551625*x,\ny-2\n", "x,y",
     ["y-1+18446744073709551625*x", "y-2"], "misread"),
    ("division-by-number-char0", "x,y\n0\nx/2-1,\ny-2\n", "x,y", ["x/2-1", "y-2"], "misread"),          # [1]
    ("leading-plus", "x,y\n65521\n+x-1,\ny-2\n", "x,y", ["x-1", "y-2"], "none"),                      # SIGSEGV
    ("empty-list", "x,y\n65521\n", "x,y", [], "none"),                                                # rc 0, no output
    ("zero-polynomial", "x\n65521\n0\n", "x", [], "none"),
    ("zero-coefficient-first", "x,y\n65521\n0*x+y-1,\nx-5\n", "x,y", ["y-1", "x-5"], "none"),          # rc 1
    ("zero-coefficient-char0", "x,y\n0\ny-1+0*x,\nx-5\n", "x,y", ["y-1", "x-5"], "none"),              # spins, floods stderr
    ("coefficient-p", "x,y\n65521\n65521*x+y-1,\nx-5\n", "x,y", ["y-1", "x-5"], "none"),               # rc 1
    ("duplicate-declaration", "x,x\n65521\nx-1\n", "x", ["x-1"], "none"),                             # rc 1
    ("characteristic-too-large", "x,y\n2147483659\nx-1,\ny-2\n", "x,y", ["x-1", "y-2"], "none"),      # rc 1
]


# What msolve master 0ae16f24 does with the same inputs ("refused" = no answer; "misread" = a complete answer that
# differs from the answer for the system meant; "correct"): swarm/M84/runs/pitfalls_master.txt (M84, one run on the
# cluster's znver4 build), pinned by the master suite (qslib/msolve_suite.py) on every master build since M91.
MASTER_PITFALLS = {
    "coefficient-not-first": "refused", "coefficient-not-first-char0": "refused", "rational-char-p": "refused",
    "undeclared-variable": "refused", "double-star": "refused", "product": "refused",
    "guard-with-parentheses": "refused", "like-terms": "misread", "like-terms-coefficients": "misread",
    "like-terms-char0": "misread", "like-constants": "misread", "x-times-x": "refused", "x-times-x-char0": "refused",
    "x2-times-x": "refused", "zero-coefficient": "misread", "juxtaposition": "refused", "decimal": "refused",
    "scientific": "refused", "double-minus": "refused", "plus-minus": "refused", "plus-minus-char0": "refused",
    "sign-after-star": "refused", "blank-first-line": "refused", "comment-in-body": "refused",
    "first-coefficient-2^31": "misread", "first-constant-2^31": "misread", "first-coefficient-2^32": "misread",
    "later-coefficient-2^63": "misread", "later-coefficient-2^64": "misread", "division-by-number-char0": "refused",
    "leading-plus": "refused", "empty-list": "refused", "zero-polynomial": "refused",
    "zero-coefficient-first": "refused", "zero-coefficient-char0": "misread", "coefficient-p": "refused",
    "duplicate-declaration": "refused", "characteristic-too-large": "correct",
}

# The answer meant, where the writer cannot write the system (a characteristic >= 2^31): msolve's printed basis.
PINNED_ANSWERS = {"characteristic-too-large": "1*y^1+2147483657,1*x^1+2147483658"}

# Rows of the table in qslib/README.md that tests pin for 0.11.0 outside PITFALLS, with both builds' behaviour:
#   (name, file text, variables, intended polynomials, msolve 0.11.0, master 0ae16f24)
# "answer <basis>": a complete answer for a system the writer cannot write (exponent >= 2^15, composite modulus).
# Master observed by M91 on the workstation build (11-25): as 0.11.0 on all three (x^65536 read as 1, "mod 65520"
# computed, a later coefficient in [2^31, 2^63) read correctly).
EXTRA_PITFALLS = [
    ("exponent-16-bit", "x,y\n65521\nx^65536-y,\ny-1\n", "x,y", [], "answer 1*y^1+65520", "answer 1*y^1+65520"),
    ("composite-characteristic", "x,y\n65520\nx-1,\ny-2\n", "x,y", [], "answer 1*y^1+65518,1*x^1+65519",
     "answer 1*y^1+65518,1*x^1+65519"),
    ("later-coefficient-2^32", "x,y\n65521\ny-1+4294967299*x,\ny-2\n", "x,y", ["y-1+4294967299*x", "y-2"],
     "correct", "correct"),
]
