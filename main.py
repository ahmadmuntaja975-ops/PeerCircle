"""Generate round-robin peer review pairs with byes for odd class sizes."""
import argparse
import json
from pathlib import Path
def analyze(students):
    if len(students) < 2 or len(set(students)) != len(students):
        raise ValueError("Distinct students required")
    ring = students + [None] * (len(students) % 2)
    rounds = []
    for _ in range(len(ring) - 1):
        pairs, bye = [], None
        for a, b in zip(ring[:len(ring)//2], reversed(ring)):
            if None in (a, b):
                bye = b if a is None else a
            else:
                pairs.append([a, b])
        rounds.append(dict(pairs=pairs, bye=bye))
        ring = [ring[0], ring[-1], *ring[1:-1]]
    return rounds


EXAMPLE = {'students': ['A', 'B', 'C', 'D', 'E']}


def self_test():
    output = analyze(**EXAMPLE)
    if not (len(output) == 5 and len({tuple(sorted(p)) for r in output for p in r["pairs"]}) == 10):
        raise AssertionError(output)
    print("Reference case passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Input JSON file")
    parser.add_argument("--test", action="store_true", help="Check reference case")
    parser.add_argument("--example", action="store_true", help="Print example input")
    args = parser.parse_args()
    if args.test:
        return self_test()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8")) if args.file else EXAMPLE
        value = data if args.example else analyze(**data)
        print(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
