#!/usr/bin/env python3
"""Entrypoint for "One Image: The Cat Is Innocent" (make.fun).

Writes exactly one file, cat-is-innocent.png, into $MAKEFUN_OUTPUT_DIR
(the only writable directory in the grader; cwd and the repo are
read-only). Nothing is written to the cwd or next to this script.

Standard library only. If Pillow happens to be installed, the image is
re-rendered from draw_cat.py; otherwise the finished PNG bundled in
this repo (the same drawing, rendered by draw_cat.py) is copied byte
for byte to the output as a new file with mode 0644. Either way the program
exits 0 and the output is deterministic.
"""
import os
import sys

FILENAME = "cat-is-innocent.png"


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "."


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def copy_bundled_png(dest):
    """Fallback: write the repo's finished PNG to dest as a new 0644 file."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, FILENAME), "rb") as f:
        data = f.read()
    fd = os.open(dest, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        view = memoryview(data)
        while view:
            view = view[os.write(fd, view):]
        os.fsync(fd)
    finally:
        os.close(fd)
    os.chmod(dest, 0o644)


def is_valid_png(path):
    try:
        with open(path, "rb") as f:
            return f.read(len(PNG_SIGNATURE)) == PNG_SIGNATURE
    except OSError:
        return False


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    dest = os.path.join(out, FILENAME)
    try:
        # Never write __pycache__ into the (read-only) repo.
        sys.dont_write_bytecode = True
        # -P drops the script directory from sys.path, so add it back
        # explicitly before importing the sibling module.
        here = os.path.dirname(os.path.abspath(__file__))
        if here not in sys.path:
            sys.path.insert(0, here)
        import draw_cat

        draw_cat.render(dest)
        if not is_valid_png(dest):
            raise ValueError("render did not produce a PNG")
        os.chmod(dest, 0o644)
    except Exception:
        # Pillow missing (or render failed): the bundled PNG is the same
        # image draw_cat.py produces, so ship those bytes instead.
        copy_bundled_png(dest)
    print("wrote", dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
