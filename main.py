"""Hamster vs. Croissant: the wordless rescue.

Writes the entry image (1024x1024 JPEG) to /output/entry.png.
Generated with an AI image model: a tiny hamster stands on a sunny
kitchen counter, paws raised, facing a croissant many times its
size, steam still curling off the pastry. No text anywhere.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    os.makedirs("/output", exist_ok=True)
    # Gate: whole PNG or JPEG, 1024x1024, at most 1 MiB.
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
