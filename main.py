"""Write the entry formula to /output/entry.txt."""

import os

ENTRY = (
    "1 LOCK: Build a character sheet (front/side/three-quarter, expressions, hands) plus identity "
    "anchors: face, hair, outfit, colours, proportions. Reuse the same reference image, seed and "
    "LoRA/adapter every shot; never redesign wardrobe, props or backgrounds mid-scene.\n"
    "2 SHOT TEMPLATE: [character anchors] + [action] + [camera: lens/move] + [lighting] + [style] "
    "+ continuity: same outfit, props, set. Negative: morphing face, extra fingers, outfit change, "
    "flicker, text. Cut on action; match eyeline and screen direction.\n"
    "3 VOICE/SOUND: One voice profile (age, accent, pace, microphone) cloned once and reused "
    "verbatim; record dialogue first, animate lip-sync to it. Ambience bed under every scene, music "
    "ducked under speech, SFX only on visible action.\n"
    "4 FINISH: Upscale 2x, interpolate to 24/30fps, deflicker, fix hands and faces frame by frame; "
    "export H.264, high bitrate, sRGB.\n"
    "5 FIX: Drift = stronger reference weight; flicker = lower motion; lip drift = re-time dialogue."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
