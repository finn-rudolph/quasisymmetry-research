#!/usr/bin/env python3
"""Write Level5.lean for M329's declaration-level query: `import Lean`, the 25/26 proof modules, the cut
module list of X313's price.txt, the roots and the target patterns, then level5_body.lean.

usage: make_level5.py <repo root> <outdir> <Level5.lean>
"""
import os, re, sys

ROOTS = """
QS.ClockCurve.Curve.EndPlace.k_pole QS.ClockCurve.Curve.EndPlace.divergent_pole
QS.ClockCurve.Curve.EndPlace.divergent_rates QS.ClockCurve.Curve.EndPlace.frame_zero
QS.ClockCurve.Curve.EndPlace.three_fifths QS.ClockCurve.Curve.finite_bounds QS.ClockCurve.Curve.ordinary_table
QS.ClockCurve.Curve.small_regular QS.ClockCurve.Curve.no_second_regular QS.ClockCurve.Curve.ordinary_partner
QS.ClockCurve.Curve.Full.exclude QS.ClockCurve.Curve.Full.filter QS.ClockCurve.Curve.Slow.filter
QS.ClockCurve.Curve.bounded_conic QS.ClockCurve.Curve.Full.common QS.ClockCurve.Curve.conic
QS.ClockCurve.Curve.Conic.rotation QS.ClockCurve.Curve.Conic.wave QS.ClockCurve.Curve.Conic.positive
QS.ClockCurve.Curve.Conic.mean QS.ClockCurve.Curve.SmallType.no_ordinary QS.ClockCurve.Curve.SmallType.no_full
QS.ClockCurve.Curve.Rates.Stationary.speeds QS.ClockCurve.Curve.Rates.Stationary.signature
QS.ClockCurve.Curve.Rates.Stationary.half_absent QS.ClockCurve.Curve.Rates.Stationary.half_profile
QS.ClockCurve.Curve.Rates.Stationary.full_profile QS.ClockCurve.Curve.Rates.Stationary.three_quarters_profile
QS.ClockCurve.Curve.Rates.Stationary.spin_value QS.ClockCurve.Curve.Signed.full_zero
QS.ClockCurve.Curve.Full.Pole.first_missing QS.ClockCurve.Curve.Full.Pole.third_missing
QS.ClockCurve.Curve.Full.Pole.precision QS.ClockCurve.Curve.Calm.data QS.ClockCurve.Curve.Calm.Data.first_missing
QS.ClockCurve.Curve.Calm.Data.second_gone QS.ClockCurve.Curve.EndPlace.bounded_at QS.ClockCurve.Curve.bounded_at
QS.ClockCurve.Curve.Full.of_stationary QS.ClockCurve.Curve.Full.Pole.of_stationary
QS.ClockCurve.Curve.EndPlace.sign_exists QS.ClockCurve.Curve.EndPlace.stationary QS.ClockCurve.Curve.stationary
QS.PressureData.LowerAlgebraicAt.curvature_algebraic QS.Pressure.P5.cubic_trig QS.Pressure.P5.cubic_residual
QS.PressureData.particularThrough_of_inactive QS.ActiveClockField.proof QS.ParticularAlgebraicity.proof
QS.IndependentClockExclusion.proof
""".split()
CONTROLS = """
QS.ClockCurve.Curve.EndPlace.local_type QS.ClockCurve.Curve.Rates.Stationary.classify
QS.ClockCurve.Curve.exclude QS.ClockCurve.Curve.Half.exclude QS.ClockCurve.Curve.Matched.exclude
""".split()
# named level-five or P6 constants (exact names) and name fragments
NAMED = """
QS.Pressure.P6 QS.Pressure.P6.taylorRowsThrough QS.ClockCurve.Curve.base_five QS.ClockCurve.Curve.base_five_columns
QS.ClockCurve.Curve.base_five_cancel QS.ClockCurve.Curve.base_five_unit
QS.ClockCurve.Curve.Rates.Stationary.half_four_raw QS.ClockCurve.Curve.Rates.Stationary.half_two_raw
QS.ClockCurve.Curve.Rates.Stationary.three_quarters_raw QS.ClockCurve.Curve.Rates.Stationary.full_four_raw
QS.ClockCurve.Curve.Rates.Stationary.half_quartics QS.ClockCurve.Curve.Rates.Stationary.full_quartic
QS.ClockCurve.Curve.Rates.Stationary.classify QS.ClockCurve.Curve.EndPlace.stationary_parameters
""".split()
FRAGS = ["Quintic", "checked_five", "five_identity", "five_input", "base_five"]


def main(argv):
    repo, outdir, dst = argv[1:4]
    cut = []
    for ln in open(os.path.join(repo, "swarm/X313/price.txt")):
        if ln.startswith("by home"):
            break
        mm = re.match(r"^\s*[\d.]+\s+[\d.]+\s+[\d.]+\s+\S\s+(QS\.\S+)", ln)
        if mm:
            cut.append(mm.group(1))
    assert len(cut) == 101, len(cut)
    body = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "level5_body.lean")).read()
    q = lambda xs: ", ".join("`" + x for x in xs)
    with open(dst, "w") as f:
        f.write("import Lean\nimport QS.Proofs.ClockCurveExclusion\nimport QS.Proofs.CubicFirstExclusion\n"
                "import QS.Proofs.IndependentClockExclusion\n")
        f.write('\ndef OUTDIR : String := "%s"\n' % outdir)
        f.write("def ROOTS : Array Lean.Name := #[%s]\n" % q(ROOTS))
        f.write("def CONTROLS : Array Lean.Name := #[%s]\n" % q(CONTROLS))
        f.write("def NAMED : Array Lean.Name := #[%s]\n" % q(NAMED))
        f.write("def FRAGS : Array String := #[%s]\n" % ", ".join('"%s"' % s for s in FRAGS))
        f.write("def CUTMODS : Array Lean.Name := #[%s]\n\n" % q(cut))
        f.write(body)
    print("%s: %d roots, %d controls, %d named, %d cut modules" % (dst, len(ROOTS), len(CONTROLS), len(NAMED), len(cut)))


if __name__ == "__main__":
    main(sys.argv)
