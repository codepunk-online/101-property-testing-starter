from hypothesis import given
from hypothesis import strategies as st

from bill import split_bill


def test_one_example():
    """Ten pounds between four people. It passes, bug and all."""
    assert split_bill(1000, 4) == [250, 250, 250, 250]


@given(pence=st.integers(0, 100_000), people=st.integers(1, 20))
def test_nothing_goes_missing(pence, people):
    """The rule. The shares add up to the bill."""
    shares = split_bill(pence, people)
    assert sum(shares) == pence
