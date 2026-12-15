"""dejet: compact sql utility for row histogram (python)"""
import sys

def run(args: list[str]) -> int:
    print("dejet: row-histogram ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
