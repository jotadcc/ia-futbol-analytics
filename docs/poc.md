# Case study · One camera, one amateur match

## Equipment and software

| Component | What we used |
| --- | --- |
| Computer | MacBook Pro M2, Apple Silicon, macOS, no CUDA |
| Capture | [Fixed Insta360 X3 near halfway](camera.md), 5.7K 360° at 30 fps on a covered pitch, reframed in Insta360 Studio |
| Input | MP4, HEVC Main, 3840×2160, 30000/1001 fps, roughly 50 Mb/s, 48 kHz stereo AAC |
| Duration and size | 1 h 07 min 57.63 s, about 25.6 GB |
| Environment | Python 3.12, uv, PyTorch with MPS, RF-DETR Nano COCO, OpenCV, NumPy, SciPy, pandas and FFmpeg |
| Foundation | [Sujar Henry’s pitch-replay](https://github.com/Sujar-Henry/pitch-replay/tree/20b7ec3e065b985c10953300f9d732962dbe26c4) for the offline demo, initial extraction, tracking format, stats and rendering |
| Custom work with Astra | Tiling, match-specific tracking, calibration, ball candidates, identity and goal review, custom metrics, dashboard and clips |
| Human review | Identities, names, bib changes, goals, scorers and timing corrections |

The initial setup recorded torch 2.15.0, rfdetr 1.7.1 and supervision 0.28.0. Use the pinned lockfile and record the actual versions on your machine. The language model helped write and review code. Detection and numerical processing ran locally. We did not measure a percentage split between tools.

## What changed after testing

- **The opening was misleading.** Players were putting on bibs. Only 20 of 90 track fragments had an accepted observation in the first 120 seconds. A fragment count is not a player count. Initial detection took about 904 seconds with that configuration. We chose a second sample during active play. The first benchmark does not predict the final pipeline’s runtime.
- **Small details mattered.** The pilot sampled every sixth frame in batches of two. Whole-match detection saved every fifth frame, about 6 Hz, in roughly 60-second blocks. We combined seven 640 px tiles and four 1290 px tiles across camera-specific bands, with 384 px network input. Five-minute windows with ten seconds of overlap are an option for consolidation.
- **A fixed camera still needed checks.** We lacked automatic pitch weights. We used radial correction and manual fitting, monitored drift and identified cuts around 28:24.5 and 57:25.4. Joined files can omit play. We moved from normalized 105×68 coordinates to an estimated 43×20.4 m pitch. We did not physically measure it.
- **Team and identity are separate.** There were 15 players, three players who switched teams and rotating goalkeepers. One team wore orange bibs. The other wore assorted shirts. A temporary ID from one play could not identify someone throughout the match.
- **The ball stuttered.** We combined candidates, removed stationary objects and selected trajectories over time with gaps. We reviewed the featured play at higher frequency. A smooth animation can still be wrong.
- **The score changed.** A provisional 9–9 became 9–10 after reviewing finishes, possible goals and restarts. One timestamp pointed to a restart. We had to look back for the actual goal. Scorer attribution depended on the player's team at that moment.
- **Exports.** The example clip is 30 seconds at 1080p and 30 fps, without audio. A separate ten-minute 4K test with a burned-in scoreboard took about 5 min 21 s using VideoToolbox. This measures export time only.

## Accuracy and model choice

In a manual check, roughly 27 of 40 suggested passes looked correct. That sample says nothing about how many real passes were missed. In a separate sample, about 13 of 20 possession changes looked correct. The ball could be located about three quarters of the time. These are small, match-specific samples. There is no universal margin of error.

| What changes | What to check before proceeding |
| --- | --- |
| Agent or language model | Can it run commands, inspect images and preserve context? Require artifacts and tests. A text-only agent needs human visual review. |
| Detector, weights or resolution | Compare the same labeled sample. Separate people from the ball and near from far. Measure false positives and misses. |
| Tracker or sampling | Count ID switches, fragmentation and gaps after crossings. |
| Lens, scale or placement | Recalibrate and check distant areas. Speed and distance depend on scale, smoothing and continuity. |
| Event rules | Measure correct candidates and missed events in fully reviewed windows. Report numerator, denominator and time with missing evidence. |

Keep decisions in small files. Compare versions on a consistent validation set separate from tuning samples. Recheck every estimate on each new match.
