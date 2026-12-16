#!/usr/bin/env python3
"""Write one calm 3 A.M. outage status line to /output/entry.txt."""

import os

# Stage one: a long, over-explained draft I talked myself out of shipping.
DRAFT = (
    "Good morning, or possibly good night, depending on where you are reading "
    "this: at around three in the morning our production system stopped "
    "responding, the dashboards lit up like a pinball machine, and the "
    "on-call team was woken up to investigate; please rest assured that "
    "nothing you saved with us has been lost or damaged, because the part "
    "that stores your data is behaving, it is only the part that serves "
    "pages that has decided to take an unscheduled nap, and we are "
    "patiently negotiating with it while wearing sleepwear."
)

# Stage two, trimmed for someone reading through one open eye: the
# outage first, the reassurance second, the human on the case last.
# Each fragment below is one beat, so a quick scan of the source
# mirrors how the finished line is meant to be read. Nothing here
# claims a fix yet, because none has landed.
FINAL = (
    "3 A.M. update: "
    "production is down, "
    "your data is safe, "
    "and our database is losing an argument "
    "to an engineer in pajamas. "
    "We're on it."
)


def main() -> None:
    assert 1 <= len(FINAL) <= 140, f"length {len(FINAL)} outside 1-140"
    assert "\n" not in FINAL and "\r" not in FINAL, "must be a single line"

    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(FINAL + "\n")
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(FINAL + "\n")

    print(FINAL)
    print(len(FINAL))


if __name__ == "__main__":
    main()
