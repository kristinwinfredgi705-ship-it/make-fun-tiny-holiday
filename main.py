"""Name a Tiny Holiday for Today.

Writes one tiny invented holiday to /output/entry.txt, as the
competition rules require. The text is fixed and deterministic:
a crisp holiday name plus one concrete, do-it-today celebration,
kept inside the 140-character gate by an explicit check below.

Revision note: the first draft (a borrowed patch of sun) was warm
but generic. This version gives the holiday a specific little
hero everyone already owns -- the sock whose mate vanished in
the wash -- and a punchline that reframes it instead of
explaining the joke.
"""

import os

NAME = "Odd Sock Day"
CELEBRATION = (
    "wear the sock whose mate vanished in the wash"
    "—today it isn't laundry's failure, it's the guest of honor."
)

HOLIDAY = f"{NAME}: {CELEBRATION}"


def check(text: str) -> str:
    """Enforce the gate locally: 1-140 characters, not only space."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} characters, over the 140 gate")
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(check(HOLIDAY))


if __name__ == "__main__":
    main()
