# FIFA World Cup 2026 - Semi-Final Fixtures

Source: official FIFA Fantasy app JSON, `https://play.fifa.com/json/fantasy/rounds.json`.

Checked: 2026-07-14.

The FIFA app JSON currently emits these kickoff timestamps with `+01:00` offsets. Because the user-facing Central Europe timezone in July is CEST (`UTC+02:00`), this file includes both the raw app timestamp and the converted CEST display time used for fantasy cascade planning.

| Match | Fixture | Date | Kickoff (CEST) | Kickoff (ET) | Raw FIFA timestamp | Venue |
|---|---|---|---:|---:|---|---|
| 101 | France vs Spain | Tue, July 14 | 21:00 | 3:00 PM | `2026-07-14T20:00:00+01:00` | AT&T Stadium, Arlington |
| 102 | England vs Argentina | Wed, July 15 | 21:00 | 3:00 PM | `2026-07-15T20:00:00+01:00` | Mercedes-Benz Stadium, Atlanta |

## Fantasy Planning Notes

- The cascade order is: France/Spain -> England/Argentina.
- France and Spain players must generally start if selected; they cannot be used as later rescue subs.
- England and Argentina players are the only late manual-substitution and captaincy-insurance window.
- With only two matches remaining, avoid benching high-ceiling late players unless the early starters are materially safer.
