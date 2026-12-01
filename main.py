"""The Dinner Table Argument Line: an unpopular food opinion, served hot."""

import os

ENTRY = "Ketchup on steak isn't a crime — the real crime is a steak so bland it needs rescuing, served by people who think salt is a personality trait."
LIMIT = 180

def run():
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)

if __name__ == "__main__":
    run()

# The judge reads /output/entry.txt; nothing else leaves this repo.
