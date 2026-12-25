import RNT.V2.Examples.AffineResponse
import RNT.V2.Oracle.ExactChain4

/-!
# Oracle-centered response systems

These named systems connect the exact rational four-site response oracle to the
native categorical carrier.  Their observable functors remain constant; the
nontrivial content is the certified affine flow on the complete response state.
-/

noncomputable section

namespace RNT.V2

/-- The scalar oracle observable used as the center of the public real flow. -/
def certifiedAffineResponseSystem : ForwardSystem ℕ ℝ (FGModuleCat ℂ) :=
  affineResponseSystem Oracle.certifiedScalarCenter

/-- The native carrier as a coherent invariant of the full exact response flow. -/
def exactResponseCarrierInvariant :
    LaxInvariant Oracle.exactResponseFlow (FGModuleCat ℂ) :=
  constantLaxInvariant Oracle.exactResponseFlow responseVector

/-- The complete seven-channel exact oracle as a nontrivial forward system. -/
def exactResponseCarrierSystem :
    ForwardSystem ℕ Oracle.ExactResponseState (FGModuleCat ℂ) where
  flow := Oracle.exactResponseFlow
  invariant := exactResponseCarrierInvariant

end RNT.V2
