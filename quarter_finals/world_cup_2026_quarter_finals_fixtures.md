# FIFA World Cup 2026 - Quarter-Final Fixtures

Source: official FIFA Fantasy app JSON, `https://play.fifa.com/json/fantasy/rounds.json`.

Checked: 2026-07-09.

The FIFA app JSON currently emits these kickoff timestamps with `+01:00` offsets. Because the user-facing Central Europe timezone in July is CEST (`UTC+02:00`), this file includes both the raw app timestamp and the converted CEST display time used for fantasy cascade planning.

| Match | Fixture | Date | Kickoff (CEST) | Kickoff (ET) | Raw FIFA timestamp | Venue |
|---|---|---|---:|---:|---|---|
| 97 | France vs Morocco | Thu, July 9 | 22:00 | 4:00 PM | `2026-07-09T21:00:00+01:00` | Gillette Stadium, Foxborough |
| 99 | Spain vs Belgium | Fri, July 10 | 21:00 | 3:00 PM | `2026-07-10T20:00:00+01:00` | SoFi Stadium, Inglewood |
| 98 | Norway vs England | Sat, July 11 | 23:00 | 5:00 PM | `2026-07-11T22:00:00+01:00` | Hard Rock Stadium, Miami Gardens |
| 100 | Argentina vs Switzerland | Sun, July 12 | 03:00 | Sat, 9:00 PM | `2026-07-12T02:00:00+01:00` | GEHA Field at Arrowhead Stadium, Kansas City |

## Fantasy Planning Notes

- The round opens with France vs Morocco, so confirmed lineups for that fixture should be available before the quarter-final lock window.
- The cascade order is: France/Morocco -> Spain/Belgium -> Norway/England -> Argentina/Switzerland.
- Argentina vs Switzerland is the final fixture and is therefore the strongest late manual-substitution and captaincy-insurance window.
- France and Morocco players cannot be used as later bench insurance because they play first; they should generally start if selected.
