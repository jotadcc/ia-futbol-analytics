# Amateur soccer with AI · From one camera to a 2D replay

By [@jota_dcc on X](https://x.com/jota_dcc) · Built with **[Sujar-Henry/pitch-replay](https://github.com/Sujar-Henry/pitch-replay)**

[![License: PolyForm Noncommercial 1.0.0](https://img.shields.io/badge/license-PolyForm_Noncommercial_1.0.0-blue?style=flat)](LICENSE)
[![Prompt safety check](https://github.com/jotadcc/ia-futbol-analytics/actions/workflows/prompt-safety.yml/badge.svg)](https://github.com/jotadcc/ia-futbol-analytics/actions/workflows/prompt-safety.yml)

Can you reconstruct a soccer match from a single wide shot? We tried it with a fixed Insta360 camera and a MacBook Pro M2. This repository gives your AI agent the prompts, technical decisions and review steps we used to turn the footage into player tracks, estimated stats, heatmaps and a match dashboard.

This repository is a public proof-of-concept/demo. Active development continues privately.

[![Watch a 30-second play with player tracking, a 2D pitch, a heatmap and match stats](media/cover.jpg)](media/Julio_X_2934_2D_v2.mp4)

https://github.com/user-attachments/assets/5cf9ffcd-8f54-4c7e-a384-fba227adf88d

**[Watch or download the original demo](media/Julio_X_2934_2D_v2.mp4)** · MP4 · 30 seconds · 1080p · 19.7 MB · Spanish graphics

[Camera setup and export](docs/camera.md) · [Read the case study and accuracy limits](docs/poc.md) · [Open the full prompt](PROMPT.md)

## Why this repository?

After I [shared the result on X](https://x.com/jota_dcc/status/2132548820726677736), I wanted other players to be able to try the same thing with their own footage. The clip shows the outcome. It leaves out the hours spent figuring out why a player changed IDs, why the ball jumped across the replay, or why a suspected goal showed only a restart.

This repository puts those lessons into a workflow you can hand to an AI agent. Start with two minutes of play, check the evidence yourself and save each decision. The next session can pick up from a small progress file, saving tokens and avoiding repeat analysis of the full match.

## Start with this prompt

Replace the placeholder with your local video path. Paste the message into an AI agent that can access your project folder and run commands. If it cannot open GitHub links, download the repository and open the folder as a local project.

```text
Help me analyze my own soccer match using https://github.com/jotadcc/ia-futbol-analytics.
My video is at <local video path>. Read AGENTS.md first.
Use https://github.com/Sujar-Henry/pitch-replay at the pinned commit.
Start with the local diagnostics and two minutes of active play.
Show me calibration, player IDs, ball tracking, coverage, a preview clip,
estimated runtime and disk requirements. Stop for my review.
Keep everything local. Do not upload or publish my footage.
```

Use the [extended prompt](PROMPT.md) to specify your hardware, team colors and deliverables. A text-only assistant can prepare commands and explain results. Processing requires local access to the footage, Python and FFmpeg.

## What you can build

| Stage | What to review | Instructions |
| --- | --- | --- |
| 0 · Pilot | Diagnostics, offline demo, calibration and a two-minute sample | [Get started](docs/00-pilot.md) |
| 1 · Tracking | Resumable blocks, ball trajectory and persistent player IDs | [Track the match](docs/01-tracking.md) |
| 2 · Review | Player names, identity corrections, goal footage and restarts | [Review players and goals](docs/02-review.md) |
| 3 · Statistics | Tables, heatmaps, passing networks and a mobile-friendly local dashboard | [Build the dashboard](docs/03-dashboard.md) |
| 4 · Video | 2D replay, social clip and scoreboard | [Export video](docs/04-video.md) |

This is a workflow for an AI coding agent. It includes a diagnostic script, a local review page, an optional tracking patch and data specifications. **Your agent still needs to implement the match-specific tracking, metrics and visualizations.** To save tokens, it reads one stage at a time and keeps a short progress file. The full match, player database and private working files stay off GitHub.

## Camera setup and match footage

| Step | Setup used in this match |
| --- | --- |
| Capture | **Insta360 X3** · 360° video · 5.7K at 30 fps |
| Mount | **Ulanzi C029 magnetic mount** and a **1.20 m selfie stick** (about 47.2 in, or 3 ft 11 in) |
| Position | Along the touchline, as close as possible to the halfway line, looking across the pitch |
| Reframe | Insta360 Studio · Direction Lock · fixed 16:9 view with both goals in frame |
| Analysis input | One flat 4K MP4 at 29.97 fps, assembled from the exported segments |

[![Insta360 Studio showing three recording segments and the wide view of both goals](media/insta360-studio.png)](media/insta360-studio.png)

**[Follow the recording and export guide](docs/camera.md)** to match the framing across segments, join two or three MP4s with FFmpeg or an editor, and check for gaps before tracking.

### Before you record

- Mount the camera high and keep both goals, the center spot and touchlines visible. Check glare and the far corners. Avoid mid-game zoom, camera movement and lens changes.
- Export a framed panoramic MP4 and keep the original. We used 4K at 29.97 fps. Measure the pitch if possible and choose contrasting bibs.
- Agree on how the footage will be used. You can work with aliases. Read the [privacy and publication checklist](SECURITY.md) before sharing.

## Credits and licensing

[Sujar Henry’s pitch-replay](https://github.com/Sujar-Henry/pitch-replay/tree/20b7ec3e065b985c10953300f9d732962dbe26c4) provided the technical foundation. See its [original MIT license](docs/LICENSE-pitch-replay.txt). Third-party code keeps its own license. This change does not relicense pitch-replay or any other third-party work.

Versions and commits published up to and including the last commit before this change (`5b28b8e848f113fbb8b64c1fb9751842bc934f72`) were released under the MIT License and remain available under MIT. From this change onward the repository is licensed under [PolyForm Noncommercial 1.0.0](LICENSE). Commercial use requires a separate license from the author (contact via GitHub @jotadcc).

Original scripts, guides and prompts © 2026 Julio Dinocco. **The video, cover image and Studio screenshot in `media/` are excluded from both the earlier MIT license and PolyForm Noncommercial 1.0.0.** They illustrate the result. Neither license grants permission to reuse those media files.
