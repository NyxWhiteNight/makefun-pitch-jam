#!/usr/bin/env python3
"""False Atlas — a four-line game pitch for the Hundred-Play Pitch Jam.

Writes the pitch (exactly four lines: Name, Hook, Core loop, Why replay)
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
"""
import os

PITCH = """Name: False Atlas
Hook: Destroy invading armies without firing a shot by forging the battle maps they march from.
Core loop: Lay tracing parchment over real terrain, erase a bridge, sketch a fake pass over a cliff, and watch scouts copy your map as enemy columns march into the drop\u2014then burn the proof before a survivor reaches camp.
Why replay: Every war remixes the valley, three rival generals' scouting habits, and a rumor web where lies fed to one army get stolen by another; push your shrinking Credibility meter to beat five-minute daily seeded wars with fewer ink strokes."""

def main():
    # The contest gate requires exactly four lines and at most 800 characters.
    lines = PITCH.splitlines()
    assert len(lines) == 4, f"pitch must be exactly 4 lines, got {len(lines)}"
    assert len(PITCH) <= 800, f"pitch must be at most 800 chars, got {len(PITCH)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    print(PITCH)

if __name__ == "__main__":
    main()
