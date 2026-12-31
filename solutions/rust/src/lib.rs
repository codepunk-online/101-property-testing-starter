pub const FULL_HEALTH: u64 = 100;

/// Drink a potion, and stop at full health.
pub fn drink(health: u64, potion: u64) -> u64 {
    (health + potion).min(FULL_HEALTH)
}

/// Takes gold, gives refunds, and remembers both.
#[derive(Debug, Default)]
pub struct Shop {
    pub paid: u64,
    pub refunded: u64,
}

impl Shop {
    pub fn pay(&mut self, gold: u64) {
        self.paid += gold;
    }

    /// Hand gold back, or say no by returning `false`.
    pub fn refund(&mut self, gold: u64) -> bool {
        if self.refunded + gold > self.paid {
            return false;
        }
        self.refunded += gold;
        true
    }
}
