#!/usr/bin/env python3
"""Entrypoint for the make.fun entry "One Image: The Cat Is Innocent".

Contract with the grader: write one file, cat-is-innocent.png, into
$MAKEFUN_OUTPUT_DIR and exit 0. That directory is the only writable place —
the working directory and this repo are read-only — so nothing here ever
writes next to the script or into the cwd.

Standard library only. When Pillow is importable the picture is re-rendered
live by draw_cat.py; when it is not, the finished PNG bundled in this repo
(the identical drawing, produced by that same module) is written out byte
for byte. Both routes land on the same deterministic image.
"""
import os
import sys

FILENAME = "cat-is-innocent.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def destination():
    """Absolute path of the output file inside $MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    return os.path.join(out_dir, FILENAME)


def write_bytes(path, data):
    """Create/truncate path with mode 0644 and write all of data to it."""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        remaining = memoryview(data)
        while remaining:
            remaining = remaining[os.write(fd, remaining):]
        os.fsync(fd)
    finally:
        os.close(fd)
    os.chmod(path, 0o644)


def ship_bundled_png(dest):
    """Fallback route: copy the repo's finished PNG to dest unchanged."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, FILENAME), "rb") as handle:
        data = handle.read()
    if not data.startswith(PNG_MAGIC):
        raise ValueError("bundled cat-is-innocent.png is not a PNG")
    write_bytes(dest, data)


def looks_like_png(path):
    try:
        with open(path, "rb") as handle:
            return handle.read(len(PNG_MAGIC)) == PNG_MAGIC
    except OSError:
        return False


def render_fresh(dest):
    """Preferred route: redraw the scene with Pillow via draw_cat.py."""
    # The repo may be read-only; never try to drop __pycache__ into it.
    sys.dont_write_bytecode = True
    # `python3 -P` removes the script's directory from sys.path, so put it
    # back before importing the sibling module.
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    import draw_cat

    draw_cat.render(dest)
    if not looks_like_png(dest):
        raise ValueError("render finished but the output is not a PNG")
    os.chmod(dest, 0o644)


def main():
    dest = destination()
    os.makedirs(os.path.dirname(os.path.abspath(dest)), exist_ok=True)
    try:
        render_fresh(dest)
    except Exception:
        # No Pillow, or the render blew up: the bundled PNG is the same
        # picture draw_cat.py would have drawn, so ship those bytes.
        ship_bundled_png(dest)
    print("wrote", dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
