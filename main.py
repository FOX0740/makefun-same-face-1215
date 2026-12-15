import os

TEXT = """ONE FORMULA, SAME FACE
LOCK (verbatim): "Mara Voss, 34, narrow oval face, high cheekbones, hazel almond eyes, thick brows, 3mm scar in left brow, copper chin bob, blunt fringe, freckles right cheek, gold hoop left ear only." STYLE: "gouache, dry-brush grain, teal/rust/cream, matte." LIGHT: "window light camera-left 45°, warm highlight, cool teal shadow."
TEMPLATE: [LOCK]+[STYLE]+[LIGHT]+"[scene], [action], [outfit/prop], [shot], gaze [direction]." Edit scene slots only. Negative: new face/hair, scar moved, extra earring, neon, CGI skin, flash.
3 SCENES: 1) Rainy bookshop, shelving novel, cream sweater, medium, gaze down. 2) Night tram, holding ticket, teal coat, close, gaze at reflection. 3) Dawn rooftop, watering tomatoes, rust apron, wide, gaze to camera.
CHECK: scar left, freckles right, hoop left only, bob exact? Light left, warm/cool? Palette teal/rust/cream, grain, no gloss? Any miss = regenerate, never bend LOCK. Fix seed/reference; new face = rewrite LOCK once, freeze.
"""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT), path)

if __name__ == "__main__":
    main()
