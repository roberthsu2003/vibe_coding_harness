"""Replay the teaching patches in an isolated copy. Requires Git and Python 3."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def replay(folder):
    for source in (HERE.parent / "03-grade").glob("*.py"):
        shutil.copy(source, folder)

    def step(name, count, failures=(), errors=()):
        if name:
            options = name.split()
            subprocess.run(["git", "apply", "--no-index", *options[:-1],
                            str(HERE / (options[-1] + ".patch"))], cwd=folder, check=True)
        run = subprocess.run([sys.executable, "-B", "-m", "unittest", "-v"],
                             cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             universal_newlines=True)
        output = run.stdout
        actual = {line.split()[1] for line in output.splitlines()
                  if line.startswith(("FAIL: ", "ERROR: "))}
        if (actual != set(failures + errors) or "Ran %d tests " % count not in output
                or output.count("FAIL: ") != len(failures)
                or output.count("ERROR: ") != len(errors)
                or run.returncode != int(bool(actual)) or (not actual and "OK" not in output)):
            raise RuntimeError(output)
        print(name or "1.0", count, "tests,", len(actual), "expected failures/errors")

    step("", 10)
    plus = ("test_full_score_is_a_plus", "test_ninety_five_is_lowest_a_plus")
    step("11-red", 12, plus)
    step("11-green", 12)
    step("12-red", 15, ("test_order_and_duplicate_names", "test_invalid_score"))
    step("12-green", 15)
    step("13-red", 16, errors=("test_blank_is_not_zero",))
    step("13-green", 16)
    step("14-red", 18, ("test_header_only", "test_csv_round_trip"))
    step("14-green", 18)
    step("regression", 18, plus + ("test_order_and_duplicate_names", "test_csv_round_trip"))
    step("-R regression", 18)
    step("15-refactor", 18)
    step("20-red", 20, errors=("test_two_terms", "test_unknown_term_even_if_empty"))
    step("20-green", 20)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as lab:
        replay(lab)
