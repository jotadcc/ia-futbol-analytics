"""Local video diagnostics. Output excludes paths, camera tags and media content."""
import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path
import os
import shutil
import tempfile
import subprocess
import sys


def diagnostics(video):
    if not video.is_file():
        raise ValueError("Input file not found.")
    if not shutil.which("ffprobe"):
        raise ValueError("Install FFmpeg with ffprobe.")
    proc = subprocess.run([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=codec_name,width,height,avg_frame_rate,r_frame_rate:format=duration,size",
        "-of", "json", str(video.resolve())], capture_output=True, check=True)
    info = json.loads(proc.stdout)
    stream = info["streams"][0]
    duration = float(info["format"]["duration"])
    fps = float(Fraction(stream["avg_frame_rate"]))
    if not math.isfinite(duration) or duration <= 0 or fps <= 0:
        raise ValueError("Check video duration and frame rate.")
    # A partial fingerprint catches accidental changes but cannot replace a full hash.
    digest = hashlib.sha256()
    with video.open("rb") as src:
        size = video.stat().st_size
        digest.update(str(size).encode())
        for pos in (0, size // 2, max(0, size - 1048576)):
            src.seek(pos)
            digest.update(src.read(1048576))
    return dict(partial_fingerprint=digest.hexdigest(), video=stream, duration_s=duration,
                bytes=size, average_fps=round(fps, 6), tools={
                    name: bool(shutil.which(name)) for name in ("ffmpeg", "ffprobe", "git", "uv")})


def write_json_atomic(path, data):
    """Write JSON to a unique temp file in the same directory, then replace atomically.

    A stale temp file left by an interrupted run never blocks the next run.
    """
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.flush()
            os.fsync(f.fileno())
        # mkstemp creates the file as 0600; keep the permissions a regular write would give.
        if path.exists():
            os.chmod(tmp_name, path.stat().st_mode & 0o777)
        else:
            mask = os.umask(0)
            os.umask(mask)
            os.chmod(tmp_name, 0o666 & ~mask)
        os.replace(tmp_name, path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video", type=Path, help="Path to the local match video")
    ap.add_argument("--output", type=Path, default=Path("work"), help="Private project directory (default: work)")
    args = ap.parse_args()
    info = diagnostics(args.video)
    out = args.output
    out.mkdir(parents=True, exist_ok=True)
    state = out / "progress.json"
    if (out / "progreso.json").exists() and not state.exists():
        raise ValueError("Legacy state found. Migrate it or choose a new directory with --output.")
    if state.exists():
        old = json.loads(state.read_text(encoding="utf8"))
        if old.get("partial_fingerprint") != info["partial_fingerprint"]:
            raise ValueError("This folder contains a different project. Choose another with --output.")
    else:
        old = dict(stage="00-pilot", partial_fingerprint=info["partial_fingerprint"],
                   diagnostics="video.json", configuration={}, completed_blocks=[],
                   pending=[], decisions=[], approvals=[], next_step="Validate demo and pilot sample")
    for file, data in [(out / "video.json", info), (state, old)]:
        if file == state and file.exists():
            continue
        write_json_atomic(file, data)
    print(json.dumps(dict(info, stage=old["stage"],
                          free_GiB=round(shutil.disk_usage(out).free / 2**30, 1)), ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, IndexError, KeyError, OSError, ZeroDivisionError, subprocess.CalledProcessError) as e:
        sys.exit(str(e) if type(e) is ValueError else "Diagnostics failed. Check the input, project state and local permissions.")
