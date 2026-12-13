"""Tables for result.md from survey.json, t2_*.json, t3_*.json (PROTOCOL.md section 5 + PROTOCOL_CHANGES.md)."""
import itertools
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
FRESH = ["NCSX", "LSP53", "QAasym", "HSX", "QHb5", "LS54"]


def load(name):
    p = HERE / name
    return json.loads(p.read_text()) if p.exists() else None


def t0_t1(survey):
    print("== T0 fidelity (design band, base grid; refined in brackets) ==")
    rows = []
    for it in survey:
        b, f = it["base"]["pieces"][1], it["refined"]["pieces"][1]
        sc = it["score"]
        lin = sc.get("D2lin")
        simple = b["nonsimple"] == 0 and f["nonsimple"] == 0
        ratio = np.sqrt(lin / b["D2"]) if (lin is not None and b["D2"] > 0) else None
        ratio_f = np.sqrt(lin / f["D2"]) if (lin is not None and f["D2"] > 0) else None
        ref = abs(np.sqrt(f["D2"] / b["D2"]) - 1) if b["D2"] > 0 else 0.0
        status = ("score n/a: " + sc["error"][:40]) if not sc["ok"] else ("guard ok" if sc.get("guard") else "guard-bypassed")
        print(f"{it['set']:5s} {it['config']:7s} s={it['s']:.3f} roles={''.join(it['roles']):3s} w={it['w']:+.3f} "
              f"Db={np.sqrt(b['D2']):.4e} refchg={ref:.1e} simple={'yes' if simple else 'NO (%d/%d)' % (b['nonsimple'], f['nonsimple'])} "
              f"Dlin/Db={'%.4f' % ratio if ratio else '-'} [{'%.4f' % ratio_f if ratio_f else '-'}] {status} "
              f"Q1={it['qs']['Q1']:.3e} E={it['qs']['E']:.3e} Pb={b['P']:.4f} fft={b['fft_rel']:.1e}")
        if "eps" in it and lin:
            print("      eps-scaling:", ", ".join(f"eps={e['eps']:.4f}: Db/(eps*Dlin)={np.sqrt(e['D2'] / lin) / e['eps']:.5f} ns={e['nonsimple']}" for e in it["eps"]))
        rows.append(dict(it=it, simple=simple, ratio=ratio, ref=ref))
    fresh = [r for r in rows if r["it"]["set"] in ("F", "F2")]
    app = [r for r in fresh if r["simple"] and r["ratio"] is not None]
    bad = [r for r in app if abs(r["ratio"] - 1) > 0.2]
    print(f"T0: fresh items {len(fresh)}, simple {sum(r['simple'] for r in fresh)}, score applicable & simple {len(app)}, "
          f"|ratio-1|>0.2: {len(bad)}  -> {'FAIL' if len(bad) > len(app) / 3 else 'pass'} (criterion: > 1/3 of applicable)")
    if app:
        rr = np.array([r["ratio"] for r in app])
        print(f"    ratio range {rr.min():.4f} .. {rr.max():.4f}, median |ratio-1| {np.median(abs(rr - 1)):.2e}")
    print("\n== T1 pairwise order agreement with direct D_b (fresh, simple, score applicable; design band) ==")
    for sub in ("all", "T", "H"):
        items = [r for r in app if sub == "all" or sub in r["it"]["roles"]]
        if len(items) < 2:
            continue
        vals = {
            "direct": [np.sqrt(r["it"]["base"]["pieces"][1]["D2"]) for r in items],
            "R": [np.sqrt(r["it"]["score"]["D2lin"]) for r in items],
            "Q1": [r["it"]["qs"]["Q1"] for r in items],
            "E": [r["it"]["qs"]["E"] for r in items],
            "Q1/|w|": [r["it"]["qs"]["Q1"] / abs(r["it"]["w"]) for r in items],
            "E/|w|": [r["it"]["qs"]["E"] / abs(r["it"]["w"]) for r in items],
            "S_half": [r["it"]["qs"]["Sh"] for r in items],
        }
        tol = [2 * r["ref"] for r in items]
        pairs = [(i, j) for i, j in itertools.combinations(range(len(items)), 2)
                 if abs(vals["direct"][i] / vals["direct"][j] - 1) > max(tol[i], tol[j])]
        line = []
        for k, v in vals.items():
            if k == "direct":
                continue
            agree = sum((v[i] - v[j]) * (vals["direct"][i] - vals["direct"][j]) > 0 for i, j in pairs)
            line.append(f"{k}={agree}/{len(pairs)}")
        print(f"  {sub:3s} n={len(items)}: " + "  ".join(line))
    return rows


BANDS = (("design", [1]), ("wide", [0, 1, 2]), ("excl", [0, 2]))


def common_values(raws, role, idx):
    """Secondary analysis S: RMS over surfaces of `role` where every field in `raws` is simple for pieces idx."""
    surf = [e["s"] for e in raws[0] if e["role"] == role]
    keep = [s for s in surf if all(all(e["pieces"][i]["nonsimple"] == 0 for i in idx)
                                   for raw in raws for e in raw if e["role"] == role and e["s"] == s)]
    if not keep:
        return None, 0, len(surf)
    vals = [float(np.sqrt(np.mean([sum(e["pieces"][i]["D2"] for i in idx) for e in raw
                                   if e["role"] == role and e["s"] in keep]))) for raw in raws]
    return vals, len(keep), len(surf)


def secondary_t2(t2s):
    print("\n== T2 secondary analysis S (surface-level exclusion; amendment 13:21) ==")
    for crit, role, idx in (("T_design", "T", [1]), ("H_design", "H", [1]), ("H_wide", "H", [0, 1, 2]),
                            ("H_excl", "H", [0, 2])):
        reg = {m: [] for m in ("R", "Q1", "E", "random")}
        w = [0, 0, 0]
        used = []
        for t2 in t2s:
            for pool in t2["pools"]:
                cands = pool["cands"]
                vals, nk, ns = common_values([c["raw"] for c in cands], role, idx)
                if vals is None:
                    continue
                used.append(f"{t2['config']}:{pool['pool']}({nk}/{ns})")
                vals = np.array(vals)
                best = vals.min()
                picks = {m: int(np.argmin([c["metrics"][m] for c in cands])) for m in ("R", "Q1", "E")}
                r = {m: vals[i] / best - 1 for m, i in picks.items()}
                r["random"] = float(np.mean(vals / best - 1))
                for m in reg:
                    reg[m].append(r[m])
                o = min(r["Q1"], r["E"])
                w[0 if r["R"] < o - 1e-12 else (1 if abs(r["R"] - o) <= 1e-12 else 2)] += 1
        if not reg["R"]:
            print(f"  {crit}: no pool defined")
            continue
        print(f"  {crit}: pools={len(reg['R'])} median regret % R={np.median(reg['R'])*100:.2f} Q1={np.median(reg['Q1'])*100:.2f} "
              f"E={np.median(reg['E'])*100:.2f} random={np.median(reg['random'])*100:.2f}; R vs better(Q1,E): better {w[0]}, tie {w[1]}, worse {w[2]}")
        print("     surfaces used:", " ".join(used))


def secondary_t3(t3s):
    print("\n== T3 secondary analysis S (surface-level exclusion) ==")
    for t3 in t3s:
        for rho in sorted({s["rho"] for s in t3["steps"]}):
            steps = [s for s in t3["steps"] if s["rho"] == rho]
            raws = [t3["start"]["raw"]] + [s["raw"] for s in steps]
            line = []
            for crit, role, idx in (("H_design", "H", [1]), ("H_wide", "H", [0, 1, 2]), ("T_design", "T", [1])):
                vals, nk, ns = common_values(raws, role, idx)
                if vals is None:
                    line.append(f"{crit}: undefined")
                    continue
                line.append(f"{crit}({nk}/{ns}): " + " ".join(f"{s['objective']}={v / vals[0]:.4f}" for s, v in zip(steps, vals[1:])))
            print(f"  {t3['config']} rho={rho}: " + " | ".join(line))


def regret_table(t2s):
    print("\n== T2 selection at matched budget (regret = pick/best - 1 in direct D_b) ==")
    crits = [("T_design", "a: S_T design"), ("H_design", "b: S_H design (primary)"), ("H_wide", "c: S_H wide"),
             ("H_excl", "d: S_H excluded pieces")]
    summary = {c: {m: [] for m in ("R", "Q1", "E", "random")} for c, _ in crits}
    wins = {c: [0, 0, 0] for c, _ in crits}  # R better, tie, worse than better-of(Q1,E)
    guards = [0, 0]
    for t2 in t2s:
        for pool in t2["pools"]:
            cands = pool["cands"]
            for c in cands:
                guards[0] += sum(1 for g in c["metrics"]["guards"] if not g)
                guards[1] += len(c["metrics"]["guards"])
            picks = {m: int(np.argmin([c["metrics"][m] for c in cands])) for m in ("R", "Q1", "E")}
            for crit, lab in crits:
                vals = [c["direct"].get(crit) for c in cands]
                if any(v is None for v in vals) or not vals:
                    continue
                vals = np.array(vals)
                best = vals.min()
                reg = {m: float(vals[i] / best - 1) for m, i in picks.items()}
                reg["random"] = float(np.mean(vals / best - 1))
                for m in reg:
                    summary[crit][m].append(reg[m])
                other = min(reg["Q1"], reg["E"])
                if reg["Q1"] != reg["E"] or True:
                    if abs(reg["R"] - other) < 1e-12:
                        wins[crit][1] += 1
                    elif reg["R"] < other:
                        wins[crit][0] += 1
                    else:
                        wins[crit][2] += 1
            print(f"  {t2['config']:7s} pool {pool['pool']}: picks R={picks['R']} Q1={picks['Q1']} E={picks['E']}  " +
                  "  ".join(f"{crit}:" + ",".join(f"{m}={(np.array([c['direct'].get(crit) for c in cands])[picks[m]] / min(c['direct'].get(crit) for c in cands) - 1) * 100:.1f}%"
                                                   if all(c['direct'].get(crit) is not None for c in cands) else f"{m}=n/a"
                                                   for m in ("R", "Q1", "E")) for crit, _ in crits))
    for crit, lab in crits:
        s = summary[crit]
        if not s["R"]:
            print(f"  {lab}: no defined pools")
            continue
        print(f"  {lab}: pools={len(s['R'])} median regret % R={np.median(s['R'])*100:.2f} Q1={np.median(s['Q1'])*100:.2f} "
              f"E={np.median(s['E'])*100:.2f} random={np.median(s['random'])*100:.2f} | max R={max(s['R'])*100:.2f} "
              f"Q1={max(s['Q1'])*100:.2f} E={max(s['E'])*100:.2f} | R vs better(Q1,E): better {wins[crit][0]}, tie {wins[crit][1]}, worse {wins[crit][2]}")
    print(f"  candidates x training surfaces with frozen guard rejected: {guards[0]}/{guards[1]}")
    return summary, wins


def spearman_t2(t2s):
    """Post hoc (labelled): rank correlation in each pool between each metric on S_T and direct criteria."""
    from scipy.stats import spearmanr
    print("\n== T2 post hoc: Spearman rank correlation, metric on S_T vs direct (median over pools) ==")
    for crit, role, idx in (("T_design", "T", [1]), ("H_design", "H", [1]), ("H_excl", "H", [0, 2])):
        res = {m: [] for m in ("R", "Q1", "E")}
        for t2 in t2s:
            for pool in t2["pools"]:
                cands = pool["cands"]
                vals, nk, ns = common_values([c["raw"] for c in cands], role, idx)
                if vals is None:
                    continue
                for m in res:
                    res[m].append(spearmanr([c["metrics"][m] for c in cands], vals)[0])
        if res["R"]:
            print(f"  {crit} (S rule, {len(res['R'])} pools): " + "  ".join(
                f"{m}: median {np.median(v):+.2f} [min {min(v):+.2f}]" for m, v in res.items()))


def t3_table(t3s):
    print("\n== T3 one constrained step at matched budget ==")
    out = []
    for t3 in t3s:
        st = t3["start"]["direct"]
        print(f"  {t3['config']} start: " + " ".join(f"{k}={v:.4e}" for k, v in st.items() if v is not None and not k.endswith('_ns')))
        for s in t3["steps"]:
            d = s["direct"]
            rel = {k: (d[k] / st[k] if (d.get(k) is not None and st.get(k)) else None) for k in ("T_design", "H_design", "H_wide", "H_excl")}
            m = s["metrics"]
            print(f"    rho={s['rho']:.2f} {s['objective']:6s} budget={s['budget']:.3f} pred={s['predicted_ratio']:.3f} "
                  + " ".join(f"{k}={'%.4f' % v if v is not None else 'n/a'}" for k, v in rel.items())
                  + f"  Q1/Q1_0={m['Q1'] / t3['start']['metrics']['Q1']:.3f} E/E0={m['E'] / t3['start']['metrics']['E']:.3f} R/R0={m['R'] / t3['start']['metrics']['R']:.3f}")
            out.append(dict(config=t3["config"], rho=s["rho"], obj=s["objective"], **rel))
    # decision per (config, rho)
    print("  decisions (held-out design band; wide-band guard):")
    for (cfg, rho) in sorted({(o["config"], o["rho"]) for o in out}):
        d = {o["obj"]: o for o in out if o["config"] == cfg and o["rho"] == rho}
        if any(d[k]["H_design"] is None for k in ("R", "Q1", "E")):
            print(f"    {cfg} rho={rho}: undefined (non-simple)")
            continue
        better = min(d["Q1"]["H_design"], d["E"]["H_design"])
        ok_wide = d["R"]["H_wide"] is not None and min(x for x in (d["Q1"]["H_wide"], d["E"]["H_wide"]) if x is not None) * 1.10 >= d["R"]["H_wide"]
        print(f"    {cfg} rho={rho}: H_design R={d['R']['H_design']:.4f} Q1={d['Q1']['H_design']:.4f} E={d['E']['H_design']:.4f} "
              f"joint={d['joint']['H_design']:.4f} -> R {'wins' if d['R']['H_design'] < better else 'does not win'}; wide-band within 10%: {ok_wide}")
    return out


def explore_e1():
    """POST HOC: sign-flip pools (Q1 identical across candidates; Q1 choice = random)."""
    from scipy.stats import spearmanr
    print("\n== POST HOC E1: sign-flip pools (Q1 constant by construction) ==")
    for cfg in FRESH:
        e1 = load(f"explore_e1_{cfg}.json")
        if not e1:
            continue
        for crit, role, idx in (("T_design", "T", [1]), ("H_design", "H", [1]), ("H_wide", "H", [0, 1, 2]),
                                ("H_excl", "H", [0, 2])):
            reg = {m: [] for m in ("R", "E", "random")}
            rho = {m: [] for m in ("R", "E")}
            spread = []
            for pool in e1["pools"]:
                cands = pool["cands"]
                vals, nk, ns = common_values([c["raw"] for c in cands], role, idx)
                if vals is None:
                    continue
                vals = np.array(vals)
                best = vals.min()
                spread.append(vals.max() / best - 1)
                for m in ("R", "E"):
                    i = int(np.argmin([c["metrics"][m] for c in cands]))
                    reg[m].append(vals[i] / best - 1)
                    rho[m].append(spearmanr([c["metrics"][m] for c in cands], vals)[0])
                reg["random"].append(float(np.mean(vals / best - 1)))
            if reg["R"]:
                q1 = [c["metrics"]["Q1"] for p in e1["pools"] for c in p["cands"]]
                print(f"  {cfg} {crit}: pools={len(reg['R'])} mean regret % score={np.mean(reg['R'])*100:.2f} "
                      f"E={np.mean(reg['E'])*100:.2f} random(=Q1)={np.mean(reg['random'])*100:.2f}; pool spread max/min-1 "
                      f"median {np.median(spread)*100:.1f}%; Spearman score {np.median(rho['R']):+.2f} E {np.median(rho['E']):+.2f}"
                      f"  [Q1 rel spread {np.ptp(q1)/np.mean(q1):.1e}]")


def rechecks():
    print("\n== Resolution rechecks (PROTOCOL_CHANGES 4 and 13:28) ==")
    for cfg in FRESH:
        for g in ("refined", "conv"):
            rc = load(f"recheck_{cfg}_{g}.json")
            if not rc:
                continue
            t3 = load(f"t3_{cfg}.json")
            if rc["t3"] and t3:
                base = {"start": t3["start"]["direct"]}
                base.update({f"{s['rho']}:{s['objective']}": s["direct"] for s in t3["steps"]})
                chg = []
                for lab, v in rc["t3"].items():
                    for k in ("T_design", "H_design", "H_wide"):
                        if v["direct"].get(k) and base[lab].get(k):
                            chg.append(abs(v["direct"][k] / base[lab][k] - 1))
                print(f"  {cfg} {g} T3: {len(rc['t3'])} fields, max |rel change| vs base {max(chg) if chg else float('nan'):.2e}")
                st = rc["t3"].get("start", {}).get("direct", {})
                for rho in sorted({s["rho"] for s in t3["steps"]}):
                    vals = {o: rc["t3"].get(f"{rho}:{o}", {}).get("direct", {}).get("H_design") for o in ("Q1", "E", "R", "joint")}
                    if st.get("H_design") and all(v is not None for v in vals.values()):
                        rel = {o: v / st["H_design"] for o, v in vals.items()}
                        print(f"    rho={rho}: H_design " + " ".join(f"{o}={r:.4f}" for o, r in rel.items()) +
                              f" -> R {'wins' if rel['R'] < min(rel['Q1'], rel['E']) else 'does not win'}")
                    else:
                        print(f"    rho={rho}: H_design undefined on this grid (non-simple or not yet run) " +
                              " ".join(f"{o}={'def' if v is not None else 'n/a'}" for o, v in vals.items()))
                    labs = ["start"] + [f"{rho}:{o}" for o in ("Q1", "E", "R", "joint")]
                    if all(lab in rc["t3"] for lab in labs):
                        raws = [rc["t3"][lab]["raw"] for lab in labs]
                        v, nk, ns = common_values(raws, "H", [1])
                        if v is not None:
                            print(f"      secondary S H_design({nk}/{ns}): " +
                                  " ".join(f"{o}={x / v[0]:.4f}" for o, x in zip(("Q1", "E", "R", "joint"), v[1:])))
            t2 = load(f"t2_{cfg}.json")
            if rc["t2"] and t2:
                cands = [p for p in t2["pools"] if p["pool"] == 0][0]["cands"]
                picks = {m: int(np.argmin([c["metrics"][m] for c in cands])) for m in ("R", "Q1", "E")}
                for crit in ("T_design", "H_design", "H_wide", "H_excl"):
                    ev = {int(i): v["direct"].get(crit) for i, v in rc["t2"].items()}
                    if any(i not in ev for i in picks.values()):
                        print(f"  {cfg} {g} T2 pool0: recheck incomplete")
                        break
                    if any(v is None for v in ev.values()):
                        print(f"  {cfg} {g} T2 pool0 {crit}: undefined on this grid")
                        continue
                    best = min(ev.values())
                    chg = max(abs(ev[i] / cands[i]["direct"][crit] - 1) for i in ev if cands[i]["direct"].get(crit))
                    print(f"  {cfg} {g} T2 pool0 {crit}: regret " + " ".join(f"{m}={(ev[i] / best - 1) * 100:.2f}%" for m, i in picks.items()) +
                          f" (best among {len(ev)} re-evaluated; max |rel change| {chg:.1e})")


if __name__ == "__main__":
    survey = load(sys.argv[1] if len(sys.argv) > 1 else "survey.json")
    if survey:
        t0_t1(survey)
    t2s = [x for x in (load(f"t2_{c}.json") for c in FRESH) if x]
    if t2s:
        regret_table(t2s)
        secondary_t2(t2s)
        spearman_t2(t2s)
    t3s = [x for x in (load(f"t3_{c}.json") for c in FRESH) if x]
    if t3s:
        t3_table(t3s)
        secondary_t3(t3s)
    rechecks()
    explore_e1()
