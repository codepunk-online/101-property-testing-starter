def split_bill(pence: int, people: int) -> list[int]:
    """Split a bill into one share each. There's a bug in here, on purpose."""
    share = pence // people
    return [share] * people
