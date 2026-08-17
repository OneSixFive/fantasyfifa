# Round of 16 Player Prices - Official FIFA

Checked: 2026-07-04 13:48 CEST.

Source of truth: the live FIFA Fantasy app at `https://play.fifa.com/fantasy/team`, using its official JSON resources:

- Players: `https://play.fifa.com/json/fantasy/players.json`
- Squads: `https://play.fifa.com/json/fantasy/squads.json`
- Rounds/fixtures: `https://play.fifa.com/json/fantasy/rounds.json`

The player endpoint response was last modified on 2026-07-04 11:04:23 GMT and had `cache-control: max-age=15`. The browser team page was a blank team, so this file is for prices/player metadata only, not the user's actual saved fantasy state.

## Current Squad Price Check

| Pos | Squad name | Official FIFA player | Team | Price | Status | R16 fixture | Selected | Total pts |
|---|---|---|---|---:|---|---|---:|---:|
| GK | Pickford | Jordan Pickford | England | $4.8m | playing | MEX v ENG, 6 Jul 02:00 CEST | 16.3% | 18 |
| DEF | Johnston | Alistair Johnston | Canada | $4.0m | playing | CAN v MAR, 4 Jul 19:00 CEST | 1.2% | 20 |
| DEF | Upamecano | Dayot Upamecano | France | $5.3m | playing | PAR v FRA, 4 Jul 23:00 CEST | 7.8% | 20 |
| DEF | Kimmich | Joshua Kimmich | Germany | $5.5m | eliminated | No R16 fixture | 18.7% | 14 |
| MID | Lamine Yamal | Lamine Yamal | Spain | $10.0m | playing | POR v ESP, 6 Jul 21:00 CEST | 38.1% | 14 |
| MID | Wirtz | Florian Wirtz | Germany | $7.5m | eliminated | No R16 fixture | 9.3% | 17 |
| MID | Bellingham | Jude Bellingham | England | $8.3m | playing | MEX v ENG, 6 Jul 02:00 CEST | 24.2% | 27 |
| MID | Vinicius Junior | Vinicius Junior | Brazil | $10.0m | playing | BRA v NOR, 5 Jul 22:00 CEST | 43.5% | 37 |
| FWD | Messi | Lionel Messi | Argentina | $10.0m | playing | ARG v EGY, 7 Jul 18:00 CEST | 52.2% | 50 |
| FWD | Oyarzabal | Mikel Oyarzabal | Spain | $8.1m | playing | POR v ESP, 6 Jul 21:00 CEST | 11.1% | 33 |
| FWD | Mbappe | Kylian Mbappe | France | $10.5m | playing | PAR v FRA, 4 Jul 23:00 CEST | 67.4% | 50 |
| DEF | Medina | Facundo Medina | Argentina | $4.0m | playing | ARG v EGY, 7 Jul 18:00 CEST | 15.4% | 22 |
| DEF | Cucurella | Marc Cucurella | Spain | $5.1m | playing | POR v ESP, 6 Jul 21:00 CEST | 36.2% | 37 |
| MID | Joao Neves | Joao Neves | Portugal | $6.5m | playing | POR v ESP, 6 Jul 21:00 CEST | 4.5% | 17 |
| GK | Freese | Matt Freese | USA | $4.2m | playing | USA v BEL, 7 Jul 02:00 CEST | 4.2% | 21 |

Official squad cost: **$103.8m**.

Bank against the Round of 16 FIFA app budget of **$105.0m**: **$1.2m**.

## Optimization Notes

- Kimmich and Wirtz are officially marked `eliminated`; they should be treated as dead assets for Round of 16 planning.
- Use this official FIFA file for the current squad and query `players.json` directly for any transfer candidates.
- `rounds.json` uses internal fixture IDs. For human-facing schedule work, match by teams and kickoff time rather than assuming these IDs equal public match numbers.

## Quick Query

Use this pattern to verify any candidate price from the official feed:

```bash
jq -n --slurpfile players <(curl -sL https://play.fifa.com/json/fantasy/players.json) \
  --slurpfile squads <(curl -sL https://play.fifa.com/json/fantasy/squads.json) '
  ($squads[0] | map({(.id|tostring): .}) | add) as $sq |
  $players[0]
  | map(. + {team: $sq[(.squadId|tostring)].name})
  | map(select((.knownName // .lastName // "") | ascii_downcase | contains("mbapp")))
  | map({id, firstName, lastName, knownName, team, position, price, status, percentSelected, totalPoints: .stats.totalPoints})
'
```
