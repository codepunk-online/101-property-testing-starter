def split_bill(pence: int, people: int) -> list[int]:
    """Split a bill into one share each. The first few people pay the odd pennies."""
    share, odd_pennies = divmod(pence, people)
    return [share + 1] * odd_pennies + [share] * (people - odd_pennies)
