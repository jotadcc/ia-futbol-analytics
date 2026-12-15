# 0 · Test two minutes before processing an hour

**Starting with 360° footage or multiple recordings?** Follow the [camera and export guide](camera.md) first. Use the joined, flat MP4 as the source and keep a list of cut times.

Start in the project root. You need Python 3.12, Git, uv and FFmpeg with ffprobe. The commands use bash or zsh. Adapt paths and variables for Windows. The diagnostic script uses only the Python standard library and ffprobe.

```sh
VIDEO="/absolute/path/to/match.mp4"
python3 scripts/start.py "$VIDEO"
```

Read `work/video.json`. If a tool is missing, explain how to install it on the user's system. The script checks technical properties and writes a partial fingerprint to prevent accidental project mix-ups. Use one directory per match. Check the detector version, settings and calibration separately. The diagnostic step does not analyze plays.

## Set up an isolated environment

Clone once. If the folder exists, check the remote, local changes and commit before reusing it. Initial installation requires network access. The footage stays local. Inspect dependencies before running them.

```sh
git clone https://github.com/Sujar-Henry/pitch-replay.git pitch-replay
cd pitch-replay
git switch --detach 20b7ec3e065b985c10953300f9d732962dbe26c4
git rev-parse HEAD
uv sync --locked --python 3.12 --extra extract
```

Read the upstream README, `docs/extract.md`, `src/pitch_replay/extract/pipeline.py` and `src/pitch_replay/extract/auto_pitch.py` at this commit. Summarize what needs customization. Run the following commands from `pitch-replay/`.

```sh
uv run --no-sync pitch-replay demo --offline --no-view -o ../work/demo
uv run --no-sync pitch-replay stats ../work/demo > ../work/demo_stats.json
uv run --no-sync pitch-replay extract --help
```

The synthetic demo checks the installation. Evaluate detection separately on real footage with the required weights. The library provides RF-DETR, ByteTrack, color clustering, ball selection, projection, statistics and rendering. Persistent identities, names, goal review and the dashboard require additional work.

## Test real footage

1. Inspect a few local frames from the beginning, middle and end. Check camera changes, lens distortion, gaps, pitch dimensions, team colors and attack directions. Choose 120 continuous seconds of active play with players crossing paths. If the requested opening shows players putting on bibs, add a second sample during play. For short footage use the available interval. Preserve presentation timestamps (PTS) and actual frame rates.
2. If straight lines curve, fit radial distortion using lines across the image and validate against other lines. Calibrate and detect in the same pixel space. If you create a corrected copy, update VIDEO and document the mapping to the source.
3. Automatic calibration requires compatible pitch weights supplied by the user. Use `--pitch-weights` if available and disclose missing weights. For a fixed camera, pick a clear frame and at least four well-spread landmarks with no three collinear. Prefer six or more, holding some back for validation. Avoid forcing regulation-size markings onto a small pitch. Reuse a transform only if it fits the beginning, middle and end. Segment camera movement or add anchors. Report pixel error and inspect both goals.
4. The CLI example below assumes a stable, corrected view. Set INI and FIN in seconds and choose DEVICE for your hardware. Interactive calibration requires a display and clicks. Native extraction may process every frame. For sampling and tiling, implement the adapter in [tracking](01-tracking.md) before scaling up.

```sh
INI=1200
FIN=1320
DEVICE=mps
uv run --no-sync pitch-replay calibrate "$VIDEO" --start "$INI" --end "$FIN" --every 120 -o ../work/calibration.json
uv run --no-sync pitch-replay extract "$VIDEO" --start "$INI" --end "$FIN" --device "$DEVICE" --detector rfdetr --model-size nano --calibration ../work/calibration.json -o ../work/sample
uv run --no-sync pitch-replay stats ../work/sample > ../work/stats.json
uv run --no-sync pitch-replay render ../work/sample -o ../work/preview.mp4 --trails --no-hud
```

For a headless terminal, create a numbered landmark image, request missing correspondences and build the calibration file according to the pinned code. Check dimensions, frame rate, timing and attack direction. Document any differences between the adapter and the CLI.

## Show the pilot and pause

Provide a frame with projected lines and IDs, 10–15 seconds of footage and 2D replay, stats, fragments per person, false positives, observed ball coverage, reviewed crossings, elapsed time and disk usage. Measure processed samples per second and video seconds per wall-clock second. Estimate runtime by dividing video seconds including overlaps by measured speed. Budget review and export separately. Never extrapolate from the synthetic demo. Get approval before processing the match.
