class Shop:
    """Takes gold, gives refunds. There's a bug in here, on purpose."""

    def __init__(self) -> None:
        self.paid = 0
        self.refunded = 0

    def pay(self, gold: int) -> None:
        self.paid += gold

    def refund(self, gold: int) -> bool:
        """Hand gold back, or say no by returning False."""
        if gold > self.paid:
            return False
        self.refunded += gold
        return True
