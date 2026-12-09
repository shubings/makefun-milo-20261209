"""Scene-Locked: The Milo Animation Formula — make.fun entry.
Competition: u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d
Writes the animation formula to entry.txt.
"""

from os import environ
from pathlib import Path

# Three locks pasted verbatim into every scene prompt; only the scene
# line changes, so character, look and sound cannot drift. The text
# is compressed to fit the 1000-character gate.
ENTRY_TEXT = """MILO FORMULA — 3 locks verbatim in every prompt; only the scene line changes.
LOCK 1 CHARACTER: "Milo, orange tabby, cream muzzle/belly, 3 forehead stripes, big amber eyes, pink nose, short legs, red collar, brass bell; proportions never change."
LOCK 2 LOOK: "2D storybook animation, teal rainy night, amber lantern light, 24fps, slow dollies, backlit rain, puddle reflections."
LOCK 3 SOUND: "low rain loop, lantern hum rising as it glows, Milo chirps only, one plucked-string motif, always the same."
WORKFLOW: hero still (fixed seed) → frame = hero + scene line → image-to-video 24fps/5s/low motion, negative "shifting stripes, morphing face" → reject drift, redo from that frame → edit, Lock 3 under all, one grade.
SCENES: 1 Street: Milo under awning. 2 Lantern found: hum starts, amber warms fur. 3 Alley: puddles, low tracking. 4 Bridge: glow lights planks. 5 Dawn: rain turns gold, Milo curls by lantern.
RULES: one screen side per scene, cut on movement; amber grows, teal rain constant.
"""


def write_entry() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
