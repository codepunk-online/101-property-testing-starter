use proptastic::{Spec, Steps, assume, for_all, integers, spec, steps};
use serde::Serialize;
use starter::Shop;

/// Payments and refunds in any order, each of up to `most_gold`, paying in up to four times that.
fn payments_and_refunds(most_gold: u64) -> Steps<Shop> {
    let some_gold = integers::<u64>().at_least(1).at_most(most_gold);
    let limit = most_gold * 4;
    steps(Shop::default)
        .step("pay", some_gold.clone(), move |shop, gold| {
            assume(shop.paid + gold <= limit);
            shop.pay(gold);
        })
        .step("refund", some_gold, |shop, gold| {
            shop.refund(gold);
        })
        .show()
}

/// The rule, checked after every step.
#[test]
fn never_refund_more_than_was_paid() {
    let refund_desk = payments_and_refunds(100)
        .invariant("never refund more than was paid", |shop| {
            shop.refunded <= shop.paid
        });
    for_all(refund_desk).check();
}

/// The shop's state, named as `models/tla/Shop.tla` names it.
#[derive(Serialize)]
struct ShopState {
    paid: u64,
    refunded: u64,
}

fn shop_spec() -> Spec<Shop> {
    let state_of = |shop: &Shop| ShopState {
        paid: shop.paid,
        refunded: shop.refunded,
    };
    spec("Shop", state_of, |_| true)
}

/// Every step the code takes has to be one the plan allows.
#[test]
fn follows_the_spec() {
    for_all(payments_and_refunds(5)).follows(shop_spec());
}
