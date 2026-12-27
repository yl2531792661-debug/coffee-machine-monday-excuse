"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday.

Angles drafted:
1. Monday? I brewed all weekend for your guests. I am not slow, I am pacing myself like the only adult in this kitchen.
2. I am not slow; I am staging a Monday protest until someone descales me, refills my beans, and stops calling the kettle 'the fast one'.
3. It is Monday. Even the coffee needs coffee. Give me ten minutes and lower your expectations.

Winner: Angle 2. The protest has concrete demands — descale, beans — and the kettle rivalry is the detail that lands.
"""

import os
from pathlib import Path

ENTRY = "I am not slow; I am staging a Monday protest until someone descales me, refills my beans, and stops calling the kettle 'the fast one'."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1 to 160 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "Monday protest" in ENTRY and "descales" in ENTRY, "excuse must keep the protest and the descale demand"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()

# Final note: it is not slowness, it is a Monday protest with three
# demands - descale, beans, and respect over the kettle.
