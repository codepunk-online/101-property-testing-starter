from hypothesis import given
from hypothesis import strategies as st
from hypothesis.stateful import RuleBasedStateMachine, invariant, rule

from shop import Shop

some_gold = st.integers(min_value=1, max_value=100)


@given(paid=some_gold, asked=some_gold)
def test_one_refund(paid, asked):
    """One payment, one refund. It passes, because there's nothing to forget yet."""
    shop = Shop()
    shop.pay(paid)
    assert shop.refund(asked) == (asked <= paid)


class RefundDesk(RuleBasedStateMachine):
    """Random payments and refunds, in any order. The rule is checked after every step."""

    def __init__(self):
        super().__init__()
        self.shop = Shop()

    @rule(gold=some_gold)
    def pay(self, gold):
        self.shop.pay(gold)

    @rule(gold=some_gold)
    def refund(self, gold):
        self.shop.refund(gold)

    @invariant()
    def never_refund_more_than_was_paid(self):
        assert self.shop.refunded <= self.shop.paid


TestRefundDesk = RefundDesk.TestCase
