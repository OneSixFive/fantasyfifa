# Quarter-Finals Player Prices - Official FIFA

Checked: 2026-07-09 17:30 CEST.

Source of truth: the live FIFA Fantasy app at `https://play.fifa.com/fantasy/team`, using official JSON resources:

- Players: `https://play.fifa.com/json/fantasy/players.json`
- Squads: `https://play.fifa.com/json/fantasy/squads.json`
- Rounds/fixtures: `https://play.fifa.com/json/fantasy/rounds.json`

The player endpoint response headers showed `last-modified: Thu, 09 Jul 2026 15:04:23 GMT` and `cache-control: max-age=15`. The browser team page is used only to verify the official app source/prices, not as the saved fantasy squad state.

## Current Starting Squad Price Check

| Pos | Squad name | Official FIFA player | Team | Price | Status | QF fixture | Selected | Total pts |
|---|---|---|---|---:|---|---|---:|---:|
| GK | Pickford | Jordan Pickford | England | $4.8m | playing | Norway v England, 11 Jul 23:00 CEST | 16.8% | 20 |
| DEF | Mazraoui | Noussair Mazraoui | Morocco | $4.4m | playing | France v Morocco, 09 Jul 22:00 CEST | 3.3% | 23 |
| DEF | Upamecano | Dayot Upamecano | France | $5.3m | playing | France v Morocco, 09 Jul 22:00 CEST | 13.0% | 27 |
| DEF | Saliba | William Saliba | France | $5.3m | playing | France v Morocco, 09 Jul 22:00 CEST | 15.1% | 23 |
| MID | Lamine Yamal | Lamine Yamal | Spain | $10.0m | playing | Spain v Belgium, 10 Jul 21:00 CEST | 38.0% | 18 |
| MID | Barcola | Bradley Barcola | France | $8.0m | playing | France v Morocco, 09 Jul 22:00 CEST | 5.7% | 29 |
| MID | Saibari | Ismael Saibari | Morocco | $6.8m | playing | France v Morocco, 09 Jul 22:00 CEST | 16.8% | 32 |
| MID | Vinicius Junior | Vinícius Júnior | Brazil | $10.0m | eliminated | No QF fixture | 20.9% | 39 |
| FWD | Messi | Lionel Messi | Argentina | $10.0m | playing | Argentina v Switzerland, 12 Jul 03:00 CEST | 55.0% | 61 |
| FWD | Oyarzabal | Mikel Oyarzabal | Spain | $8.1m | playing | Spain v Belgium, 10 Jul 21:00 CEST | 13.9% | 35 |
| FWD | Mbappe | Kylian Mbappé | France | $10.5m | playing | France v Morocco, 09 Jul 22:00 CEST | 70.2% | 59 |
| GK | Freese | Matt Freese | USA | $4.2m | eliminated | No QF fixture | 2.8% | 21 |
| DEF | Medina | Facundo Medina | Argentina | $4.0m | playing | Argentina v Switzerland, 12 Jul 03:00 CEST | 15.2% | 23 |
| DEF | Cucurella | Marc Cucurella | Spain | $5.1m | playing | Spain v Belgium, 10 Jul 21:00 CEST | 47.1% | 44 |
| MID | Bellingham | Jude Bellingham | England | $8.3m | playing | Norway v England, 11 Jul 23:00 CEST | 38.3% | 42 |

Official listed squad cost: **$104.8m**.

Bank against a **$105.0m** budget: **$0.2m**.

## Starting Squad Issues

- Vinicius Junior (Brazil) is marked **eliminated** and has no QF fixture.
- Freese (USA) is marked **eliminated** and has no QF fixture.
- France vs Morocco players play first, so they are poor bench-insurance candidates; start them if selected.
- Argentina vs Switzerland players play last, so they are the strongest late manual-substitution and captaincy-insurance candidates.

## Active Quarter-Final Candidate Pool

This is a concise price reference for active QF players, prioritizing total points and ownership. Query the official feed directly for any omitted punt.

### GK

| Player | Team | Price | Status | Selected | Total pts | QF fixture |
|---|---|---:|---|---:|---:|---|
| Unai Simón | Spain | $5.0m | playing | 17.7% | 35 | Spain v Belgium, 10 Jul 21:00 CEST |
| Mike Maignan | France | $5.0m | playing | 18.2% | 30 | France v Morocco, 09 Jul 22:00 CEST |
| Gregor Kobel | Switzerland | $4.7m | playing | 3.7% | 28 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Yassine Bounou | Morocco | $4.7m | playing | 5.6% | 21 | France v Morocco, 09 Jul 22:00 CEST |
| Jordan Pickford | England | $4.8m | playing | 16.8% | 20 | Norway v England, 11 Jul 23:00 CEST |
| Emiliano Martínez | Argentina | $5.0m | playing | 36.1% | 19 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Thibaut Courtois | Belgium | $4.9m | playing | 9.5% | 16 | Spain v Belgium, 10 Jul 21:00 CEST |
| Ørjan Nyland | Norway | $4.2m | playing | 3.0% | 14 | Norway v England, 11 Jul 23:00 CEST |
| David Raya | Spain | $5.0m | playing | 7.3% | 0 | Spain v Belgium, 10 Jul 21:00 CEST |
| Ahmed Tagnaouti | Morocco | $3.5m | playing | 1.5% | 0 | France v Morocco, 09 Jul 22:00 CEST |
| Senne Lammens | Belgium | $4.6m | playing | 1.0% | 0 | Spain v Belgium, 10 Jul 21:00 CEST |
| Sander Tangvik | Norway | $3.5m | playing | 0.9% | 0 | Norway v England, 11 Jul 23:00 CEST |
| Joan García | Spain | $4.0m | playing | 0.9% | 0 | Spain v Belgium, 10 Jul 21:00 CEST |
| Mike Penders | Belgium | $3.5m | playing | 0.8% | 0 | Spain v Belgium, 10 Jul 21:00 CEST |
| Robin Risser | France | $3.5m | playing | 0.6% | 0 | France v Morocco, 09 Jul 22:00 CEST |
| James Trafford | England | $4.0m | playing | 0.5% | 0 | Norway v England, 11 Jul 23:00 CEST |
| Dean Henderson | England | $4.2m | playing | 0.3% | 0 | Norway v England, 11 Jul 23:00 CEST |
| Marvin Keller | Switzerland | $3.7m | playing | 0.2% | 0 | Argentina v Switzerland, 12 Jul 03:00 CEST |

### DEF

| Player | Team | Price | Status | Selected | Total pts | QF fixture |
|---|---|---:|---|---:|---:|---|
| Marc Cucurella | Spain | $5.1m | playing | 47.1% | 44 | Spain v Belgium, 10 Jul 21:00 CEST |
| Aymeric Laporte | Spain | $5.5m | playing | 19.1% | 42 | Spain v Belgium, 10 Jul 21:00 CEST |
| Pau Cubarsí | Spain | $5.0m | playing | 13.3% | 35 | Spain v Belgium, 10 Jul 21:00 CEST |
| Pedro Porro | Spain | $5.5m | playing | 9.2% | 32 | Spain v Belgium, 10 Jul 21:00 CEST |
| Achraf Hakimi | Morocco | $6.0m | playing | 33.8% | 31 | France v Morocco, 09 Jul 22:00 CEST |
| Ricardo Rodríguez | Switzerland | $4.5m | playing | 2.4% | 31 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Lisandro Martínez | Argentina | $4.6m | playing | 22.4% | 30 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Issa Diop | Morocco | $4.5m | playing | 2.3% | 29 | France v Morocco, 09 Jul 22:00 CEST |
| Dayot Upamecano | France | $5.3m | playing | 13.0% | 27 | France v Morocco, 09 Jul 22:00 CEST |
| Lucas Digne | France | $5.0m | playing | 5.6% | 27 | France v Morocco, 09 Jul 22:00 CEST |
| Jules Koundé | France | $5.4m | playing | 11.1% | 25 | France v Morocco, 09 Jul 22:00 CEST |
| Manuel Akanji | Switzerland | $5.0m | playing | 3.0% | 24 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Facundo Medina | Argentina | $4.0m | playing | 15.2% | 23 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| William Saliba | France | $5.3m | playing | 15.1% | 23 | France v Morocco, 09 Jul 22:00 CEST |
| Noussair Mazraoui | Morocco | $4.4m | playing | 3.3% | 23 | France v Morocco, 09 Jul 22:00 CEST |
| Nico Elvedi | Switzerland | $4.3m | playing | 1.4% | 23 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Cristian Romero | Argentina | $4.9m | playing | 8.9% | 22 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Ezri Konsa | England | $4.8m | playing | 5.4% | 22 | Norway v England, 11 Jul 23:00 CEST |

### MID

| Player | Team | Price | Status | Selected | Total pts | QF fixture |
|---|---|---:|---|---:|---:|---|
| Ousmane Dembélé | France | $10.0m | playing | 44.3% | 44 | France v Morocco, 09 Jul 22:00 CEST |
| Jude Bellingham | England | $8.3m | playing | 38.3% | 42 | Norway v England, 11 Jul 23:00 CEST |
| Johan Manzambi | Switzerland | $5.6m | playing | 10.7% | 35 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Leandro Trossard | Belgium | $6.6m | playing | 9.1% | 34 | Spain v Belgium, 10 Jul 21:00 CEST |
| Ismael Saibari | Morocco | $6.8m | playing | 16.8% | 32 | France v Morocco, 09 Jul 22:00 CEST |
| Rubén Vargas | Switzerland | $6.8m | playing | 2.4% | 32 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Brahim Díaz | Morocco | $6.4m | playing | 5.6% | 31 | France v Morocco, 09 Jul 22:00 CEST |
| Michael Olise | France | $9.5m | playing | 47.4% | 29 | France v Morocco, 09 Jul 22:00 CEST |
| Bradley Barcola | France | $8.0m | playing | 5.7% | 29 | France v Morocco, 09 Jul 22:00 CEST |
| Youri Tielemans | Belgium | $6.1m | playing | 3.3% | 28 | Spain v Belgium, 10 Jul 21:00 CEST |
| Alexis Mac Allister | Argentina | $6.6m | playing | 8.5% | 25 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Álex Baena | Spain | $6.0m | playing | 6.4% | 25 | Spain v Belgium, 10 Jul 21:00 CEST |
| Charles De Ketelaere | Belgium | $5.6m | playing | 2.3% | 24 | Spain v Belgium, 10 Jul 21:00 CEST |
| Azzedine Ounahi | Morocco | $6.2m | playing | 0.7% | 24 | France v Morocco, 09 Jul 22:00 CEST |
| Hans Vanaken | Belgium | $5.5m | playing | 0.4% | 24 | Spain v Belgium, 10 Jul 21:00 CEST |
| Martin Ødegaard | Norway | $7.7m | playing | 5.8% | 22 | Norway v England, 11 Jul 23:00 CEST |
| Anthony Gordon | England | $7.0m | playing | 4.7% | 21 | Norway v England, 11 Jul 23:00 CEST |
| Bukayo Saka | England | $9.5m | playing | 4.5% | 21 | Norway v England, 11 Jul 23:00 CEST |

### FWD

| Player | Team | Price | Status | Selected | Total pts | QF fixture |
|---|---|---:|---|---:|---:|---|
| Lionel Messi | Argentina | $10.0m | playing | 55.0% | 61 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Kylian Mbappé | France | $10.5m | playing | 70.2% | 59 | France v Morocco, 09 Jul 22:00 CEST |
| Erling Haaland | Norway | $10.5m | playing | 31.5% | 51 | Norway v England, 11 Jul 23:00 CEST |
| Harry Kane | England | $10.5m | playing | 44.2% | 45 | Norway v England, 11 Jul 23:00 CEST |
| Mikel Oyarzabal | Spain | $8.1m | playing | 13.9% | 35 | Spain v Belgium, 10 Jul 21:00 CEST |
| Breel Embolo | Switzerland | $7.5m | playing | 1.6% | 35 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Romelu Lukaku | Belgium | $7.4m | playing | 1.9% | 30 | Spain v Belgium, 10 Jul 21:00 CEST |
| Soufiane Rahimi | Morocco | $5.6m | playing | 0.6% | 24 | France v Morocco, 09 Jul 22:00 CEST |
| Lautaro Martínez | Argentina | $8.8m | playing | 2.7% | 20 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Andreas Schjelderup | Norway | $6.2m | playing | 0.3% | 19 | Norway v England, 11 Jul 23:00 CEST |
| Dan Ndoye | Switzerland | $6.8m | playing | 0.3% | 18 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Noni Madueke | England | $6.1m | playing | 0.4% | 9 | Norway v England, 11 Jul 23:00 CEST |
| Gessime Yassine | Morocco | $4.0m | playing | 0.3% | 9 | France v Morocco, 09 Jul 22:00 CEST |
| Ferran Torres | Spain | $7.8m | playing | 1.9% | 8 | Spain v Belgium, 10 Jul 21:00 CEST |
| Julián Alvarez | Argentina | $8.6m | playing | 7.8% | 7 | Argentina v Switzerland, 12 Jul 03:00 CEST |
| Alexander Sørloth | Norway | $6.8m | playing | 0.8% | 7 | Norway v England, 11 Jul 23:00 CEST |
| Chemsdine Talbi | Morocco | $4.4m | playing | 0.1% | 7 | France v Morocco, 09 Jul 22:00 CEST |
| Dodi Lukébakio | Belgium | $5.9m | playing | 0.1% | 5 | Spain v Belgium, 10 Jul 21:00 CEST |

## Quick Query

Use this to verify any candidate not listed above:

```bash
jq -n --slurpfile players <(curl -sL https://play.fifa.com/json/fantasy/players.json) \
  --slurpfile squads <(curl -sL https://play.fifa.com/json/fantasy/squads.json) '
  ($squads[0] | map({(.id|tostring): .}) | add) as $sq |
  $players[0]
  | map(. + {team: $sq[(.squadId|tostring)].name})
  | map(select((.knownName // .lastName // .firstName // "") | ascii_downcase | contains("mbapp")))
  | map({id, firstName, lastName, knownName, team, position, price, status, percentSelected, totalPoints: .stats.totalPoints})
'
```
