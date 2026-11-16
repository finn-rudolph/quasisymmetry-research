"""Write safe, expanded msolve input from an X33 model manifest (F_p or Q).

Run only through swarm/sw run X33. No model construction is imported. Input
polynomials are parsed with a small expanded-term grammar, never eval or a
computer-algebra expression parser. All modular coefficients are reduced
before printing; characteristic-zero coefficients use plain p/q syntax.
All writes stay inside swarm/X33/.

The output is either one <1.8 MB .ms file or byte-concatenable .ms.partNNNN
files, with exact SHA-256 hashes in a .solver.json manifest. Read the scope
there before interpreting a fixed-coordinate or random-section calculation.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import random
import re
import time

from flint import nmod_mpoly_ctx, fmpq_mpoly_ctx, fmpq

HERE = Path(__file__).resolve().parent
PART_LIMIT = 1_790_000
NAME = re.compile(r"[A-Za-z][A-Za-z0-9_]*\Z")
FACTOR = re.compile(r"([A-Za-z][A-Za-z0-9_]*)(?:\^([0-9]+))?\Z")
NUMBER = re.compile(r"[0-9]+(?:/[0-9]+)?\Z")
TERM = re.compile(r"([+-]?)([^+-]+)")
GUARDS = {"satG": 2, "satH": 544, "satChart": 480}


def within_lane(path):
    path = Path(path).resolve()
    if not path.is_relative_to(HERE):
        raise ValueError(f"Path must be inside {HERE}: {path}")
    return path


def small_prime(p):
    """Deterministic Miller-Rabin for the positive 31-bit range used here."""
    if p < 2 or p >= 2**31:
        return False
    for q in (2, 3, 5, 7, 11):
        if p == q:
            return True
        if p % q == 0:
            return False
    d, s = p - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11):
        x = pow(a, d, p)
        if x in (1, p - 1):
            continue
        for _ in range(s - 1):
            x = x * x % p
            if x == p - 1:
                break
        else:
            return False
    return True


def scalar(value, prime):
    if isinstance(value, (dict, list, bool)):
        raise ValueError(f"Expected rational scalar, got {type(value).__name__}")
    q = Fraction(str(value))
    if not prime:
        return fmpq(q.numerator, q.denominator)
    if q.denominator % prime == 0:
        raise ValueError(f"Scalar has a denominator divisible by {prime}")
    return q.numerator * pow(q.denominator, -1, prime) % prime


def read_polynomial(text, known_names, output_index, fixed, prime, ctx):
    """Parse expanded FLINT text and substitute constants into a term dict."""
    s = "".join(text.split())
    if not s or any(c in s for c in "()[]{}=,;\\"):
        raise ValueError("Polynomial must be a nonempty expanded sum of terms")
    terms = {}
    cursor = 0
    for match in TERM.finditer(s):
        if match.start() != cursor:
            raise ValueError("Malformed sign or term in polynomial")
        if cursor and not match.group(1):
            raise ValueError("Missing polynomial term sign")
        cursor = match.end()
        coeff = -1 if match.group(1) == "-" else 1
        powers = [0] * len(output_index)
        for token in match.group(2).split("*"):
            if NUMBER.fullmatch(token):
                coeff = coeff * scalar(token, prime)
                if prime:
                    coeff %= prime
                continue
            factor = FACTOR.fullmatch(token)
            if factor is None:
                raise ValueError(f"Unsupported polynomial factor: {token!r}")
            name, exponent = factor.groups()
            exponent = int(exponent) if exponent is not None else 1
            if name not in known_names:
                raise ValueError(f"Unknown source variable {name!r}")
            if name in fixed:
                coeff *= pow(fixed[name], exponent, prime) if prime else fixed[name] ** exponent
                if prime:
                    coeff %= prime
            elif exponent:
                if name not in output_index:
                    raise ValueError(f"Source manifest omits active variable {name!r}")
                powers[output_index[name]] += exponent
        if prime:
            coeff %= prime
        if coeff:
            key = tuple(powers)
            coefficient = terms.get(key, 0) + coeff
            terms[key] = coefficient % prime if prime else coefficient
    if cursor != len(s):
        raise ValueError("Unparsed polynomial suffix")
    return ctx.from_dict({m: c for m, c in terms.items() if c})


def expanded_text(poly, names, prime):
    """Do not trust a solver's large-coefficient or parentheses handling."""
    pieces = []
    for monomial, value in poly.to_dict().items():
        coefficient = int(value) % prime if prime else value
        if not coefficient:
            continue
        factors = [str(coefficient)]
        for name, exponent in zip(names, monomial):
            if exponent:
                factors.append(name if exponent == 1 else f"{name}^{exponent}")
        pieces.append("*".join(factors))
    if not pieces:
        return "0"
    return pieces[0] + "".join(piece if piece.startswith("-") else "+" + piece
                              for piece in pieces[1:])


class SplitWriter:
    """Write one bounded file or an exactly concatenable bounded sequence."""
    def __init__(self, output_dir, tag):
        self.directory, self.tag = output_dir, tag
        self.buffer = bytearray()
        self.parts = []
        self.digest = hashlib.sha256()
        self.total = 0

    def write(self, text):
        data = text.encode("ascii")
        self.digest.update(data)
        self.total += len(data)
        offset = 0
        while len(data) - offset > PART_LIMIT - len(self.buffer):
            take = PART_LIMIT - len(self.buffer)
            self.buffer.extend(data[offset:offset + take])
            offset += take
            self.flush_part()
        self.buffer.extend(data[offset:])

    def flush_part(self):
        filename = f"{self.tag}.ms.part{len(self.parts):04d}"
        self.save(filename)

    def save(self, filename):
        data = bytes(self.buffer)
        assert len(data) <= PART_LIMIT
        (self.directory / filename).write_bytes(data)
        self.parts.append({"file": filename, "bytes": len(data),
                           "sha256": hashlib.sha256(data).hexdigest()})
        self.buffer.clear()

    def finish(self):
        if self.parts:
            if self.buffer:
                self.flush_part()
        else:
            self.save(f"{self.tag}.ms")
        return {"parts": self.parts, "bytes": self.total,
                "sha256": self.digest.hexdigest(),
                "assembly": "Concatenate parts in the listed order, with no inserted bytes."}


def input_strings(path, data, file_records):
    """Accept both ordinary equation chunks and root's long-text chunks."""
    def read_file(filename):
        if Path(filename).name != filename:
            raise ValueError("Equation chunks must be filenames in the manifest directory")
        chunk = within_lane(path.parent / filename)
        raw = chunk.read_bytes()
        file_records.append({"file": filename, "bytes": len(raw),
                             "sha256": hashlib.sha256(raw).hexdigest()})
        return raw.decode("utf-8")

    for equation in data.get("equations", []):
        if not isinstance(equation, str):
            raise ValueError("Equation must be text")
        yield equation
    for filename in data.get("equation_files", []):
        chunk = json.loads(read_file(filename))
        if not isinstance(chunk, list) or not all(isinstance(x, str) for x in chunk):
            raise ValueError("An equation_files chunk must contain a JSON list of strings")
        yield from chunk
    for filenames in data.get("long_equations", []):
        if not isinstance(filenames, list) or not filenames:
            raise ValueError("long_equations entries must be nonempty lists of text filenames")
        yield "".join(read_file(filename) for filename in filenames)


def variable_order(names, order):
    def level(name):
        match = re.fullmatch(r"k([0-9]+)_([0-9]+)", name)
        return (int(match.group(1)), int(match.group(2))) if match else (0, 0)
    if order == "source":
        return list(names)
    if order == "high-first":
        return sorted(names, key=lambda name: (-level(name)[0], level(name)[1], name))
    return sorted(names, key=lambda name: (level(name)[0], level(name)[1], name))


def main(argv=None):
    started = time.time()
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest")
    ap.add_argument("--prime",type=int,default=None,help="Reduce an exact-Q source at a prime")
    ap.add_argument("--output-dir", default=str(HERE / "cluster"))
    ap.add_argument("--tag")
    ap.add_argument("--fix", default="{}", help="JSON object mapping active variable names to rational constants")
    ap.add_argument("--sections", type=int, default=0)
    ap.add_argument("--seed", type=int, default=330033)
    ap.add_argument("--order", choices=("high-first", "low-first", "source"), default="high-first")
    ap.add_argument('--off-L', action='store_true', help='Add L!=0 to an unrestricted constant-pivot lifting')
    args = ap.parse_args(argv)
    path = within_lane(args.manifest)
    raw_manifest = path.read_bytes()
    data = json.loads(raw_manifest)
    prime = int(data["prime"])
    if args.prime is not None:
        if prime not in (0,args.prime):raise ValueError('Cannot reinterpret a different modular source')
        prime=args.prime
    if prime and (prime <= 11 or not small_prime(prime)):
        raise ValueError("This exporter requires characteristic zero or a prime 11<p<2^31")
    if prime and any(value % prime == 0 for value in GUARDS.values()):
        raise ValueError("Characteristic divides a requested nonzero constant guard")
    if data.get("seed") != "X24 generic rational Z2":
        raise ValueError("Fixed guards apply only to the X24 generic rational Z2 seed")
    all_names = data["all_variables"]
    active = data["variables"]
    if (len(set(all_names)) != len(all_names) or
            not all(isinstance(name, str) and NAME.fullmatch(name) for name in all_names) or
            len(set(active)) != len(active) or not set(active) <= set(all_names)):
        raise ValueError("Invalid or duplicate source variable names")
    if set(all_names) & ({"satW", "satL"} | set(GUARDS)):
        raise ValueError("Source variables collide with saturation variable names")
    fixed_request = json.loads(args.fix)
    if not isinstance(fixed_request, dict) or not set(fixed_request) <= set(active):
        raise ValueError("--fix keys must name active source variables")
    fixed = {name: scalar(value, prime) for name, value in fixed_request.items()}
    if args.off_L and (data.get('fixed') or data.get('branch') is not None or
                      not {'k3_6', 'k3_7'} <= set(active)):
        raise ValueError('--off-L requires an unrestricted source with both original L coordinates active')
    fixed_serial = {name: int(value) if prime else str(value) for name, value in fixed.items()}
    free = variable_order([name for name in active if name not in fixed], args.order)
    if args.sections < 0 or args.sections > len(free):
        raise ValueError("--sections must be between zero and the remaining model variable count")
    names = free + ["satW", "satG", "satH", "satChart"] + (['satL'] if args.off_L else [])
    index = {name: i for i, name in enumerate(names)}
    ctx = (nmod_mpoly_ctx.get(names, prime, ordering="degrevlex") if prime
           else fmpq_mpoly_ctx.get(names, ordering="degrevlex"))
    parse = lambda text: read_polynomial(text, set(all_names), index, fixed, prime, ctx)
    output_dir = within_lane(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    suffix = ""
    if fixed:
        fingerprint = hashlib.sha256(json.dumps(fixed_serial, sort_keys=True).encode()).hexdigest()[:10]
        suffix += f"_fix{fingerprint}"
    if args.sections:
        suffix += f"_sec{args.sections}_seed{args.seed}"
    tag = args.tag or path.stem + suffix
    if re.fullmatch(r"[A-Za-z0-9_.-]+", tag) is None or ".." in tag:
        raise ValueError("Unsafe output tag")
    writer = SplitWriter(output_dir, tag)
    writer.write(",".join(names) + "\n" + str(prime) + "\n")
    equation_count = source_count = zero_dropped = term_count = max_degree = 0
    degree_histogram = {}
    source_files = []

    def emit(poly):
        nonlocal equation_count, term_count, max_degree
        if equation_count:
            writer.write(",\n")
        writer.write(expanded_text(poly, names, prime))
        degree = int(poly.total_degree()) if poly else 0
        degree_histogram[str(degree)] = degree_histogram.get(str(degree), 0) + 1
        max_degree = max(max_degree, degree)
        term_count += len(poly)
        equation_count += 1

    for text in input_strings(path, data, source_files):
        source_count += 1
        poly = parse(text)
        if not poly:
            zero_dropped += 1
            continue
        emit(poly)
    W = parse(data["ranktwo"])
    emit(ctx.gen(index["satW"]) * W - 1)
    for name, value in GUARDS.items():
        emit((value % prime if prime else value) * ctx.gen(index[name]) - 1)
    L = parse('k3_6-4*k3_7-42') if args.off_L else None
    if L is not None:
        emit(ctx.gen(index['satL'])*L-1)
    rng = random.Random(args.seed)
    sections = []
    for _ in range(args.sections):
        coefficients = [rng.randrange(prime) if prime else rng.randint(-7, 7) for _ in free]
        if not any(coefficients):
            coefficients[rng.randrange(len(free))] = 1
        constant = rng.randrange(prime) if prime else rng.randint(-7, 7)
        poly = ctx.constant(constant)
        for name, coefficient in zip(free, coefficients):
            if coefficient:
                poly += coefficient * ctx.gen(index[name])
        emit(poly)
        sections.append({"coefficients_in_model_variable_order": coefficients,
                         "constant": constant})
    writer.write("\n")
    stream = writer.finish()
    scope = (
        "Necessary finite-stage MHS conditions over the fixed X24 generic second jet, "
        "saturated by W0. The source's constant-pivot lifted model preserves all "
        "high-matrix rank strata, so no variable minor guard is required. "
        "satChart inverts the constant denominator 480 of the full Z5 chart; "
        "it is not X24's 769-minor. No field or toroidal solution is asserted."
    )
    if fixed:
        scope += " This is a restricted fixed-coordinate slice; emptiness does not exclude the unspecialized model."
    if args.off_L:
        scope += (' The additional satL equation restricts to L=k3_6-4*k3_7-42!=0. '
                  'This contains X24\'s named nonzero-769-minor patch at the fixed seed, '
                  'by the proved rank-drop divisor. It excludes the separate L=0 branch.')
    if sections:
        scope += (
            " Random affine sections are restricted exact calculations. Their emptiness "
            "does not certify a dimension upper bound without a genericity argument."
        )
    branch=data.get('branch')
    branch_scope=data.get('branch_scope')
    if branch is not None:
        scope += (' This is the '+str(branch)+' second-transfer branch: '+str(branch_scope)+
                  '. Its exclusion alone does not exclude the complementary branch.')
    report = {
        "format": "X33 safe msolve export v1",
        "source_manifest": str(path.relative_to(HERE)),
        "source_manifest_sha256": hashlib.sha256(raw_manifest).hexdigest(),
        "source_equation_files": source_files,
        "prime": prime,
        "stage": data["stage"],
        "seed": data["seed"],
        "scope": scope,
        "evidence": ("Exact modular representation, not a solver result or characteristic-zero certificate."
                     if prime else "Exact rational representation, not a solver result."),
        "source_fixed": data.get("fixed", {}),
        "second_transfer_branch": branch,
        "second_transfer_branch_scope": branch_scope,
        'off_L_guard': args.off_L,
        "requested_fixed": fixed_request,
        "fixed_in_coefficient_field": fixed_serial,
        "variable_order": args.order,
        "variables": names,
        "model_variables": free,
        "variable_count": len(names),
        "model_variable_count": len(free),
        "equation_count": equation_count,
        "source_equation_count": source_count,
        "source_zero_equations_dropped": zero_dropped,
        "term_count": term_count,
        "max_degree": max_degree,
        "degree_histogram": degree_histogram,
        "guards": {"W0": expanded_text(W, names, prime), "G0": 2,
                   "normalized_strain_numerator_squared": 544,
                   "constant_chart_denominator": 480,
                   'L_nonzero': expanded_text(L, names, prime) if L is not None else None,
                   "X24_retained_minor": ("Not imposed; L!=0 implies maximal high rank but not necessarily this named minor."
                                          if args.off_L else "Not imposed; all high-matrix rank strata within source scope retained.")},
        "sections": sections,
        "section_seed": args.seed,
        "stream": stream,
        "seconds": round(time.time() - started, 3),
    }
    report_path = output_dir / f"{tag}.solver.json"
    report_text = json.dumps(report, indent=2) + "\n"
    if len(report_text.encode()) >= PART_LIMIT:
        raise ValueError("Export report exceeds per-file limit")
    report_path.write_text(report_text)
    print("EXPORTED", str(report_path), flush=True)
    if len(stream["parts"]) == 1:
        print("EXPORTED", str(output_dir / stream["parts"][0]["file"]), flush=True)
    print(json.dumps({"variables": len(names), "equations": equation_count,
                      "max_degree": max_degree, "parts": len(stream["parts"]),
                      "bytes": stream["bytes"], "seconds": report["seconds"]}), flush=True)


if __name__ == "__main__":
    main()
