module

public import QS.Proofs.HierarchyPackedBlocks
public import QS.Data.HierarchyJetInitial
public import QS.Data.HierarchyJetSecondFields
public import QS.Data.HierarchyJetSecondMultipoles
public import QS.Data.HierarchyJetSecondRows
public import QS.Data.HierarchyJetThirdFields
public import QS.Data.HierarchyJetThirdMultipoles
public import QS.Data.HierarchyJetThirdRows
public import QS.Data.HierarchyJetFourthFields
public import QS.Data.HierarchyJetFourthMultipoles

/-! Inputs to each Taylor coefficient check. Each state contains only earlier candidates. -/

@[expose] public section
namespace QS.Hierarchy.Stored
open Coefficients Packed

def h01Step : Step := ⟨.profile 0 0,.h 0 1⟩
def afterh01 : State := (h01Step.target,h01) :: ([] : State)

def h02Step : Step := ⟨.profile 0 1,.h 0 2⟩
def afterh02 : State := (h02Step.target,h02) :: afterh01

def h11Step : Step := ⟨.profile 1 0,.h 1 1⟩
def afterh11 : State := (h11Step.target,h11) :: afterh02

def h03Step : Step := ⟨.profile 0 2,.h 0 3⟩
def afterh03 : State := (h03Step.target,h03) :: afterh11

def h12Step : Step := ⟨.profile 1 1,.h 1 2⟩
def afterh12 : State := (h12Step.target,h12) :: afterh03

def h21Step : Step := ⟨.profile 2 0,.h 2 1⟩
def afterh21 : State := (h21Step.target,h21) :: afterh12

def h04Step : Step := ⟨.profile 0 3,.h 0 4⟩
def afterh04 : State := (h04Step.target,h04) :: afterh21

def h13Step : Step := ⟨.profile 1 2,.h 1 3⟩
def afterh13 : State := (h13Step.target,h13) :: afterh04

def h22Step : Step := ⟨.profile 2 1,.h 2 2⟩
def afterh22 : State := (h22Step.target,h22) :: afterh13

def h31Step : Step := ⟨.profile 3 0,.h 3 1⟩
def afterh31 : State := (h31Step.target,h31) :: afterh22

def tangent01Step : Step := ⟨.equation .gradientS 0 1,.field .tangent 0 1⟩
def aftertangent01 : State := (tangent01Step.target,tangent01) :: afterh31

def tangent10Step : Step := ⟨.equation .gradientS 1 0,.field .tangent 1 0⟩
def aftertangent10 : State := (tangent10Step.target,tangent10) :: aftertangent01

def W00Step : Step := ⟨.equation .volume 0 0,.field .W 0 0⟩
def afterW00 : State := (W00Step.target,W00) :: aftertangent10

def H00Step : Step := ⟨.equation .alongG 0 0,.field .H 0 0⟩
def afterH00 : State := (H00Step.target,H00) :: afterW00

def H01Step : Step := ⟨.equation .alongG 0 1,.field .H 0 1⟩
def afterH01 : State := (H01Step.target,H01) :: afterH00

def H10Step : Step := ⟨.equation .alongG 1 0,.field .H 1 0⟩
def afterH10 : State := (H10Step.target,H10) :: afterH01

def tangent02Step : Step := ⟨.equation .gradientS 0 2,.field .tangent 0 2⟩
def aftertangent02 : State := (tangent02Step.target,tangent02) :: afterH10

def tangent11Step : Step := ⟨.equation .gradientS 1 1,.field .tangent 1 1⟩
def aftertangent11 : State := (tangent11Step.target,tangent11) :: aftertangent02

def tangent20Step : Step := ⟨.equation .gradientS 2 0,.field .tangent 2 0⟩
def aftertangent20 : State := (tangent20Step.target,tangent20) :: aftertangent11

def potential12Step : Step := ⟨.equation .laplace 0 1,.field .potential 1 2⟩
def afterpotential12 : State := (potential12Step.target,potential12) :: aftertangent20

def potential21Step : Step := ⟨.equation .laplace 1 0,.field .potential 2 1⟩
def afterpotential21 : State := (potential21Step.target,potential21) :: afterpotential12

def F02Step : Step := ⟨.equation .norm 0 2,.field .F 0 2⟩
def afterF02 : State := (F02Step.target,F02) :: afterpotential21

def F11Step : Step := ⟨.equation .norm 1 1,.field .F 1 1⟩
def afterF11 : State := (F11Step.target,F11) :: afterF02

def F20Step : Step := ⟨.equation .norm 2 0,.field .F 2 0⟩
def afterF20 : State := (F20Step.target,F20) :: afterF11

def G11Step : Step := ⟨.equation .alongF 1 1,.field .G 1 1⟩
def afterG11 : State := (G11Step.target,G11) :: afterF20

def W01Step : Step := ⟨.pure 0 1,.field .W 0 1⟩
def afterW01 : State := (W01Step.target,W01) :: afterG11

def W10Step : Step := ⟨.pure 1 0,.field .W 1 0⟩
def afterW10 : State := (W10Step.target,W10) :: afterW01

def G02Step : Step := ⟨.equation .volume 0 1,.field .G 0 2⟩
def afterG02 : State := (G02Step.target,G02) :: afterW10

def G20Step : Step := ⟨.equation .volume 1 0,.field .G 2 0⟩
def afterG20 : State := (G20Step.target,G20) :: afterG02

def potential03Step : Step := ⟨.equation .alongF 0 2,.field .potential 0 3⟩
def afterpotential03 : State := (potential03Step.target,potential03) :: afterG20

def potential30Step : Step := ⟨.equation .alongF 2 0,.field .potential 3 0⟩
def afterpotential30 : State := (potential30Step.target,potential30) :: afterpotential03

def H02Step : Step := ⟨.equation .alongG 0 2,.field .H 0 2⟩
def afterH02 : State := (H02Step.target,H02) :: afterpotential30

def H11Step : Step := ⟨.equation .alongG 1 1,.field .H 1 1⟩
def afterH11 : State := (H11Step.target,H11) :: afterH02

def H20Step : Step := ⟨.equation .alongG 2 0,.field .H 2 0⟩
def afterH20 : State := (H20Step.target,H20) :: afterH11

def tangent03Step : Step := ⟨.equation .gradientS 0 3,.field .tangent 0 3⟩
def aftertangent03 : State := (tangent03Step.target,tangent03) :: afterH20

def tangent12Step : Step := ⟨.equation .gradientS 1 2,.field .tangent 1 2⟩
def aftertangent12 : State := (tangent12Step.target,tangent12) :: aftertangent03

def tangent21Step : Step := ⟨.equation .gradientS 2 1,.field .tangent 2 1⟩
def aftertangent21 : State := (tangent21Step.target,tangent21) :: aftertangent12

def tangent30Step : Step := ⟨.equation .gradientS 3 0,.field .tangent 3 0⟩
def aftertangent30 : State := (tangent30Step.target,tangent30) :: aftertangent21

def potential13Step : Step := ⟨.equation .laplace 0 2,.field .potential 1 3⟩
def afterpotential13 : State := (potential13Step.target,potential13) :: aftertangent30

def potential22Step : Step := ⟨.equation .laplace 1 1,.field .potential 2 2⟩
def afterpotential22 : State := (potential22Step.target,potential22) :: afterpotential13

def potential31Step : Step := ⟨.equation .laplace 2 0,.field .potential 3 1⟩
def afterpotential31 : State := (potential31Step.target,potential31) :: afterpotential22

def F03Step : Step := ⟨.equation .norm 0 3,.field .F 0 3⟩
def afterF03 : State := (F03Step.target,F03) :: afterpotential31

def F12Step : Step := ⟨.equation .norm 1 2,.field .F 1 2⟩
def afterF12 : State := (F12Step.target,F12) :: afterF03

def F21Step : Step := ⟨.equation .norm 2 1,.field .F 2 1⟩
def afterF21 : State := (F21Step.target,F21) :: afterF12

def F30Step : Step := ⟨.equation .norm 3 0,.field .F 3 0⟩
def afterF30 : State := (F30Step.target,F30) :: afterF21

def G12Step : Step := ⟨.equation .alongF 1 2,.field .G 1 2⟩
def afterG12 : State := (G12Step.target,G12) :: afterF30

def G21Step : Step := ⟨.equation .alongF 2 1,.field .G 2 1⟩
def afterG21 : State := (G21Step.target,G21) :: afterG12

def W02Step : Step := ⟨.pure 0 2,.field .W 0 2⟩
def afterW02 : State := (W02Step.target,W02) :: afterG21

def W20Step : Step := ⟨.pure 2 0,.field .W 2 0⟩
def afterW20 : State := (W20Step.target,W20) :: afterW02

def G03Step : Step := ⟨.equation .volume 0 2,.field .G 0 3⟩
def afterG03 : State := (G03Step.target,G03) :: afterW20

def G30Step : Step := ⟨.equation .volume 2 0,.field .G 3 0⟩
def afterG30 : State := (G30Step.target,G30) :: afterG03

def potential04Step : Step := ⟨.equation .alongF 0 3,.field .potential 0 4⟩
def afterpotential04 : State := (potential04Step.target,potential04) :: afterG30

def potential40Step : Step := ⟨.equation .alongF 3 0,.field .potential 4 0⟩
def afterpotential40 : State := (potential40Step.target,potential40) :: afterpotential04

def W11Step : Step := ⟨.equation .volume 1 1,.field .W 1 1⟩
def afterW11 : State := (W11Step.target,W11) :: afterpotential40

def H03Step : Step := ⟨.equation .alongG 0 3,.field .H 0 3⟩
def afterH03 : State := (H03Step.target,H03) :: afterW11

def H12Step : Step := ⟨.equation .alongG 1 2,.field .H 1 2⟩
def afterH12 : State := (H12Step.target,H12) :: afterH03

def H21Step : Step := ⟨.equation .alongG 2 1,.field .H 2 1⟩
def afterH21 : State := (H21Step.target,H21) :: afterH12

def H30Step : Step := ⟨.equation .alongG 3 0,.field .H 3 0⟩
def afterH30 : State := (H30Step.target,H30) :: afterH21

def tangent04Step : Step := ⟨.equation .gradientS 0 4,.field .tangent 0 4⟩
def aftertangent04 : State := (tangent04Step.target,tangent04) :: afterH30

def tangent13Step : Step := ⟨.equation .gradientS 1 3,.field .tangent 1 3⟩
def aftertangent13 : State := (tangent13Step.target,tangent13) :: aftertangent04

def tangent22Step : Step := ⟨.equation .gradientS 2 2,.field .tangent 2 2⟩
def aftertangent22 : State := (tangent22Step.target,tangent22) :: aftertangent13

def tangent31Step : Step := ⟨.equation .gradientS 3 1,.field .tangent 3 1⟩
def aftertangent31 : State := (tangent31Step.target,tangent31) :: aftertangent22

def tangent40Step : Step := ⟨.equation .gradientS 4 0,.field .tangent 4 0⟩
def aftertangent40 : State := (tangent40Step.target,tangent40) :: aftertangent31

def potential14Step : Step := ⟨.equation .laplace 0 3,.field .potential 1 4⟩
def afterpotential14 : State := (potential14Step.target,potential14) :: aftertangent40

def potential23Step : Step := ⟨.equation .laplace 1 2,.field .potential 2 3⟩
def afterpotential23 : State := (potential23Step.target,potential23) :: afterpotential14

def potential32Step : Step := ⟨.equation .laplace 2 1,.field .potential 3 2⟩
def afterpotential32 : State := (potential32Step.target,potential32) :: afterpotential23

def potential41Step : Step := ⟨.equation .laplace 3 0,.field .potential 4 1⟩
def afterpotential41 : State := (potential41Step.target,potential41) :: afterpotential32

def F04Step : Step := ⟨.equation .norm 0 4,.field .F 0 4⟩
def afterF04 : State := (F04Step.target,F04) :: afterpotential41

def F13Step : Step := ⟨.equation .norm 1 3,.field .F 1 3⟩
def afterF13 : State := (F13Step.target,F13) :: afterF04

def F22Step : Step := ⟨.equation .norm 2 2,.field .F 2 2⟩
def afterF22 : State := (F22Step.target,F22) :: afterF13

def F31Step : Step := ⟨.equation .norm 3 1,.field .F 3 1⟩
def afterF31 : State := (F31Step.target,F31) :: afterF22

def F40Step : Step := ⟨.equation .norm 4 0,.field .F 4 0⟩
def afterF40 : State := (F40Step.target,F40) :: afterF31

def G13Step : Step := ⟨.equation .alongF 1 3,.field .G 1 3⟩
def afterG13 : State := (G13Step.target,G13) :: afterF40

def G22Step : Step := ⟨.equation .alongF 2 2,.field .G 2 2⟩
def afterG22 : State := (G22Step.target,G22) :: afterG13

def G31Step : Step := ⟨.equation .alongF 3 1,.field .G 3 1⟩
def afterG31 : State := (G31Step.target,G31) :: afterG22

def W03Step : Step := ⟨.pure 0 3,.field .W 0 3⟩
def afterW03 : State := (W03Step.target,W03) :: afterG31

def G04Step : Step := ⟨.equation .volume 0 3,.field .G 0 4⟩
def afterG04 : State := (G04Step.target,G04) :: afterW03

def potential05Step : Step := ⟨.equation .alongF 0 4,.field .potential 0 5⟩
def afterpotential05 : State := (potential05Step.target,potential05) :: afterG04

end QS.Hierarchy.Stored
