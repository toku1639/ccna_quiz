"""Recrop chapter 5 figures. Delegates to fix_ch5_8_figures.py."""
from fix_ch5_8_figures import FINAL, main as _main

CHAPTER = 5
KEYS = {k for k in FINAL if k.startswith("5-")}


def main() -> None:
    # Run full sync (idempotent); chapter filter is by FINAL keys starting with 5-
    _main()


if __name__ == "__main__":
    main()
