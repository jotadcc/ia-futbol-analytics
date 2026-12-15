# Full prompt for your AI agent

This version incorporates lessons from the original request and subsequent reviews. Use it instead of the short prompt when you want to specify the full workflow.

```text
Analyze my amateur soccer match recorded with a single camera. Use English
unless I request another language. Keep the output free of commentary.
Open https://github.com/jotadcc/ia-futbol-analytics and follow AGENTS.md.

Local video: <path>. Hardware: <detect it>. Teams: <colors or unknown>.
Measured pitch: <length and width, or unknown>. Featured player: <optional>.
Deliverables: <private dashboard, CSVs, heatmaps, social clip, scoreboard>.

Use https://github.com/Sujar-Henry/pitch-replay at the pinned commit.
Read the README, pipeline and auto_pitch. Run the offline demo and stats.
Explain which parts the library handles, what you must implement and what
you can actually run. Log versions and accuracy observed on my sample.

Choose two minutes of active play. Check curved lines, camera stability,
cuts and orientation. Try automatic calibration with compatible weights.
If unavailable or unstable, calibrate each stable camera segment manually.
Keep distant detail with overlapping tiles and sample at 5–10 Hz.
Show a frame with projected lines, IDs and teams, a short preview, observed
ball coverage, identity errors, stats, runtime and disk estimates.
Wait for approval before processing the rest.

Process overlapping blocks with resumable checkpoints. Keep tracker
fragments separate from persistent player identities. Give me a local page
to name players and flag tracks for merging or splitting. Allow team changes
and rotating keepers. Never assign a name based on facial resemblance.
Review confirmed and possible goals with zoomable footage of the goalmouth.
Show video time, scorer, confidence and the restart separately. Let me
confirm, correct, reject and export decisions without losing them on reruns.

Produce native tracking, CSV, JSON and a mobile dashboard with score,
timeline, team comparison, my stats versus the other players, individual
profiles, rankings, passes, possession, heatmaps and a two-player comparison.
Separate observations from estimates. Flag unreliable intervals and explain
coverage and limitations for each metric. Never invent events, scorers,
assists or physical measurements without a scale.

For social media, propose three plays with timestamps and a one-line
reason for each. Favor clear ball visibility. Show a still for approval
before rendering. Follow the play with smooth zoom, pull back on the pass,
synchronize the 2D replay and label play stats separately from match totals.
Use authorized names and images only. Keep my files local. Publish nothing.
Save work/progress.json and a short handoff for the next session.
```

## Resume in a new session

```text
Resume my local project. Read AGENTS.md, work/progress.json and the guide
for the current stage. Check the existing outputs and continue without
rerunning approved work.
```
