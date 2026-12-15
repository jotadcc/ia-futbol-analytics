# Camera setup · From 360° footage to one match video

Use this workflow before [the two-minute pilot](00-pilot.md). If you already have a single fixed, wide MP4, skip to the [final checks](#check-the-joined-video).

## 1. Set up at midfield

We used an **Insta360 X3** recording **360° video at 5.7K and 30 fps**, a **Ulanzi C029 magnetic mount** and a **1.20 m selfie stick** (approximately **47.2 in**, or **3 ft 11 in**). The stick length describes the equipment. The camera height depends on the mounting point.

Position the camera outside the playing area along a touchline, level with the halfway line or as close as the venue allows. Aim across the pitch toward the opposite touchline. Check a short test recording for both goalmouths, the center spot, the near corners and players along the far side. Look for pillars, netting and glare. Keep the mount fixed throughout play.

## 2. Reframe in Insta360 Studio

A 360° recording covers the entire sphere. The analysis needs a flat, fixed view of the pitch. Preserve your original camera files and work on exports.

[![Insta360 Studio with three 5.7K clips on the left, the full pitch in the center and Ultra framing controls on the right](../media/insta360-studio.png)](../media/insta360-studio.png)

*Click the screenshot to enlarge it. The Studio interface in this example is in Spanish.*

1. Import the original recordings into **Insta360 Studio**. Keep the source files for each recording together. Count chronological clips in Studio when planning the export.
2. Enable **Direction Lock** for the fixed view. Choose a 16:9 frame and adjust the viewing direction, tilt and field of view until both goals and as much of the pitch as possible stay visible. Leave a little room around the goals.
3. In this setup, **Ultra** worked well. The screenshot shows viewing direction values of 87.5°, −22.5° and 0.0°, with 79.0° and 0.95 in the field-of-view panel. These values depend on camera orientation and placement. Match the field lines in your footage instead of copying the numbers blindly.
4. Avoid subject tracking, animated reframing, pans and zooms in the analysis export. Scrub through the start, middle and end of each recording. The center spot and posts should stay in the same places. Match the framing across files and flag any shift for recalibration.
5. Export each segment in order as a **flat 4K MP4** using consistent settings. The file we analyzed was 3840×2160, HEVC Main, about 50 Mb/s, with AAC stereo audio at 48 kHz. The camera setting was 30 fps and the exported file measured 30000/1001 fps (about 29.97). Preserve the actual timestamps.

## 3. Join the exported segments

A long match may span two or three recordings of roughly 30 minutes each. In this example, Studio lists **29:00, 29:00 and 11:16**. The sum of the source durations may differ from the final edit. Record any trims and missing play. Join the **exported MP4 clips**, keeping the original 360° sources intact.

### Option A · FFmpeg without another video encode

In a private folder, name the exported segments `part-01.mp4`, `part-02.mp4` and, if needed, `part-03.mp4`. Check that the streams have matching codecs, dimensions, frame rates, time bases and audio settings. Run this in bash or zsh from that folder.

```sh
for file in part-*.mp4; do
  echo "$file"
  ffprobe -v error -show_entries stream=index,codec_name,width,height,pix_fmt,avg_frame_rate,time_base,sample_rate,channels -of compact "$file"
done
```

Create a plain text file named `parts.txt`. Put one file per line in recording order. Remove the last line for a two-part match.

```text
file 'part-01.mp4'
file 'part-02.mp4'
file 'part-03.mp4'
```

```sh
ffmpeg -n -f concat -safe 1 -i parts.txt -map 0:v:0 -map '0:a?' -c copy match.mp4
```

Stream copy keeps the encoded video and audio intact. The `-n` flag prevents overwriting an existing output. If the inputs differ or FFmpeg reports timestamp errors, export matching segments again or use an editor. See the [FFmpeg concat demuxer documentation](https://ffmpeg.org/ffmpeg-formats.html#concat).

### Option B · Any video editor

Place the exported clips end to end in chronological order. Use straight cuts without dissolves, speed changes or automatic reframing. Export one flat MP4 with the same framing and frame rate. If the camera missed a few seconds between files, joining them cannot recover those seconds.

## Check the joined video

- Play across every join. Check audio sync, missing or repeated action and the position of the lines and goalposts. Record cut times in the **joined video’s clock**.
- Tell the agent about cuts and any camera movement. Split tracking at discontinuities and never interpolate across missing play.
- Run `python3 scripts/start.py "/absolute/path/to/match.mp4"` from the project root. Use this same file for all tracking, goal reviews, overlays and exports.

Keep the footage, source files and segment list private. See the [privacy checklist](../SECURITY.md).
