# 4 · From tracking to video

Drive every panel from the same clock. For frame i at 30 fps, use `video_time = start + i/30` and look up the source by PTS. Treating 29.97 as 30 for an hour causes drift. Keep a source mapping across cuts and variable frame rates. Use the same origin for audio and video.

## Replay and heatmaps

From the installed upstream clone, with a valid clip in `work/sample`, run the following commands.

```sh
uv run --no-sync pitch-replay render ../work/sample -o ../work/replay.mp4 --trails --no-hud
uv run --no-sync pitch-replay render ../work/sample -o ../work/heatmap.mp4 --heatmap home --no-hud --no-labels
ffmpeg -v error -sseof -1 -i ../work/heatmap.mp4 -update 1 ../work/heatmap.png
```

Repeat for away and for each half. Verify which interval the renderer accumulates. For seconds per cell, also calculate grids from valid positions. If regulation markings distort a small pitch, adapt the drawing and validate it against the same video landmarks.

## Design a clip without narration

- Pick three 30-second windows with good coverage and a clear interaction. Provide timestamps and one reason per play. Favor visible ball movement. Reprocess the chosen play at source frame rate and document any manually corrected keyframes.
- Show a still for approval. Target MP4 H.264, 1920×1080, yuv420p, 30 fps, 900 frames, faststart and under 512 MB. Check audio permissions, size, sync and phone readability.
- Place an editable title, authorized account and score at the time of the play at the top. Give the clean source video two thirds of the width. Crop smoothly, leave room for the receiver and pull back on a pass. Put the 2D pitch on the right with team colors, a ring around the featured player and a yellow ball with a short trail. Place the player's heatmap below. Interpolate only between nearby observations. Never smooth across cuts.
- Below the video, include a timeline with events and speed, four to six individual cards and team totals. Label play stats and match totals separately. Omit km/h and meters without scale.
- For goals, try a clean panorama above a clock, scoreboard, 2D pitch and legend. Include 20–30 seconds of buildup and a few seconds after the finish. End a three-to-five-minute highlights video with heatmaps for both teams.

## Full-match scoreboard

Generate an ASS subtitle file from confirmed goals. Display video time. Build a self-contained line for each second and split it at the exact goal time and the end of the goal notice. Avoid long overlapping layers. Check startup, seeking, both sides of each score change and the ending. Adjust goal times individually against goalmouth footage. Never shift every goal based on one example.

For local viewing, load the external ASS alongside the MP4 in VLC. An MKV can hold the track without recompression but requires another copy of similar size. To keep the design visible when sharing, burn the graphics into a separate video. Test ten minutes before exporting the full match. These examples assume FFmpeg with libass, a test folder and a start time of zero.

```sh
time ffmpeg -n -i original.mp4 -i scoreboard.ass -map 0:v:0 -map '0:a?' -map 1:s:0 -c copy -disposition:s:0 default local.mkv
time ffmpeg -n -i original.mp4 -t 600 -vf "ass=scoreboard.ass" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -movflags +faststart test.mp4
```

On Apple Silicon, try `-c:v h264_videotoolbox -b:v 42M` in place of libx264 and CRF for 4K. Check color range, encoder availability and free space. Burning in the scoreboard re-encodes the video. For an excerpt starting later, shift subtitle times or restore source PTS before applying the filter. Never upload automatically.
