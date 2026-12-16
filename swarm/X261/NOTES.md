STATUS 14:32 | now: requested X261/direct for unsplit R43 and N | since last: LayersQ pilot and direct Low build passed, matched all corrected expressions | next: pole and endpoint checks

Branch X261. Keep the historical generators and verified modules at the base pin for comparison until the new package passes. Preserve X256 PathBase boundary. See BRIEF.md for scope and targets.

Private scratch holds original Transverse modules at 995d776. Direct cluster pin 2e3e3c4 has both trees, target QS.Data.TransverseInvN only. New multipliers.json is the small differential input extracted from X204 correct.identities(). The new generator builds the corrected equations from Disk and these multipliers. X261/scratch/check.py verifies exact equality to all 13 needed rows and derivatives and all multipliers. Use named git commits, then sync using a temporary copy of the clean index as in X204.
