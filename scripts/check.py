"""Checks the starter code against itself.

The tests fail on purpose, so a plain test run can't be the build. Instead, two things must hold for
each language: exactly the expected tests fail with the bugs in, and every test passes with the
solutions in. Works on a copy, so your own changes are never touched.

    python3 scripts/check.py python javascript rust
"""

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parent.parent
LEFT_BEHIND = shutil.ignore_patterns(".git", ".venv", ".hypothesis", ".proptastic", "target")


class Suite(NamedTuple):
    command: list[str]
    failed_test: str  # a pattern whose "name" group is the test that failed
    fails_on_purpose: set[str]


SUITES = {
    "python": Suite(
        command=[sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
        failed_test=r"^FAILED (?P<name>\S+)",
        fails_on_purpose={
            "test_bill.py::test_nothing_goes_missing",
            "test_bot.py::test_never_throws_a_game_away",
            "test_potion.py::test_never_past_full",
            "test_shop.py::TestRefundDesk::runTest",
        },
    ),
    "javascript": Suite(
        command=["node", "--test", "--test-reporter=tap"],
        failed_test=r"^not ok \d+ - (?P<name>.+)$",
        fails_on_purpose={"never past full health"},
    ),
    "rust": Suite(
        command=["cargo", "test", "--locked", "--no-fail-fast"],
        failed_test=r"^test (?P<name>\S+) \.\.\. FAILED$",
        fails_on_purpose={
            "never_past_full",
            "never_refund_more_than_was_paid",
            "follows_the_spec",
        },
    ),
}


def failed_tests(suite: Suite, folder: Path) -> set[str]:
    run = subprocess.run(suite.command, cwd=folder, capture_output=True, text=True, check=False)
    failures = re.finditer(suite.failed_test, run.stdout, re.MULTILINE)
    names = {failure["name"] for failure in failures}
    if run.returncode != 0 and not names:
        sys.exit(f"The tests never ran in {folder.name}:\n{run.stdout}\n{run.stderr}")
    return names


def problems_in(language: str, copy: Path) -> list[str]:
    suite = SUITES[language]
    folder = copy / language
    with_bugs = failed_tests(suite, folder)
    solutions = copy / "solutions" / language
    # copyfile leaves the date as now, so Cargo sees a change. The default keeps the old date.
    shutil.copytree(solutions, folder, copy_function=shutil.copyfile, dirs_exist_ok=True)
    with_solutions = failed_tests(suite, folder)

    problems = []
    if with_bugs != suite.fails_on_purpose:
        expected = sorted(suite.fails_on_purpose)
        problems.append(f"{language}: expected {expected} to fail, but got {sorted(with_bugs)}")
    if with_solutions:
        problems.append(f"{language}: still failing when solved: {sorted(with_solutions)}")
    return problems


def main() -> None:
    languages = sys.argv[1:] or list(SUITES)
    with tempfile.TemporaryDirectory() as scratch:
        copy = Path(scratch) / "starter"
        shutil.copytree(ROOT, copy, ignore=LEFT_BEHIND)
        problems = [problem for language in languages for problem in problems_in(language, copy)]
    if problems:
        sys.exit("\n".join(problems))
    print(f"Every bug bites and every solution holds: {', '.join(languages)}")


if __name__ == "__main__":
    main()
