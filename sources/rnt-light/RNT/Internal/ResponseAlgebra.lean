import Mathlib.Algebra.Algebra.Basic
import Mathlib.Data.Complex.Basic
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Ring

/-!
# Internal seven-coordinate response algebra

This file is the minimal concrete carrier used by the proved RNT response
calculus.  It replaces the pre-audit exploratory algebra stack with one
self-contained implementation of

`C[eps1, eps2, theta] / (eps1^2, eps2^2, theta^2, eps1*eps2*theta)`.

The historical `RNT.Algebra` names are retained so the proved theorem
statements do not change merely because their implementation moved.  This is
an internal dependency of the canonical `RNT` root, not a legacy API root.
-/

namespace RNT.Algebra

/-- The seven monomials surviving in the response-algebra quotient. -/
inductive NilpotentDGBasis
  /-- The constant monomial. -/
  | one
  /-- The first response generator. -/
  | eps1
  /-- The second response generator. -/
  | eps2
  /-- The weighted response generator. -/
  | theta
  /-- The pairwise product of the first two generators. -/
  | eps1eps2
  /-- The pairwise product of the first and weighted generators. -/
  | eps1theta
  /-- The pairwise product of the second and weighted generators. -/
  | eps2theta
  deriving DecidableEq

instance : Fintype NilpotentDGBasis where
  elems := {
    NilpotentDGBasis.one,
    NilpotentDGBasis.eps1,
    NilpotentDGBasis.eps2,
    NilpotentDGBasis.theta,
    NilpotentDGBasis.eps1eps2,
    NilpotentDGBasis.eps1theta,
    NilpotentDGBasis.eps2theta
  }
  complete := fun x => by
    cases x <;> simp [Finset.mem_insert, Finset.mem_singleton]

/-- Historical RNT weights of the seven basis monomials. -/
def NilpotentDGBasis.degree : NilpotentDGBasis -> Nat
  | .one => 0
  | .eps1 | .eps2 => 1
  | .theta | .eps1eps2 => 2
  | .eps1theta | .eps2theta => 3

/-- Coordinate realization of the seven-dimensional response algebra. -/
def BasisAlgebra := NilpotentDGBasis -> Complex

namespace BasisAlgebra

/-- Coordinatewise addition on the response carrier. -/
def add (a b : BasisAlgebra) : BasisAlgebra := fun i => a i + b i

/-- Complex scalar multiplication on the response carrier. -/
def smul (c : Complex) (a : BasisAlgebra) : BasisAlgebra := fun i => c * a i

/-- Coordinatewise additive negation on the response carrier. -/
def neg (a : BasisAlgebra) : BasisAlgebra := fun i => -a i

/-- The zero response vector. -/
def zero : BasisAlgebra := fun _ => 0

/-- The multiplicative unit, supported on the constant monomial. -/
def one : BasisAlgebra := fun i => if i = .one then 1 else 0

/-- Multiplication induced by the defining quotient relations. -/
def mul (a b : BasisAlgebra) : BasisAlgebra := fun i =>
  match i with
  | .one => a .one * b .one
  | .eps1 => a .one * b .eps1 + a .eps1 * b .one
  | .eps2 => a .one * b .eps2 + a .eps2 * b .one
  | .theta => a .one * b .theta + a .theta * b .one
  | .eps1eps2 =>
      a .one * b .eps1eps2 + a .eps1eps2 * b .one +
        a .eps1 * b .eps2 + a .eps2 * b .eps1
  | .eps1theta =>
      a .one * b .eps1theta + a .eps1theta * b .one +
        a .eps1 * b .theta + a .theta * b .eps1
  | .eps2theta =>
      a .one * b .eps2theta + a .eps2theta * b .one +
        a .eps2 * b .theta + a .theta * b .eps2

/-- The coordinate vector for one basis monomial. -/
def basis (b : NilpotentDGBasis) : BasisAlgebra :=
  fun i => if b = i then 1 else 0

@[ext] theorem ext {f g : BasisAlgebra} (h : forall i, f i = g i) : f = g :=
  funext h

/-- Natural-number scalar multiplication used by the additive instance. -/
def natsmulRec : Nat -> BasisAlgebra -> BasisAlgebra
  | 0, _ => zero
  | n + 1, a => add a (natsmulRec n a)

instance instAdd : Add BasisAlgebra := ⟨add⟩
instance instMul : Mul BasisAlgebra := ⟨mul⟩
instance instZero : Zero BasisAlgebra := ⟨zero⟩
instance instOne : One BasisAlgebra := ⟨one⟩
instance instNeg : Neg BasisAlgebra := ⟨neg⟩
instance instSMulComplex : SMul Complex BasisAlgebra := ⟨smul⟩

private theorem one_mul_impl (a : BasisAlgebra) : mul one a = a := by
  ext i
  cases i <;> simp [mul, one]

private theorem mul_one_impl (a : BasisAlgebra) : mul a one = a := by
  ext i
  cases i <;> simp [mul, one]

private theorem mul_assoc_impl (a b c : BasisAlgebra) :
    mul (mul a b) c = mul a (mul b c) := by
  ext i
  cases i <;> dsimp [mul] <;> ring

instance instMonoid : Monoid BasisAlgebra where
  mul := mul
  mul_assoc := mul_assoc_impl
  one := one
  one_mul := one_mul_impl
  mul_one := mul_one_impl

private theorem left_distrib_impl (a b c : BasisAlgebra) :
    mul a (add b c) = add (mul a b) (mul a c) := by
  ext i
  cases i <;> dsimp only [mul, add] <;> ring

private theorem right_distrib_impl (a b c : BasisAlgebra) :
    mul (add a b) c = add (mul a c) (mul b c) := by
  ext i
  cases i <;> dsimp only [mul, add] <;> ring

private theorem add_assoc_impl (a b c : BasisAlgebra) :
    add (add a b) c = add a (add b c) := by
  ext i
  exact add_assoc (a i) (b i) (c i)

private theorem zero_add_impl (a : BasisAlgebra) : add zero a = a := by
  ext i
  exact zero_add (a i)

private theorem add_zero_impl (a : BasisAlgebra) : add a zero = a := by
  ext i
  exact add_zero (a i)

private theorem add_comm_impl (a b : BasisAlgebra) : add a b = add b a := by
  ext i
  exact add_comm (a i) (b i)

instance instAddCommMonoid : AddCommMonoid BasisAlgebra where
  add := add
  add_assoc := add_assoc_impl
  zero := zero
  zero_add := zero_add_impl
  add_zero := add_zero_impl
  add_comm := add_comm_impl
  nsmul := natsmulRec
  nsmul_zero := by intro a; rfl
  nsmul_succ := by
    intro n a
    exact add_comm_impl a (natsmulRec n a)

instance instSub : Sub BasisAlgebra where
  sub a b := add a (neg b)

/-- Integer scalar multiplication used by the additive-group instance. -/
def zsmulRec : Int -> BasisAlgebra -> BasisAlgebra
  | .ofNat n, a => natsmulRec n a
  | .negSucc n, a => neg (natsmulRec (n + 1) a)

instance instSMulInt : SMul Int BasisAlgebra := ⟨zsmulRec⟩

instance instSubNegMonoid : SubNegMonoid BasisAlgebra where
  toAddMonoid := instAddCommMonoid.toAddMonoid
  toNeg := instNeg
  toSub := instSub
  sub_eq_add_neg := by
    intro a b
    apply ext
    intro i
    rfl
  zsmul := zsmulRec
  zsmul_zero' := by
    intro a
    apply ext
    intro i
    rfl
  zsmul_succ' := by
    intro n a
    apply ext
    intro i
    exact add_comm (a i) ((natsmulRec n a) i)
  zsmul_neg' := by
    intro n a
    unfold zsmulRec
    rfl

instance instAddGroup : AddGroup BasisAlgebra where
  toSubNegMonoid := instSubNegMonoid
  neg_add_cancel := by
    intro a
    apply ext
    intro i
    dsimp only [add, neg, zero]
    exact neg_add_cancel (a i)

instance instAddCommGroup : AddCommGroup BasisAlgebra where
  toAddGroup := instAddGroup
  add_comm := add_comm_impl

private theorem zero_mul_impl (a : BasisAlgebra) : mul zero a = zero := by
  ext i
  cases i <;> simp [mul, zero]

private theorem mul_zero_impl (a : BasisAlgebra) : mul a zero = zero := by
  ext i
  cases i <;> simp [mul, zero]

instance instRing : Ring BasisAlgebra where
  toMonoid := instMonoid
  toAddCommGroup := instAddCommGroup
  mul_zero := mul_zero_impl
  zero_mul := zero_mul_impl
  left_distrib := left_distrib_impl
  right_distrib := right_distrib_impl

instance instAlgebra : Algebra Complex BasisAlgebra where
  algebraMap := {
    toFun := fun c => fun i => c * (if i = .one then 1 else 0)
    map_one' := by
      ext i
      show (fun i => (1 : Complex) * (if i = .one then 1 else 0)) i = one i
      unfold one
      cases i <;> simp
    map_mul' := by
      intro c d
      ext i
      show (fun i => (c * d) * (if i = .one then 1 else 0)) i =
        mul (fun i => c * (if i = .one then 1 else 0))
          (fun i => d * (if i = .one then 1 else 0)) i
      unfold mul
      cases i <;> simp [mul_assoc]
    map_zero' := by
      ext i
      show (fun i => (0 : Complex) * (if i = .one then 1 else 0)) i = zero i
      unfold zero
      cases i <;> simp
    map_add' := by
      intro c d
      ext i
      show (fun i => (c + d) * (if i = .one then 1 else 0)) i =
        add (fun i => c * (if i = .one then 1 else 0))
          (fun i => d * (if i = .one then 1 else 0)) i
      unfold add
      cases i <;> simp [add_mul]
  }
  commutes' := by
    intro c a
    ext i
    show mul (fun i => c * (if i = .one then 1 else 0)) a i =
      mul a (fun i => c * (if i = .one then 1 else 0)) i
    unfold mul
    cases i <;> simp [mul_comm]
  smul_def' := by
    intro c a
    ext i
    show smul c a i = mul (fun i => c * (if i = .one then 1 else 0)) a i
    unfold smul mul
    cases i <;> simp [mul_comm]

/-- The basis has exactly seven coordinates. -/
theorem basis_cardinality : Fintype.card NilpotentDGBasis = 7 := by
  decide

@[simp] theorem basis_apply_same (b : NilpotentDGBasis) : basis b b = 1 := by
  simp [basis]

@[simp] theorem basis_apply_diff {b c : NilpotentDGBasis} (h : b ≠ c) :
    basis b c = 0 := by
  simp [basis, h]

theorem eps1_sq_is_zero : mul (basis .eps1) (basis .eps1) = zero := by
  ext i
  cases i <;> simp [mul, basis, zero]

theorem eps2_sq_is_zero : mul (basis .eps2) (basis .eps2) = zero := by
  ext i
  cases i <;> simp [mul, basis, zero]

theorem theta_sq_is_zero : mul (basis .theta) (basis .theta) = zero := by
  ext i
  cases i <;> simp [mul, basis, zero]

theorem eps1_eps2_commutes :
    mul (basis .eps1) (basis .eps2) = mul (basis .eps2) (basis .eps1) := by
  ext i
  cases i <;> simp [mul, basis]

theorem eps1_theta_commutes :
    mul (basis .eps1) (basis .theta) = mul (basis .theta) (basis .eps1) := by
  ext i
  cases i <;> simp [mul, basis]

theorem eps2_theta_commutes :
    mul (basis .eps2) (basis .theta) = mul (basis .theta) (basis .eps2) := by
  ext i
  cases i <;> simp [mul, basis]

theorem basis_eps1eps2_is_prod :
    basis .eps1eps2 = mul (basis .eps1) (basis .eps2) := by
  ext i
  cases i <;> simp [mul, basis]

theorem basis_eps1theta_is_prod :
    basis .eps1theta = mul (basis .eps1) (basis .theta) := by
  ext i
  cases i <;> simp [mul, basis]

theorem basis_eps2theta_is_prod :
    basis .eps2theta = mul (basis .eps2) (basis .theta) := by
  ext i
  cases i <;> simp [mul, basis]

theorem eps1eps2theta_is_zero :
    mul (mul (basis .eps1) (basis .eps2)) (basis .theta) = zero := by
  ext i
  cases i <;> simp [mul, basis, zero]

/-- Elements with zero response coordinates below order two are exactly linear
combinations of the three order-two basis vectors. -/
theorem decompose_if_low_coords_zero
    (x : BasisAlgebra)
    (h0 : x .one = 0) (h1 : x .eps1 = 0)
    (h2 : x .eps2 = 0) (ht : x .theta = 0) :
    ∃ c12 c1t c2t : Complex,
      x = c12 • basis .eps1eps2 + c1t • basis .eps1theta +
        c2t • basis .eps2theta := by
  refine ⟨x .eps1eps2, x .eps1theta, x .eps2theta, ?_⟩
  ext i
  change x i =
    add
      (add (smul (x .eps1eps2) (basis .eps1eps2))
        (smul (x .eps1theta) (basis .eps1theta)))
      (smul (x .eps2theta) (basis .eps2theta)) i
  cases i <;> simp [add, smul, basis, h0, h1, h2, ht]

end BasisAlgebra

end RNT.Algebra
