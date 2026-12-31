<img src=".github/icon.png" width="96" height="96" alt="101">

# Property testing starter

The code from the Codepunk Online video on property testing. **Every bug in here is on purpose, so
some tests fail until you fix them.** Pick one, run it, read what it hands you, fix it.

You don't need every language. Start with the one you know. If you don't know any, start with
Python.

| The rule | What breaks it | Python | JavaScript | Rust |
| --- | --- | --- | --- | --- |
| You never go past full health | Health 1, potion 100 | `potion.py` | `potion.js` | `src/lib.rs` |
| Nothing goes missing when you split a bill | 1 penny, 2 people | `bill.py` | | |
| Never refund more than was paid | Pay 1, refund 1, refund 1 | `shop.py` | | `src/lib.rs` |
| Never throw away a noughts and crosses game | A board with one square to block | `bot.py` | | |

## Python, with Hypothesis

```sh
cd python
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
pytest
```

`bot.py` is a Python copy of a bug from a real project of ours.

## JavaScript, with fast-check

```sh
cd javascript
npm install
npm test
```

## Rust, with proptastic

```sh
cd rust
cargo test --no-fail-fast
```

The refund desk is checked twice: against its rule, then against a plan written in TLA+
(`models/tla/Shop.tla`). `Shop.dot` is every state of that plan, already worked out, so you don't
need Java.

New to TLA+? Leslie Lamport, who invented it, has a
[video course](https://lamport.azurewebsites.net/video/videos.html).

## Blood

`blood/main.blood` is the potion in Blood, where property testing is built in. Blood is pre-alpha,
so this may need changing by the time you read it. It was last run on version 0.0.26, and the checks
in this repo don't cover it.

## Try this

1. Change `drink` so it always gives back 0. Which tests notice, and which don't?
2. In `bot.py`, a draw scores the same as a loss. What should it score?
3. Write one rule for something you've built. Plain English first.

Stuck? The fixes are in `solutions`. Have a go first.

## Other languages

Java, Kotlin and Swift have [proptastic](https://docs.proptastic.io/). Haskell has
[QuickCheck](https://hackage.haskell.org/package/QuickCheck), where it started.
