# 2 · Review identities, names and goals

Have the agent produce `work/draft.json` using [example.json](../example.json) as the schema. The example contains fictional data. Open [review.html](../review.html) **from your local copy** and select the draft and matching video. No server is required. If your browser cannot decode HEVC, make a local H.264 proxy with identical timing. Download `review.json` before closing. Reload the latest download to resume. The reviewer also imports drafts from the earlier Spanish version and writes the current English field names.

## Resolve identity before assigning names

1. Group compatible fragments into persistent IDs such as J01 and J02. Store the source mapping, interval, team and confidence. Reject merges when two people appear simultaneously. Separate substitutes, spectators and referees.
2. Prepare a local contact sheet with three to five clear crops per ID. Include the beginning, middle and end, plus both sides of occlusions, clothing changes and team switches. Use cues such as bibs, socks and jersey numbers. Do not use face recognition.
3. Populate `hint` and `samples_s`. The reviewer can jump to those timestamps, assign aliases or request merges and splits in a note. An empty name is valid. Two people can have the same name. Use IDs as keys.
4. Have the agent clarify ambiguous notes and apply fragment corrections. The page edits JSON. It does not rerun tracking. Keep a versioned mapping table. Show affected identities again before recalculating metrics.

## Review the finish separately from the restart

- Search for approaches to goal, plausible trajectories and restarts near the center. Group duplicate candidates. For unmatched kickoffs, look back to find the finish. Check for the opening kickoff, halftime, stoppages, returns of possession and camera cuts.
- Show the goalmouth from eight seconds before to three seconds after the candidate at normal speed. Offer pause, zoom and small steps. Pan across the frame, adjust `t_s` and jump to `restart_s` separately. Extend the window if the goal is missing. A kickoff helps locate the play but cannot identify the scorer.
- Set `status` to `possible`, `confirmed` or `rejected`. Retain the evidence, original and corrected times, separate initial confidence for goal and scorer, and the source of corrections. Leave `scorer` empty when the last touch is unclear. Record explicit scorer confirmation in `note`. Proximity alone is insufficient. Check the player’s team at that instant.
- Add omitted goals as new candidates without losing prior decisions. After each review, sort by video time, check boundaries, team and duplicates, then recalculate the running score from the validated starting score. Label it partial if the start is missing. Count confirmed goals only. Show possible goals separately.
- Export `goals.json` and `goals.csv`. Reconcile the final score with team totals. Retain goals without a known scorer and deduplicate across blocks. Rebuild the dashboard, clips and scoreboard from this single table.
