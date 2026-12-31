import assert from "node:assert/strict";
import { test } from "node:test";
import * as fc from "fast-check";
import { drink, FULL_HEALTH } from "./potion.js";

const points = fc.integer({ min: 0, max: FULL_HEALTH });

test("one example", () => {
  assert.equal(drink(50, 20), 70);
});

test("never past full health", async () => {
  const neverPastFull = fc.property(points, points, (health, potion) => {
    assert.ok(drink(health, potion) <= FULL_HEALTH);
  });
  await fc.assert(neverPastFull);
});

test("a potion never hurts", async () => {
  const neverHurts = fc.property(points, points, (health, potion) => {
    assert.ok(drink(health, potion) >= health);
  });
  await fc.assert(neverHurts);
});
