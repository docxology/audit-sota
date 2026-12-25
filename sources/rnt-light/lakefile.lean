import Lake
open Lake DSL

package RNT where
  testDriver := "RNTTest"
  lintDriver := "lint_all"

-- Main library as default target
@[default_target]
lean_lib RNT where
  roots := #[`RNT, `RNT.V2]
  -- Add strict compiler settings
  leanOptions := #[
    ⟨`autoImplicit, false⟩,
    ⟨`diagnostics, false⟩,
    ⟨`linter.all, true⟩,
    ⟨`warningAsError, true⟩,
    -- Disable linters unnecessary for theoretical work
    ⟨`linter.upstreamableDecl, false⟩,
    ⟨`linter.minImports, false⟩,
    ⟨`linter.ppRoundtrip, false⟩,
    ⟨`linter.style.refine, false⟩,
    -- Disable heartbeat information (linters, not trace!)
    ⟨`linter.countHeartbeats, false⟩,
    ⟨`linter.countHeartbeatsApprox, false⟩,
    ⟨`linter.flexible, false⟩
  ]

/-- Compile-time regression tests for the public theorem surface. -/
lean_lib RNTTest where
  roots := #[`RNTTest]
  leanOptions := #[
    ⟨`autoImplicit, false⟩,
    ⟨`warningAsError, true⟩
  ]

-- Add Mathlib
require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git"

-- Add Batteries according to official documentation
require "leanprover-community" / "batteries" @ git "main"

-- Executable for checking dependencies
lean_exe check_all where
  root := `Main
  leanOptions := #[
    ⟨`autoImplicit, false⟩,
    ⟨`warningAsError, true⟩
  ]

/-- Executable lint driver. Its root contains the checked `#lint` declarations. -/
lean_exe lint_all where
  root := `RNTLint
  leanOptions := #[
    ⟨`autoImplicit, false⟩,
    ⟨`warningAsError, true⟩
  ]
