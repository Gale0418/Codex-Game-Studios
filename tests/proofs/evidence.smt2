; z3 tests/proofs/evidence.smt2
; Each pair must be sat (reachable assumptions), then unsat (no counterexample).
; Models the accounting and file limits in swarm_runner.py and key insertion in
; skill_update.py. The tests exercise the parser, subprocesses and case folding.
(set-logic QF_AUFLIA)
(define-fun min2 ((x Int) (y Int)) Int (ite (< x y) x y))

; The empty prefix has one count of zero per outcome. One classified case
; increments exactly one of pass, fail, error, timeout or not_run.
(declare-const n Int)
(declare-const p Int)
(declare-const f Int)
(declare-const e Int)
(declare-const t Int)
(declare-const u Int)
(declare-const kind Int)
(define-fun inc ((k Int)) Int (ite (= k kind) 1 0))
(push)
(assert (and (<= 0 p) (<= 0 f) (<= 0 e) (<= 0 t) (<= 0 u)
             (= n (+ p f e t u)) (<= 0 kind) (< kind 5)))
(check-sat)
(assert (not (and
  (= (+ n 1) (+ p (inc 0) f (inc 1) e (inc 2) t (inc 3) u (inc 4)))
  (= (= (+ p (inc 0)) (+ n 1)) (and (= p n) (= kind 0)))
  (= (= p n) (= (+ f e t u) 0)))))
(check-sat)
(pop)

; Strict JSON booleans are checked first. For distinct required keys, any
; omitted key or false check prevents success. Extra false checks count too.
(declare-const required Int)
(declare-const present Int)
(declare-const good Int)
(declare-const extraFalse Int)
(push)
(assert (and (> required 0) (<= 0 good) (<= good present) (<= present required) (>= extraFalse 0)))
(check-sat)
(assert (not (= (and (= present required) (= (+ (- present good) extraFalse) 0))
                (and (= good required) (= extraFalse 0)))))
(check-sat)
(pop)

; With the adapter stopped and no other writers, stdout gets first claim on
; the joint budget. Truncation is exact and cannot erase an overrun verdict.
(declare-const cap Int)
(declare-const out Int)
(declare-const err Int)
(define-fun a () Int (min2 cap out))
(define-fun b () Int (min2 (- cap a) err))
(push)
(assert (and (>= cap 0) (>= out 0) (>= err 0)))
(check-sat)
(assert (not (and (= (+ a b) (min2 cap (+ out err)))
                  (= (or (> out cap) (> err (- cap a))) (> (+ out err) cap))
                  (<= 0 a) (<= 0 b) (<= a out) (<= b err))))
(check-sat)
(pop)

; Integer identities stand for equality classes of already case-folded keys.
; Starting with the receipt reserved, insertion preserves every membership
; fact and the new key cannot pass the next duplicate check.
(declare-const seen (Array Int Bool))
(declare-const key Int)
(declare-const other Int)
(declare-const reserved Int)
(define-fun next () (Array Int Bool) (store seen key true))
(push)
(assert (and (select seen reserved) (not (select seen key))))
(check-sat)
(assert (not (and (distinct reserved key) (select next reserved)
                  (select next key) (= (select next other) (or (select seen other) (= key other))))))
(check-sat)
(pop)
