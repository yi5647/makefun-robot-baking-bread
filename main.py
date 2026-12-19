"""One Image: A Friendly Robot Trying to Bake Bread — make.fun entry.

Copies the shipped 1024x1024 picture to /output/entry.png: a tiny,
flour-dusted kitchen robot proudly holding a hilariously lopsided
sourdough loaf bigger than its head.
"""
import os
import shutil
import sys


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    if not os.path.isfile(src):
        sys.exit("entry.png missing next to main.py")
    shutil.copyfile(src, "/output/entry.png")
    print("wrote /output/entry.png", os.path.getsize("/output/entry.png"), "bytes")


if __name__ == "__main__":
    main()
