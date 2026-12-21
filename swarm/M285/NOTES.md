STATUS 11:30 | now: done, result.md written | since last: cleanup, combined check with M283's B1 (3 std axioms), forbidden filter clean | next: none (lane finished)

What is done (all compiled with `swarm/sw lean-pressure M285 lake build QS.Proofs.InnerFilling`)
- QS/Proofs/InnerFilling.lean: QS.InnerFilling.proof. Every field of IsAngularFilling; only
  inherited obligation is QS.FillingBand.proof (B1, sorry upstream, lane M282/M283 territory).
- QS/Proofs/InnerFillingSolid.lean: QS.InnerSolid.isOpenSolidTorus_inner, axioms clean.
  down : U → U₁ = backward flow of W = ∇s/|∇s|² to label dn (s x); inverse upMap.
- QS/Lib/SmoothFlowBand.lean (general ODE): IsSolIcc, timeMap, exists_solIcc_of_compact (global
  existence on compact bands), contDiffAt_timeMap (smooth time map, via M198's flow_smooth).
