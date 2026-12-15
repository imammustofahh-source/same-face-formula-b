"""Reusable same-face, same-light image formula for Lena Voss."""
import os

TEXT = """TITLE: LENA VOSS: One Face, Three Scenes, Zero Drift
[LOCK: paste verbatim] Lena Voss, 34, oval face, strong jaw, left-cheek mole, amber eyes, straight auburn bob, center part, nose freckles, matte skin --cref [REF] --cw 92 --seed 481516 --stylize 120 --chaos 3
[STYLE LOCK] editorial photo, 85mm f/2.8, soft light camera-left, 3200K warm, muted teal-rust palette, fine grain, shallow depth
[SCENE 1] {Lena Voss} rain-soaked Lisbon tram stop, rust coat, gaze camera-left, {prop: wet ticket}
[SCENE 2] {Lena Voss} neon Tokyo ramen bar, teal jacket, chopsticks, gaze down, {prop: steam}
[SCENE 3] {Lena Voss} snowy Reykjavik harbour, cream parka, wind in bob, gaze at camera
[NEGATIVE] different woman, face swap, younger, teeth smile, blue eyes, long hair, harsh flash, oversaturated, plastic skin, extra fingers --no blur, watermark
[CHECK] 1 Mole left? 2 Amber eyes+freckles? 3 Bob/part same? 4 Light left, 3200K? 5 Teal-rust only? 6 Seed/cref/cw same? Any NO: reroll seed+1 only, never edit LOCK."""


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output"
    except OSError:
        pass
    os.makedirs("./output", exist_ok=True)
    return "./output"


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(path)
    print(len(TEXT))


if __name__ == "__main__":
    main()
