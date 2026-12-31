---- MODULE Shop ----
EXTENDS Naturals

CONSTANTS Most, Limit
VARIABLES paid, refunded

Init == paid = 0 /\ refunded = 0

Pay(gold) ==
  /\ paid + gold <= Limit
  /\ paid' = paid + gold
  /\ UNCHANGED refunded

Refund(gold) ==
  /\ refunded + gold <= paid
  /\ refunded' = refunded + gold
  /\ UNCHANGED paid

Next == \E gold \in 1..Most : Pay(gold) \/ Refund(gold)

NeverMoreThanPaid == refunded <= paid
====
