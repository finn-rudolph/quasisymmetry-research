"""Require ordinary PASS, byte equality and exact replay of all QS dependency walks."""
import hashlib
import json
import sys
from collections import Counter

from generate import cache_change, check, input_modules, instrument, project, scratch, script, work


def require(ok, reason):
    if not ok:
        raise SystemExit(reason)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def compare(modes):
    mods = input_modules()
    src = script(check["AXIOMS_LEAN"], mods, work / "axioms.out")
    require((work / "Axioms.lean").read_text() == src, "ordinary checker inputs changed")
    log = (scratch / "stock.log").read_text()
    require("== result" in log and log.strip().endswith("PASS"), "need ordinary check PASS")
    raw = (work / "axioms.out").read_bytes()
    for run in ["stock", *modes]:
        require("exit=0" in (scratch / f"{run}.time").read_text(), f"{run} unfinished")
        if run != "stock":
            require(run in ("profile", "cache"), f"unknown probe {run}")
            template = cache_change(check["AXIOMS_LEAN"])
            stem = (scratch / run).relative_to(project)
            if run == "profile":
                template = instrument(template, check["AXIOMS_LEAN"], stem)
            expected = script(template, mods, stem.with_suffix(".out"))
            require((scratch / f"{run}.lean").read_text() == expected, f"{run} inputs changed")
            result = (scratch / f"{run}.out").read_bytes()
            require(result == raw, f"raw result mismatch in {run}")
        print(run, "raw bytes", len(raw), "sha256", sha(raw))
    print("check.py sha256", sha((project / "check.py").read_bytes()))
    print("import list sha256", sha(("\n".join(mods) + "\n").encode()))
    print("AXIOMS_LEAN sha256", sha(check["AXIOMS_LEAN"].encode()))
    print("module inputs", len(mods))
    proof, ax, declared, totals = {}, {}, set(), Counter()
    for row in raw.decode().splitlines():
        fields = row.split("\t")
        if fields[0] == "AX":
            _, m, n, axs = fields
            allowed = set(check["STD_AXIOMS"])
            if check["dir_class"](check["file_of"](m)) in check["PROOFS"]:
                allowed.add("sorryAx")
            require(set(filter(None, axs.split(","))) <= allowed, f"unexpected axiom for {n}")
            # Some modules list the same equation lemma. Keep every row.
            require((m,n) not in ax, f"duplicate within one module: {m}, {n}")
            ax[m,n] = axs
            declared.add(n)
            totals[m] += 1
        elif fields[0] == "PROOF":
            _, n, names = fields
            require(n not in proof and n in declared, f"ambiguous proof row {n}")
            proof[n] = list(filter(None, names.split(",")))
        else:
            raise SystemExit("unexpected row " + row)
    require(set(totals) <= set(mods), "unexpected modules in audit")
    require(f"{len(ax)} declarations checked" in log, "wrong declaration count")
    print("AX", len(ax), "distinct printed names", len(declared),
          "distinct modules with declarations", len(totals),
          "containing sorryAx", sum("sorryAx" in a for a in ax.values()))
    freq = Counter(n for m,n in ax)
    print("names occurring in multiple modules", sum(k > 1 for k in freq.values()))
    print("PROOF", len(proof), "proved", sum(not v for v in proof.values()),
          "raw named links", sum(map(len, proof.values())),
          "distinct raw dependencies", len(set(sum(proof.values(), []))))
    for w in [False, True]:
        subset = [v for n,v in proof.items() if ("witness" in n) == w]
        print("contains 'witness'", w, "proved", subset.count([]), "of", len(subset))
    for (m,n), axs in ax.items():
        if n in proof:
            require(("sorryAx" in axs.split(",")) == bool(proof[n]), f"inconsistent status {n}")
    statuses = []
    register, issues = check["read_register"](str(project))
    require(not issues, "register errors")
    for n, names in sorted(proof.items()):
        clean = sorted({check["user_name"](x) for x in names})
        stmt = n[:-len(".proof")]
        f = check["file_of"](stmt.replace("QS.", "QS.Statements.", 1)) if stmt.startswith("QS.") else "?"
        state = register.get(f, {}).get("state", "no row")
        statuses.append("  %-40s %-8s %s" % (n, state, "sorry: "+", ".join(clean) if clean else "proved"))
    status = "\n".join(statuses)
    ordinary = log.split("== status of the statements (X.proof)\n")[1].split("\n\n== result")[0]
    require(ordinary == status, "every ordinary status and dependency name must match")
    print("status text sha256", sha(status.encode()))
    print("PASS all rows, order, names, status text and axiom sets")
    return proof, ax, totals


def graph(proof, ax):
    # Reconstruct reachability without importing Lean or rewalking any proof term.
    nodes = {}
    for row in (scratch / "profile.edges").read_text().splitlines():
        m, n, degree, direct, *deps = row.split("\t")
        require(n not in nodes, f"ambiguous graph node {n}")
        require((m,n) in ax and direct in ("false","true"), f"bad graph entry {n}")
        nodes[n] = (m, int(degree), direct == "true", [d for d in deps if d])
    walks = {}
    seen_once = set()
    for root, names in proof.items():
        todo, seen, found = [root], set(), []
        while todo:
            n = todo.pop()
            if n in seen:
                continue
            seen.add(n)
            _, _, direct, deps = nodes[n]
            if direct:
                found.append(n)
            todo.extend(deps)
        require(found == names, f"graph traversal failed to reproduce {root}")
        walks[root] = (seen, seen - seen_once)
        seen_once.update(seen)
    require(seen_once == nodes.keys(), "unvisited graph entries")
    print("PASS graph replays every ordered PROOF dependency list")
    print("getUsedConstantsAsSet calls in proof walks",
          sum(len(a) for a, _ in walks.values()), "distinct", len(nodes))
    return nodes, walks


if __name__ == "__main__":
    modes = sys.argv[1:] or ["profile"]
    proof, ax, _ = compare(modes)
    if "profile" in modes:
        graph(proof, ax)
    print("\nAll raw PROOF names from axioms.out\n")
    print(json.dumps(proof, indent=2, ensure_ascii=False))
