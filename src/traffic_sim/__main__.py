"""Module entrypoint.

This file is executed when you run:

    python -m traffic_sim

It delegates to the real application entrypoint in `traffic_sim.app`.
"""

from .app import main

if __name__ == "__main__":
    # Convert the return value of `main()` into a process exit code.
    raise SystemExit(main())
