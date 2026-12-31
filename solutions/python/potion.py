FULL_HEALTH = 100


def drink(health: int, potion: int) -> int:
    """Drink a potion, and stop at full health."""
    return min(health + potion, FULL_HEALTH)
