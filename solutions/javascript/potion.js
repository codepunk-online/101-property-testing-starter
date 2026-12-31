export const FULL_HEALTH = 100;

/** Drink a potion, and stop at full health. */
export function drink(health, potion) {
  return Math.min(health + potion, FULL_HEALTH);
}
