# Working on this repo

This is teaching code. Snippets from it appear on screen, where nobody can hover, scroll up or look
at the imports.

The bugs are the lesson. Don't fix one outside `solutions`. If you change a bug, a test or a name,
change its solution too, then run `python3 scripts/check.py`.

## Code conventions

1. Every warning fails the build. A warning nobody acts on hides the next one.
2. One formatter for each language, pinned to an exact version. Layout is not a conversation.
3. A snippet must stand alone. Prefer the form that survives being torn out.
4. A line should read as a sentence. Name things for what they hold. No single letters.
5. Name what you'd otherwise repeat. A call made twice in one function becomes a local.
6. Limits are set where the code already is, then held. Over a limit, split it and name the pieces.
7. A lint earns its place by finding something worth fixing. The reason goes beside the rule.
8. Types go on the code, so a snippet reads without an editor. Tests leave them off, because
   `@given` already says what each input is.
9. A test's name is the rule it checks.
10. Commits follow Conventional Commits and 50/72: `type(scope): subject`, imperative and lower
    case, then a body that says why.

| Language | Formatter | Linter |
| --- | --- | --- |
| Python | Ruff | Ruff |
| JavaScript | Biome | Biome |
| Rust | rustfmt | Clippy |
