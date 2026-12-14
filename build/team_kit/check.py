"""Run after reviewing both patches. Uses only the Python standard library."""
import importlib.util
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
CASES = (
    ("empty day", [], 0),
    ("one session", [(5, 9)], 4),
    ("unsorted with a gap", [(20, 21), (1, 3)], 3),
    ("touching and zero length", [(0, 10), (10, 11), (8, 8)], 11),
    ("partial overlap", [(8, 20), (0, 10)], 20),
    ("duplicate", [(7, 14), (7, 14)], 7),
    ("nested sessions", [(0, 1440), (9, 10), (8, 13)], 1440),
    ("bridge across two sessions", [(12, 16), (1, 6), (5, 13), (18, 20)], 17),
)


def check(folder):
    spec = importlib.util.spec_from_file_location("usage", ROOT / folder / "usage.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    passed = 0
    for name, sessions, expected in CASES:
        original = list(sessions)
        try:
            got = module.billable_minutes(original)
            if original != sessions:
                print("FAIL", name, "changed the input")
            elif type(got) is not int or got != expected:
                print("FAIL", name, "expected", expected, "got", repr(got))
            else:
                print("PASS", name)
                passed += 1
        except Exception as error:
            print("FAIL", name, repr(error))
    print(f"{folder} scored {passed}/{len(CASES)}")
    return passed == len(CASES)


if __name__ == "__main__":
    if sys.argv[1:] not in (["claude"], ["codex"]):
        sys.exit("Run python3 check.py claude or python3 check.py codex")
    sys.exit(0 if check(sys.argv[1]) else 1)
