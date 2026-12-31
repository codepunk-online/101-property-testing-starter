from hypothesis import given
from hypothesis import strategies as st

from potion import FULL_HEALTH, drink

points = st.integers(min_value=0, max_value=FULL_HEALTH)


def test_one_example():
    """The test most of us write. It passes, bug and all."""
    assert drink(50, 20) == 70


@given(health=points, potion=points)
def test_never_past_full(health, potion):
    """The rule. It fails until you fix drink()."""
    assert drink(health, potion) <= FULL_HEALTH


@given(health=points, potion=points)
def test_a_potion_never_hurts(health, potion):
    """The other half. Try `return 0` in drink() with and without this one."""
    assert drink(health, potion) >= health
