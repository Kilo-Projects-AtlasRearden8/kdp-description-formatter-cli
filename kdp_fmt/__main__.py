"""Allow ``python3 -m kdp_fmt`` invocation."""

import sys

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
