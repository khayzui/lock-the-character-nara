# lock-the-character-nara

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/khayzui/lock-the-character-nara/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/khayzui/lock-the-character-nara/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

One reusable AI video formula, 894 characters: a five-part system (bible + anchor string, shot template, continuity rules, locked voice, QC diff) that keeps an original Indonesian character — Nara, 7, orange raincoat, brass lantern — looking identical across every shot. Fix rule: anchors never bend, shots do.

> LOCK-LOOK FORMULA — NARA, 7, orange raincoat, brass lantern. 1) BIBLE: one reference sheet (front/side/back, 6 expressions, 3 poses) + anchor string pasted into every prompt: 'Nara, 7yo girl, bob haircut, orange raincoat, brass lantern, flat 2D storybook, warm palette #F4A259/#2A9D8F'. 2) SHOT TEMPLATE: [anchor] + [action] + [camera: wide/medium/close] + [lighting] + [background plate ID] + negative: 'no extra fingers, no outfit change, no new props'. 3) CONTINUITY: fixed seed per scene, reference image always attached, wardrobe/prop list checked before render; end-frame of shot N = start-frame of N+1. 4) VOICE: one TTS voice ID locked for the series, emotion tags per line, word-level timestamps drive lip-sync and captions. 5) QC: face/hair/outfit diff vs bible at 200% zoom, flicker pass, upscale last. Fix rule: if the lantern moves hands, regenerate — anchors never bend, shots do.

## Run it

```sh
python3 main.py
```

This writes the formula to `/output/entry.txt`.
