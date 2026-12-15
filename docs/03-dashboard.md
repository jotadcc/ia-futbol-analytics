# 3 · Metrics and dashboard

## One source of truth

Generate a versioned `match.json` and corresponding CSVs in private storage. Document keys, units, denominators, provenance, confidence and missing values. Keep dense positions separate from summaries. Use Python or SQL to give the agent small aggregates.

| Table | Granularity and minimum fields |
| --- | --- |
| match | Frame rate, scale, origin, valid intervals, ends by segment, cuts, method and coverage |
| players | One row per person with ID, optional alias and totals |
| team_intervals | ID, team, role, inclusive start and exclusive end |
| players_by_team | Totals per player and team using the relevant intervals |
| goals | Video second, team, optional scorer, status, confidence, evidence and running score |
| events, receptions | Type, start and end, IDs, team, coordinates, in_play and confidence |
| teams, passing_network | Team totals and directed edges between teammates at the time of the pass |
| by_minute, player_by_minute | Video minute, seconds in play, ball visibility, assigned time and counts |
| heatmap | Player or team ID, x/y cell and valid seconds |
| positions_2hz, ball_2hz | Optional lightweight replay CSVs with timestamps and observed flags |

1. Run `pitch-replay stats` on the native clip. Save the untouched output. Compare against your own tables and explain differences in scale, filtering and identity. Split a player’s contributions by team interval. Never credit the entire distance to both teams.
2. Smooth positions using actual video timestamps. Drop discontinuities. Sum displacement only between consecutive valid samples. Speed in km/h equals 3.6 × meters / seconds. Report visible minutes, meters per minute, mean speed, a robust maximum and sprint rules including threshold, minimum duration and hysteresis. A starting definition is above 15 km/h for at least one second. Inspect peaks visually. Without a physical scale, use normalized units or omit the metric.
3. Use only `in_play=true` events. Require plausible proximity, continuity and stable control to assign possession. Distinguish missing, contested and assigned ball time. Team A possession equals A / (A + B) using assigned seconds. Return null for a zero denominator. Show coverage beside percentages. Dim minutes with poor visibility and explain the threshold.
4. A controlled transfer between different teammates may be a pass. Require evidence of an attempted pass before recording an interception. A loss is not automatically a failed pass. Distinguish completions, interceptions, duels, controls, first-time touches, recoveries and losses. Record definitions. Pass accuracy equals completions divided by classified attempts. Show volume and a configurable minimum for rankings. Keep doubtful cases separate. Do not infer assists, shots, saves or fouls from these tables.
5. Validate random samples across time, camera distance and confidence. Review independent windows for missed events. Report correct cases over reviewed cases for each task. Reconcile team, player and minute totals under the same filters.

## Local interface

Build a static dashboard in the user’s language. Support 360 px screens. Embed data safely or serve only on loopback. Never expose the video directory. Use text labels as well as color, high contrast and keyboard navigation. Treat names as plain text. Escape data before embedding JSON in HTML.

- Scoreboard and goal timeline with likely scorer, confidence and a pending-review filter. Use video timestamps and a prominent estimates notice.
- Team comparison, minute-by-minute possession and passes with coverage, plus a directed passing network with edges weighted by frequency.
- Configurable “My match” profile with authorized photo, individual profiles and comparison with the average of everyone else. Include per-minute values for players with fewer minutes.
- Sortable rankings, two-player comparison and heatmaps by player, team, half and full match. Weight cells by seconds. Keep orientation and scales comparable.
- Optional replay with lightweight positions, gaps where evidence is missing and an estimated-data indicator. Test team changes, unknown scorers, no passes and missing detections.

Before delivery, verify the final score, units, a reference player’s totals, updates after corrections and the absence of external requests.
