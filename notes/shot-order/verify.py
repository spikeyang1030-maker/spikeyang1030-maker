# SPDX-License-Identifier: MIT
"""Reproduce the 49-shot test from a SpliceBack checkout. See README.md."""
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import hashlib
import json
import subprocess

import av
import imageio_ffmpeg
import numpy as np

HERE = Path(__file__).resolve().parent
SOURCE = Path(".cache/solo-independent")
DIGEST = hashlib.sha256


def frames(path):
    with av.open(str(path)) as media:
        assert not media.streams.audio
        stream, = media.streams.video
        assert stream.average_rate == 24
        for i, frame in enumerate(media.decode(video=0)):
            assert (frame.width, frame.height) == (1280, 720)
            assert abs(frame.pts * frame.time_base * 24 - i) < 0.001
            yield frame


def packets(path):
    with av.open(str(path)) as media:
        return [(p.pts * p.time_base, DIGEST(p).digest()) for p in media.demux(video=0) if p.size]


def grid(frame):
    return frame.to_ndarray(format="gray")[7::24, 8::24].astype(np.float64).reshape(-1)


def check(folder):
    manifest = json.loads((SOURCE / "manifest.json").read_bytes())
    assert manifest["seed"] == 431652
    cuts = [c["start"] for c in manifest["edits"]["edit-01"]["cuts"][:50]]
    assert len(cuts) == 50 and cuts[-1] == 2802
    camera = folder / "camera.mp4"
    # The next edit starts with a keyframe. Copy just the preceding 49 shots.
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-loglevel", "error",
                    "-i", str(SOURCE / "edit-01-normal.mp4"), "-map", "0:v", "-c:v", "copy",
                    "-frames:v", str(cuts[-1]), "-an", str(camera)], check=True)
    print("Input MP4", DIGEST(camera.read_bytes()).hexdigest(), flush=True)
    (folder / "cuts.json").write_text(json.dumps(cuts), encoding="utf-8")
    subprocess.run(["node", HERE / "capture.mjs", folder], check=True)

    # Compute the expected permutation independently from the fixture.
    sequence = [23, 48, *range(23), *range(24, 48)]
    order = []
    with (folder / "order.csv").open(encoding="utf-8-sig", newline="") as f:
        for i, row in zip(sequence, csv.DictReader(f), strict=True):
            a, b = cuts[i:i+2]
            fields = ("timeline_in", "timeline_out", "source_in", "source_out")
            assert row["media"] == "camera.mp4"
            assert tuple(int(row[c]) for c in fields) == (len(order), len(order)+b-a, a, b)
            order.extend(range(a, b))
    assert sorted(order) == list(range(cuts[-1]))

    observed = json.loads((folder / "encoder.json").read_bytes())
    layout, = {tuple(row[1:5]) for row in observed}
    print("Encoder layout", layout)
    assert layout[1:] == (1280, 720, 1280), "This diagnostic requires tightly packed 720p input."
    fmt = {"NV12": "nv12", "I420": "yuv420p"}[layout[0]]
    source, hashes = [], []
    for frame in frames(camera):
        hashes.append(DIGEST(frame.to_ndarray(format=fmt)).hexdigest())
        source.append(grid(frame))
    assert len(hashes) == len(set(hashes)) == len(order)
    inputs = [i for i, (row, expected) in enumerate(zip(observed, order, strict=True))
              if row[-1] != hashes[expected] or abs(row[0]*24-i*1000000) > 30]
    print("Raw input mismatches", len(inputs), "of", len(order), inputs[:5])

    normal, probe = folder / "normal.mp4", folder / "observed.mp4"
    a, b = packets(normal), packets(probe)
    assert len(a) == len(b) == len(order)
    same = sum(x == y for x, y in zip(a, b))
    print("Matching encoded packets including timestamps", same, "of", len(order))

    # Baseline. Compare 1,590 decoded gray samples per frame against all
    # original frames, reporting exact ties separately. No user file is needed.
    x = np.stack(source)
    y = np.stack([grid(f) for f in frames(normal)])
    assert x.shape == y.shape == (2802, 1590)
    distances = (x*x).sum(1)[None, :] + (y*y).sum(1)[:, None] - 2*(y @ x.T)
    best = distances.min(axis=1)
    ok = distances[np.arange(len(y)), order] == best
    unique = (distances == best[:, None]).sum(axis=1) == 1
    print("Nearest on grid", int(ok.sum()), "including ties", int((ok & ~unique).sum()))
    print("Expected picture was farther away", int((~ok).sum()))
    assert not inputs, "Check decoder, pixel format and source timing before attributing a difference."
    if same < len(order):
        print("Non-identical encodes. Raw frame evidence applies to the observed run only.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that checks are active.")
    with TemporaryDirectory(dir=".cache") as work:
        check(Path(work).resolve())
