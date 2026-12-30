import argparse
from pathlib import Path

from .report import totals


def main():
    parser = argparse.ArgumentParser(description="Summarize a CSV expense ledger")
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    with args.file.open(encoding="utf-8-sig", newline="") as stream:
        report = totals(stream)
    for category, amount in sorted(report.items()):
        print(f"{category}: {amount:.2f}")


if __name__ == "__main__":
    main()
