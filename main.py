"""Paper Plane, Lower Left — one reusable image prompt, two lines."""

import os

LINE1 = (
    "Any subject off-center, raking morning light, 35mm f/2.8, shallow "
    "depth, worn textures, folded white paper plane in lower-left foreground"
)
LINE2 = (
    "Forced detail: a folded white paper plane resting in the blurred "
    "lower-left foreground, nose angled toward the subject."
)


def main():
    assert len(LINE1) <= 140
    assert not any(w in LINE1.lower() for w in ("stunning", "beautiful", "realistic", "8k"))
    assert "[" not in LINE1 and "]" not in LINE1
    text = LINE1 + "\n" + LINE2 + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "output.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
