# Pocket Ledger

Pocket Ledger groups CSV expenses by category. It uses Python 3.11+ and the standard library.

Run from the repository root.

    python -m ledger data/example.csv
    python -m unittest discover -v

Optional linting uses the Ruff version pinned in requirements-dev.txt.

    ruff check .

## Contributing

Work on a separate branch per issue. Include regression tests for behavior changes.
Run the full test suite before opening a pull request against main.
