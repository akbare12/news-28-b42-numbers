#!/usr/bin/env python3
"""Entry program for news-image-20261128 (account b42, numbers variant).

The graded program is deliberately tiny and standard-library-only: it copies
the pre-rendered front page (entry.png, drawn at build time by gen.py with
Pillow) into the output directory the grader provides. Nothing here imports
anything beyond the Python standard library, so it runs in the grader's
stdlib-only container with no network and a read-only repository.

Why a plain copy, and why exactly this shape:
  - The grader runs as an unprivileged user against a read-only /bot, so the
    program must never write next to itself and never assume it can create
    files anywhere except the output directory it is given.
  - The output file must be readable by other users (the scorer runs as a
    different user), so the copy must land with the normal readable file
    mode.  shutil.copyfile() creates the destination with mode 0644 under a
    normal umask, which is exactly what the scorer needs.
  - Two patterns that broke earlier entries are deliberately avoided here:
    tempfile.mkstemp() + os.replace() leaves a 0600 file the scorer cannot
    read, and os.chmod() on the output directory fails with PermissionError
    when the grader runs as user `nobody`.  Neither appears in this file.
  - Only the destination *file* gets a chmod (0644), never any directory.

Layout of the run:
  1. Resolve the repository root as the directory holding this file.
  2. Resolve the output directory from MAKEFUN_OUTPUT_DIR (default "out").
  3. Create the output directory if it does not exist yet.
  4. Copy entry.png to <output>/entry.png with shutil.copyfile().
  5. chmod the destination file to 0644 and print its size for the log.

The image itself is the entry: a 1024x1024 front page for Saturday
28 November 2026 — Kunar school blast, Russia's 1,246-drone claim and
Taiwan's nine-in-one vote as the three heroes, nine more cards, a
numbered world map, 28 ALSO items and a red-bordered DATE CHECK.
"""
import os
import shutil


def repo_root():
    """Directory holding this file (the repository root at the graded commit).

    __file__ is resolved to an absolute path first so the copy works no
    matter which directory the grader starts the program from.
    """
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    """Output directory from the environment, defaulting to ./out."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "out")


def source_image(root):
    """Path of the pre-rendered front page inside the repository."""
    return os.path.join(root, "entry.png")


def destination_path(outdir):
    """Full path of the image inside the output directory.

    The file name is fixed by the competition: the grader looks for
    entry.png inside the output directory, so no other name is used.
    """
    return os.path.join(outdir, "entry.png")


def copy_entry(src, dst):
    """Copy the image with a plain copyfile so the result stays mode 0644.

    shutil.copyfile() opens the destination with the process umask, which
    yields the usual world-readable 0644 file.  No temporary file, no
    rename, no directory chmod: the destination is written in place and
    every other user on the machine can read it afterwards.
    """
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    return os.path.getsize(dst)


def main():
    """Copy entry.png into MAKEFUN_OUTPUT_DIR/entry.png and report the size."""
    root = repo_root()
    src = source_image(root)
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py: %s" % src)
    outdir = output_dir()
    if outdir:
        os.makedirs(outdir, exist_ok=True)
    dst = destination_path(outdir)
    size = copy_entry(src, dst)
    print("wrote %s (%d bytes)" % (dst, size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
