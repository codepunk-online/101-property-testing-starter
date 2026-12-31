FULL_HEALTH = 100


def drink(health: int, potion: int) -> int:
    """Drink a potion. There's a bug in here, on purpose."""
    return health + potion
