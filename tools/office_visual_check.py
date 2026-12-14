#!/usr/bin/env python3
"""Compare two trusted PDF exports without changing them or opening Office files."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import time

MAX_BYTES = 32 * 1024 * 1024
MAX_PAGES = 60
MAX_EDGE = 1024
MAX_SECONDS = 120


def check_source(path):
    info = path.stat()
    if not stat.S_ISREG(info.st_mode) or not 0 < info.st_size <= MAX_BYTES:
        raise ValueError("expected a PDF file no larger than 32 MiB")


def run(executable, args, deadline):
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        raise ValueError("comparison time limit exceeded")
    return subprocess.run(
        [executable, *args], capture_output=True, check=True,
        timeout=min(15, remaining), env={**os.environ, "LC_ALL": "C"}
    ).stdout


def pdf_summary(executable, path, deadline):
    summary = run(executable, [str(path)], deadline)
    match = re.search(rb"^Pages:\s+(\d+)\s*$", summary, re.M)
    if not match or not 1 <= int(match[1]) <= MAX_PAGES:
        raise ValueError("PDF must contain 1 to 60 pages")
    if re.search(rb"^Encrypted:\s+yes\b", summary, re.M | re.I):
        raise ValueError("encrypted PDFs are not supported")
    pages = int(match[1])
    details = run(executable, ["-f", "1", "-l", str(pages), str(path)], deadline)
    geometry = {}
    for n, width, height in re.findall(
            rb"^Page\s+(\d+) size:\s+([\d.]+) x ([\d.]+) pts", details, re.M):
        geometry[int(n)] = [float(width), float(height)]
    rotations = {int(n): int(r) for n, r in re.findall(rb"^Page\s+(\d+) rot:\s+(-?\d+)", details, re.M)}
    if len(geometry) != pages or len(rotations) != pages:
        raise ValueError("could not verify PDF page geometry")
    return pages, {n: [*geometry[n], rotations[n]] for n in geometry}


def raster(executable, path, page, prefix, deadline):
    run(executable, ["-f", str(page), "-l", str(page), "-singlefile",
                     "-scale-to", str(MAX_EDGE), str(path), str(prefix)], deadline)
    with prefix.with_suffix(".ppm").open("rb") as ppm:
        magic = ppm.readline(64)
        dimensions = ppm.readline(64)
        while dimensions.startswith(b"#"):
            dimensions = ppm.readline(64)
        scale = ppm.readline(64)
        if magic.strip() != b"P6" or scale.strip() != b"255":
            raise ValueError("renderer did not produce supported RGB pixels")
        width, height = map(int, dimensions.split())
        if not 0 < width <= MAX_EDGE or not 0 < height <= MAX_EDGE:
            raise ValueError("renderer output exceeds pixel limits")
        pixels = ppm.read(width * height * 3 + 1)
        if len(pixels) != width * height * 3:
            raise ValueError("renderer output was incomplete")
    return (width, height), pixels


def pixel_difference(before, after, width, height):
    if before == after:
        return 0, None
    count = 0
    left, top, right, bottom = width, height, -1, -1
    stride = width * 3
    for y in range(height):
        offset = y * stride
        if before[offset:offset+stride] == after[offset:offset+stride]:
            continue
        for x in range(width):
            j = offset + 3*x
            if before[j:j+3] != after[j:j+3]:
                count += 1
                left, top = min(left, x), min(top, y)
                right, bottom = max(right, x), max(bottom, y)
    return count, [left, top, right + 1, bottom + 1]


def compare(before, after, allowed):
    info, render = shutil.which("pdfinfo"), shutil.which("pdftoppm")
    if not info or not render:
        raise ValueError("install local Poppler pdfinfo and pdftoppm")
    check_source(before)
    check_source(after)
    deadline = time.monotonic() + MAX_SECONDS
    n_before, before_geometry = pdf_summary(info, before, deadline)
    n_after, after_geometry = pdf_summary(info, after, deadline)
    common = min(n_before, n_after)
    if any(not 1 <= page <= common for page in allowed):
        raise ValueError("expected change page is not present in both exports")
    changes = []
    with tempfile.TemporaryDirectory(prefix="astra-visual-") as tmp:
        work = Path(tmp)
        for number in range(1, common + 1):
            if time.monotonic() >= deadline:
                raise ValueError("comparison time limit exceeded")
            if before_geometry[number] != after_geometry[number]:
                changes.append({"page": number, "status": "geometry_changed",
                                "before_points_and_rotation": before_geometry[number],
                                "after_points_and_rotation": after_geometry[number],
                                "needs_review": True})
                continue
            a_size, a_pixels = raster(render, before, number, work / "before", deadline)
            b_size, b_pixels = raster(render, after, number, work / "after", deadline)
            if a_size != b_size:
                changes.append({"page": number, "status": "geometry_changed",
                                "before_pixels": list(a_size), "after_pixels": list(b_size),
                                "needs_review": True})
                continue
            count, bounds = pixel_difference(a_pixels, b_pixels, *a_size)
            if count:
                changes.append({"page": number, "status": "pixels_changed",
                                "changed_pixels": count,
                                "bounds_xyxy_exclusive": bounds,
                                "raster_pixels": list(a_size),
                                "needs_review": number not in allowed})
    review = n_before != n_after or any(row["needs_review"] for row in changes)
    return {"review_required": review, "before_pages": n_before, "after_pages": n_after,
            "page_count_changed": n_before != n_after,
            "expected_change_pages": sorted(allowed),
            "changes": changes, "layout_certified": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--expect-change", type=int, action="append", default=[],
                        metavar="PAGE", help="allow pixel changes on this 1-based page; repeat as needed")
    args = parser.parse_args()
    try:
        result = compare(args.before.resolve(), args.after.resolve(), set(args.expect_change))
    except (ValueError, OSError, subprocess.SubprocessError):
        print("Visual comparison did not complete. Check PDF validity, local Poppler, "
              "expected-page numbers, and size/time limits.", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return int(result["review_required"])


if __name__ == "__main__":
    raise SystemExit(main())
