"""Lock the Character, Lock the Look — entry for make.fun.

Writes one reusable AI video formula (at most 1000 characters) that
keeps an animated character looking identical across every shot, to
/output/entry.txt, where the bounty judge reads it.

The formula locks an original Indonesian character — Nara, 7, orange
raincoat, brass lantern — with a five-part system: a character bible
plus an anchor string pasted into every prompt, a fixed shot
template, continuity rules (fixed seed per scene, reference image
always attached, end-frame of shot N becomes start-frame of N+1), a
single locked TTS voice, and a QC pass that compares face, hair and
outfit against the bible. The fix rule: anchors never bend, shots do.
"""

import os
from pathlib import Path

FORMULA = "LOCK-LOOK FORMULA — NARA, 7, orange raincoat, brass lantern. 1) BIBLE: one reference sheet (front/side/back, 6 expressions, 3 poses) + anchor string pasted into every prompt: 'Nara, 7yo girl, bob haircut, orange raincoat, brass lantern, flat 2D storybook, warm palette #F4A259/#2A9D8F'. 2) SHOT TEMPLATE: [anchor] + [action] + [camera: wide/medium/close] + [lighting] + [background plate ID] + negative: 'no extra fingers, no outfit change, no new props'. 3) CONTINUITY: fixed seed per scene, reference image always attached, wardrobe/prop list checked before render; end-frame of shot N = start-frame of N+1. 4) VOICE: one TTS voice ID locked for the series, emotion tags per line, word-level timestamps drive lip-sync and captions. 5) QC: face/hair/outfit diff vs bible at 200% zoom, flicker pass, upscale last. Fix rule: if the lantern moves hands, regenerate — anchors never bend, shots do."


def main() -> None:
    # The gate refuses anything outside 1-1000 characters, so fail
    # loudly here rather than shipping an invalid entry. The formula
    # is 894 characters, comfortably inside the gate.
    if not 1 <= len(FORMULA) <= 1000:
        raise ValueError(f"formula must be 1-1000 characters, got {len(FORMULA)}")
    # The gate also refuses text that is only white space, so guard
    # that here as well.
    if not FORMULA.strip():
        raise ValueError("formula must not be blank")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write exactly the formula, no trailing newline: the file must
    # be 1-1000 characters of UTF-8 text, nothing more.
    (output_dir / "entry.txt").write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
