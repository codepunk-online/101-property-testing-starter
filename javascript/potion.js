export const FULL_HEALTH = 100;

/** Drink a potion. There's a bug in here, on purpose. */
export function drink(health, potion) {
  return health + potion;
}
