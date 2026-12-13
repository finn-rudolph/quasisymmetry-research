"""Matched fixed-flux searches in a small family of harmonic fields.

See decision.md for the grids, selection criteria and caveats. This is
a numerical comparison of QS scores, with no equilibrium or orbit claim.
"""
from __future__ import annotations

import argparse
import json
import sys
import traceback
from pathlib import Path

import trace as tr
from pilot import TRAIN, fit
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss

PAIRS = {"A":("B2","W15"), "B":("W15","W075"), "C":("W075","W0375"), "D":("H1","QW")}
RAD = np.sqrt([(4-np.sqrt(6))/10, (4+np.sqrt(6))/10, 1.])
WR = np.array([(16-np.sqrt(6))/36, (16+np.sqrt(6))/36, 1/9])
WG = np.array([5,8,5])/18
GAUSS12, WEIGHTS12 = leggauss(12)
CHECK = np.sqrt((GAUSS12+1)/2)
WEIGHTS12 /= 2


def poly_peak(roots, U, m):
    c = fit(np.array(roots), U, m)
    gram = c@c.T
    if np.any(gram[0::2,1::2]!=0):
        raise ValueError("Failed parity check")
    terms = np.zeros(11)
    for i in range(6):
        terms[i:i+6] += gram[i]
    P = Polynomial(terms[::2])
    candidates = [0., 1.] + [z.real for z in P.deriv().roots()
                             if abs(z.imag)<1.e-10 and 0<z.real<1]
    k = np.argmax(P(np.array(candidates)))
    return float(np.sqrt(P(candidates[k]))), float(np.sqrt(candidates[k]))


def flux(data,case):
    return next(row["fine"]["psi"] for row in data[case]["data"] if row["x"]==1.)


def paths(tag,kernel,fine):
    # Keep absolute toroidal flux the same for every member and both resolutions.
    data = {d["case"]:d for d in json.loads((tr.HERE/"pilot.json").read_text())}
    left, right = PAIRS[tag]
    a, b = (tr.Field(key,kernel,fine) for key in (left,right))
    if any(f.digest!=data[key]["sha256"] for f,key in [(a,left),(b,right)]):
        raise ValueError("Source hash mismatch")
    if a.G!=b.G or a.helicity!=b.helicity or not np.array_equal(a.src,b.src):
        raise ValueError("Path cannot be interpolated")
    end = np.sqrt(flux(data,left)*flux(data,right))
    if tag=="D":                 # H1 was optimized to rho=.5 but archived here at .125
        end=4*flux(data,right)   # x=2 in the QW normalization
    return a,b,end


def mixture(a,b,x):
    import copy
    fld = copy.copy(a)
    fld.guess = (1-x)*a.axis+x*b.axis
    fld.weight = (1-x)*a.weight+x*b.weight
    fld.axis, fld.zratio, fld.iota = fld.find_axis()
    return fld


def summary(fld,edge,launch,screen):
    pair = fld.solve(launch=launch)
    ref = fld.solve(flux=edge,prev=pair)
    out = dict(axis=fld.axis, iota0=fld.iota, psi=edge, E0=fld.on_axis(),
               iota1=ref[0][-1], rho1=(fld.coarse[2][0]@ref[0]-fld.axis)/fld.delta)
    if screen:
        out.update(Emid=fld.analyze(*fld.solve(flux=.5*edge,prev=ref))["E"],
                   E1=fld.analyze(*ref)["E"])
        return out
    # Each evaluation is an independent solve starting at the same edge.
    rows = {}
    for r in sorted(set([*TRAIN,*RAD,*CHECK]), reverse=True):
        rows[r]=fld.analyze(*(ref if r==1. else fld.solve(flux=edge*r*r,prev=ref)))
    X = np.array([0., *sorted(rows)])
    E = np.array([out["E0"], *[rows[r]["E"] for r in X[1:]]])
    W = np.array([rows[r]["E"] for r in CHECK])
    basic = np.array([out["E0"], rows[TRAIN[1]]["E"], rows[1.]["E"]])
    score = dict(axis_middle_edge=float(basic.max()), equal_rms=float(np.mean(basic**2)**.5),
                 edge=float(basic[-1]))
    for label,nodes,wt in [("gauss",TRAIN,WG),("radau",RAD,WR)]:
        values = np.array([rows[r]["E"] for r in nodes])
        spectrum = np.array([rows[r]["vector"] for r in nodes])
        regular,peak_x = poly_peak(nodes,spectrum,fld.modes[:,0])
        score[label+"_max"] = float(values.max())
        score[label+"_rms"] = float(np.sqrt(wt@values**2))
        score[label+"_fit"] = regular
        out[label+"_fit_x"] = peak_x
    # Competing non-derivative spectral score at exactly the Gauss nodes.
    # Scale the conventional real cosine norm by sqrt(2) to give an RMS.
    score["B_gauss_rms"] = np.sqrt(WG@np.square([rows[r]["rmsB"] for r in TRAIN])/2)
    score["B_small_box"] = np.sqrt(WG@np.square([rows[r]["lowB"] for r in TRAIN])/2)
    checkkeys = ["Jerr","parity","residual","weightErr","tail","specErr"]
    check = {k:max(abs(v[k]) for v in rows.values()) for k in checkkeys}
    check["flux_error"] = max(abs(v["psi"]/(r*r*edge)-1) for r,v in rows.items())
    check["min_iota"] = min(v["iota"] for v in rows.values())
    check["max_iota"] = max(v["iota"] for v in rows.values())
    out.update(scores=score, x=X.tolist(), E=E.tolist(), check=check,
               peak=float(E.max()), peak_x=float(X[np.argmax(E)]),
               withheld_peak=float(W.max()), rms=float(np.sqrt(WEIGHTS12@W**2)),
               b_rms=float(np.sqrt(WEIGHTS12@np.square([rows[r]["rmsB"] for r in CHECK])/2)))
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("pairs", nargs="*", default=list(PAIRS))
    p.add_argument("--screen", action="store_true")
    p.add_argument("--fine",action="store_true")
    p.add_argument("--n",type=int,default=8)
    p.add_argument("--out",default="decision.json")
    args = p.parse_args()
    out=tr.HERE/args.out
    if out.parent!=tr.HERE or out.suffix!=".json":
        raise ValueError("Use JSON output in the lane")
    kernel = tr.library()
    results = []
    for tag in args.pairs:
        a,b,edge = paths(tag,kernel,args.fine)
        points = np.linspace(0.,1.,args.n+1)
        launch = np.sqrt(a.edge*b.edge) if tag!="D" else .25
        print("PATH",tag,*PAIRS[tag],"fixed flux/2pi=%.12g"%edge,"fine",args.fine,flush=True)
        block = dict(pair=tag, cases=PAIRS[tag], fine=args.fine, screen=args.screen,
                     psi=edge, rows=[])
        for t in points:
            fld=mixture(a,b,t)
            d=summary(fld,edge,launch,args.screen)
            d["alpha"]=t
            block["rows"].append(d)
            if args.screen:
                print("alpha={alpha:.5g} E0={E0:.4g} mid={Emid:.4g} edge={E1:.4g} "
                      "iota0={iota0:.7g} iota1={iota1:.7g} rho1={rho1:.6g}".format(**d),flush=True)
            else:
                q=d["check"]
                print("alpha={alpha:.5g} peak={peak:.6g} x={peak_x:.5g} rms={rms:.6g} "
                      "J={Jerr:.2g} parity={parity:.2g} tail={tail:.2g} dU={specErr:.2g}".format(
                          **d,**q),flush=True)
        results.append(block)
    out.write_text(json.dumps(results,indent=1,allow_nan=False)+"\n")
    print("DONE",len(results),"paths",args.n+1,"designs each")


if __name__=="__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

