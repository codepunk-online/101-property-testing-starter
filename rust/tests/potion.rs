use proptastic::{for_all, integers};
use starter::{FULL_HEALTH, drink};

/// The test most of us write. It passes, bug and all.
#[test]
fn one_example() {
    assert_eq!(drink(50, 20), 70);
}

/// The rule. It fails until you fix `drink`.
#[proptastic::property]
#[test]
fn never_past_full() {
    let points = integers::<u64>().at_most(FULL_HEALTH);
    for_all((points.clone(), points))
        .check(|(health, potion)| assert!(drink(health, potion) <= FULL_HEALTH));
}

/// The other half. Try returning 0 from `drink` with and without this one.
#[proptastic::property]
#[test]
fn a_potion_never_hurts() {
    let points = integers::<u64>().at_most(FULL_HEALTH);
    for_all((points.clone(), points))
        .check(|(health, potion)| assert!(drink(health, potion) >= health));
}
