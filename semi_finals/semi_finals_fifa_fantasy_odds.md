# FIFA Fantasy Semi-finals Odds Tracker

Generated: 2026-07-14T12:12:30Z

## Scope

- Fixtures: `semi_finals/world_cup_2026_semi_finals_fixtures.md` (2 matches listed)
- Fantasy rules: `fifa_fantasy_2026_guidelines.pdf`
- Odds source: The Odds API sport key `soccer_fifa_world_cup`
- Regions requested: `us`
- Fixture timezone assumption for event matching: `Europe/Amsterdam`
- API status: fetched 2 matched events from The Odds API

## Relevant Markets

| Fantasy signal | Rule impact | Odds API market |
|---|---:|---|
| Clean sheets | GK/DEF +4, MID +1; GK/DEF lose points for goals conceded | `team_totals` / `alternate_team_totals` opponent Under 0.5; `btts` No as weaker proxy |
| Team attacking strength | Goal and assist upside for attackers | `team_totals`, `totals`, `h2h` |
| Match win/progression strength | Useful for captaincy and team stacking | `h2h` |
| Qualification | Qualification Booster gives +2 to starters who progress | `to_qualify` |
| Goals | GK +10, DEF +6, MID +5, FWD +4 | `player_goal_scorer_anytime` where available |
| Shots on target | MID/FWD +1 per shot on target | `player_shots_on_target` where available |
| Assists | All positions +3 | `player_assists` where available |
| Goalkeeper saves | GK +1 every 3 saves | `player_goalie_saves_alternate` where available |
| Tackles | MID +1 every 3 tackles | `player_tackles_alternate` where available |
| Cards | Yellow -1, red -3 | `player_to_receive_card`, `player_to_receive_red_card` where available |

Notes:

- The Odds API does not expose an official fantasy-points market for FIFA Fantasy. This file maps betting markets to scoring signals from the rules PDF.
- Clean-sheet odds are best approximated by opponent team total Under 0.5 when `team_totals` or `alternate_team_totals` is available. `btts` No is weaker because it only says both teams will not score, not which team keeps the clean sheet.
- Soccer player props in The Odds API documentation are listed for EPL, Ligue 1, Bundesliga, Serie A, La Liga, and MLS with limited US bookmaker coverage, so World Cup player props may be sparse or absent.

## Fixtures And Event Matching

| Group | PDF kickoff | Fixture | Odds API event |
|---|---:|---|---|
| SF-101 | 2026-07-14 21:00 | France vs Spain | `f9aa13a662d1658e5a02cfc06d6a2d73` - Spain at France (2026-07-14T19:00:00Z) |
| SF-102 | 2026-07-15 21:00 | England vs Argentina | `ced22494ae0bbb8cc4f7108bf6f493df` - Argentina at England (2026-07-15T19:00:00Z) |

## Quick Fantasy Angles

Strongest match-result favorites:

| Team | Fixture | Consensus probability | Best decimal | Books |
|---|---|---:|---:|---:|
| France | France vs Spain | 40.0% | 2.43 | 9 |
| England | England vs Argentina | 36.2% | 2.68 | 9 |
| Argentina | England vs Argentina | 31.3% | 3.14 | 9 |
| Spain | France vs Spain | 29.7% | 3.30 | 9 |

Best qualification probabilities:

| Team | Fixture | Consensus probability | Best decimal | Books |
|---|---|---:|---:|---:|
| France | France vs Spain | 57.5% | 1.70 | 7 |
| England | England vs Argentina | 53.8% | 1.86 | 7 |
| Argentina | England vs Argentina | 46.2% | 2.14 | 7 |
| Spain | France vs Spain | 42.5% | 2.36 | 7 |

Best direct clean-sheet proxies from opponent Under 0.5 team totals:

| Team | Fixture | Consensus probability | Best decimal | Books |
|---|---|---:|---:|---:|
| England | England vs Argentina | 33.0% | 3.00 | 2 |
| Argentina | England vs Argentina | 29.8% | 3.40 | 5 |
| France | France vs Spain | 29.1% | 3.40 | 5 |
| Spain | France vs Spain | 23.3% | 4.65 | 5 |

Highest goal environments by Over 2.5:

| Fixture | Consensus probability | Best decimal | Books |
|---|---:|---:|---:|
| France vs Spain | 49.7% | 1.95 | 7 |
| England vs Argentina | 40.8% | 2.32 | 2 |

## Odds Summary

### France vs Spain

- Event: `f9aa13a662d1658e5a02cfc06d6a2d73`
- API teams: Spain at France
- Commence time: 2026-07-14T19:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 40.0% (2.43, 9 books) | 30.4% (3.17, 9 books) | 29.7% (3.30, 9 books) |
| Total goals 2.5 | 49.7% (1.95, 7 books 2.5) | - | 50.7% (1.91, 8 books 2.5) |
| Both teams score | 57.3% (1.69, 5 books) | - | 42.7% (2.25, 5 books) |
| Qualification | 57.5% (1.70, 7 books) | - | 42.5% (2.36, 7 books) |
| Clean-sheet proxy | 29.1% (3.40, 5 books 0.5) | BTTS No: 42.7% (2.25, 5 books) | 23.3% (4.65, 5 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Kylian Mbappe | Yes | - | 47.4% | 2.15 | 5 |
| Mikel Oyarzabal | Yes | - | 33.8% | 3.00 | 5 |
| Borja Iglesias | Yes | - | 29.4% | 3.45 | 3 |
| Lamine Yamal | Yes | - | 29.2% | 3.70 | 5 |
| Ousmane Dembele | Yes | - | 28.6% | 3.70 | 5 |
| Jean-Philippe Mateta | Yes | - | 27.8% | 3.90 | 3 |
| Marcus Thuram | Yes | - | 27.2% | 3.90 | 3 |
| Ferran Torres Garcia | Yes | - | 25.7% | 4.00 | 3 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Kylian Mbappe | Over | 0.5 | 88.9% | 1.14 | 2 |
| Lamine Yamal | Over | 0.5 | 75.5% | 1.33 | 2 |
| Mikel Oyarzabal | Over | 0.5 | 68.3% | 1.50 | 2 |
| Nico Williams | Over | 0.5 | 61.7% | 1.62 | 1 |
| Kylian Mbappe | Over | 1.5 | 61.3% | 1.70 | 2 |
| Ousmane Dembele | Over | 0.5 | 60.8% | 1.67 | 2 |
| Desire Doue | Over | 0.5 | 57.8% | 1.75 | 2 |
| Mikel Merino | Over | 0.5 | 57.5% | 1.74 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Michael Olise | Over | 0.5 | 30.3% | 3.30 | 1 |
| Lamine Yamal | Over | 0.5 | 25.0% | 4.00 | 1 |
| Kylian Mbappe | Over | 0.5 | 22.7% | 4.40 | 1 |
| Desire Doue | Over | 0.5 | 20.8% | 4.80 | 1 |
| Ousmane Dembele | Over | 0.5 | 20.8% | 4.80 | 1 |
| Bradley Barcola | Over | 0.5 | 20.0% | 5.00 | 1 |
| Nico Williams | Over | 0.5 | 20.0% | 5.00 | 1 |
| Fabian Ruiz | Over | 0.5 | 18.2% | 5.50 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Mike Maignan | Over | 0.5 | 96.2% | 1.04 | 1 |
| Unai Simon | Over | 1.5 | 86.6% | 1.17 | 2 |
| Mike Maignan | Over | 1.5 | 83.4% | 1.24 | 2 |
| Unai Simon | Over | 2.5 | 66.8% | 1.56 | 2 |
| Mike Maignan | Over | 2.5 | 61.6% | 1.74 | 2 |
| Unai Simon | Over | 3.5 | 45.4% | 2.35 | 2 |
| Mike Maignan | Over | 3.5 | 39.8% | 2.85 | 2 |
| Unai Simon | Over | 4.5 | 26.7% | 4.10 | 2 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Rodri | Over | 0.5 | 97.6% | 1.04 | 2 |
| Aurelien Tchouameni | Over | 0.5 | 97.1% | 1.04 | 2 |
| Eric Garcia Martret | Over | 0.5 | 96.6% | 1.05 | 2 |
| Lucas Digne | Over | 0.5 | 96.2% | 1.04 | 1 |
| Pedro Porro | Over | 0.5 | 96.2% | 1.04 | 1 |
| Marc Cucurella | Over | 0.5 | 95.7% | 1.07 | 2 |
| Marc Pubill | Over | 0.5 | 95.7% | 1.07 | 2 |
| N'Golo Kante | Over | 0.5 | 95.7% | 1.05 | 2 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Pablo Martin Paez Gavira | Yes | - | 32.0% | 3.15 | 2 |
| Alejandro Baena | Yes | - | 31.1% | 3.70 | 2 |
| Mikel Merino | Yes | - | 27.8% | 3.70 | 2 |
| Manu Kone | Yes | - | 27.8% | 3.60 | 1 |
| Yeremy Pino | Yes | - | 26.0% | 4.00 | 2 |
| Theo Hernandez | Yes | - | 25.8% | 4.00 | 2 |
| Lucas Hernandez | Yes | - | 25.5% | 3.95 | 2 |
| Aurelien Tchouameni | Yes | - | 25.4% | 4.10 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Manu Kone | Yes | - | 2.9% | 34.00 | 1 |
| Alejandro Baena | Yes | - | 2.9% | 36.00 | 2 |
| Lucas Hernandez | Yes | - | 2.7% | 51.00 | 2 |
| Dayot Upamecano | Yes | - | 2.6% | 46.00 | 2 |
| Mikel Merino | Yes | - | 2.6% | 46.00 | 2 |
| Theo Hernandez | Yes | - | 2.6% | 46.00 | 2 |
| Pedro Porro | Yes | - | 2.4% | 56.00 | 2 |
| Yeremy Pino | Yes | - | 2.3% | 46.00 | 2 |

### England vs Argentina

- Event: `ced22494ae0bbb8cc4f7108bf6f493df`
- API teams: Argentina at England
- Commence time: 2026-07-15T19:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 36.2% (2.68, 9 books) | 32.5% (3.00, 9 books) | 31.3% (3.14, 9 books) |
| Total goals 2.5 | 40.8% (2.32, 2 books 2.5) | - | 59.2% (1.61, 2 books 2.5) |
| Both teams score | 50.1% (1.93, 5 books) | - | 49.9% (1.96, 5 books) |
| Qualification | 53.8% (1.86, 7 books) | - | 46.2% (2.14, 7 books) |
| Clean-sheet proxy | 33.0% (3.00, 2 books 0.5) | BTTS No: 49.9% (1.96, 5 books) | 29.8% (3.40, 5 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lionel Messi | Yes | - | 40.4% | 2.55 | 5 |
| Harry Kane | Yes | - | 39.9% | 2.60 | 5 |
| Ollie Watkins | Yes | - | 31.2% | 3.20 | 3 |
| Ivan Toney | Yes | - | 30.9% | 3.25 | 3 |
| Julian Alvarez | Yes | - | 25.6% | 4.20 | 5 |
| Lautaro Martinez | Yes | - | 25.5% | 4.20 | 4 |
| Jude Bellingham | Yes | - | 24.7% | 4.20 | 5 |
| Jose Manuel Alberto Lopez | Yes | - | 23.4% | 4.50 | 3 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lionel Messi | Over | 0.5 | 78.9% | 1.32 | 2 |
| Harry Kane | Over | 0.5 | 75.2% | 1.36 | 2 |
| Jude Bellingham | Over | 0.5 | 64.6% | 1.59 | 2 |
| Julian Alvarez | Over | 0.5 | 58.5% | 1.92 | 2 |
| Marcus Rashford | Over | 0.5 | 54.6% | 1.83 | 1 |
| Lautaro Martinez | Over | 0.5 | 51.5% | 1.94 | 1 |
| Noni Madueke | Over | 0.5 | 50.0% | 2.10 | 2 |
| Anthony Gordon | Over | 0.5 | 47.9% | 2.25 | 2 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lionel Messi | Over | 0.5 | 29.4% | 3.40 | 1 |
| Noni Madueke | Over | 0.5 | 21.7% | 4.60 | 1 |
| Marcus Rashford | Over | 0.5 | 21.3% | 4.70 | 1 |
| Reece James | Over | 0.5 | 20.0% | 5.00 | 1 |
| Anthony Gordon | Over | 0.5 | 19.2% | 5.20 | 1 |
| Bukayo Saka | Over | 0.5 | 17.9% | 5.60 | 1 |
| Julian Alvarez | Over | 0.5 | 17.9% | 5.60 | 1 |
| Declan Rice | Over | 0.5 | 16.7% | 6.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Damian Emiliano Martinez | Over | 0.5 | 97.1% | 1.03 | 1 |
| Jordan Pickford | Over | 0.5 | 96.2% | 1.04 | 1 |
| Damian Emiliano Martinez | Over | 1.5 | 81.6% | 1.23 | 2 |
| Jordan Pickford | Over | 1.5 | 78.7% | 1.28 | 2 |
| Damian Emiliano Martinez | Over | 2.5 | 59.2% | 1.69 | 1 |
| Jordan Pickford | Over | 2.5 | 54.8% | 1.88 | 2 |
| Damian Emiliano Martinez | Over | 3.5 | 36.0% | 2.80 | 2 |
| Jordan Pickford | Over | 3.5 | 32.6% | 3.20 | 2 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Exequiel Palacios | Over | 0.5 | 97.1% | 1.03 | 1 |
| Elliot Anderson | Over | 0.5 | 96.2% | 1.04 | 1 |
| Alexis Mac Allister | Over | 0.5 | 95.2% | 1.05 | 1 |
| Cristian Romero | Over | 0.5 | 94.3% | 1.06 | 1 |
| Declan Rice | Over | 0.5 | 94.3% | 1.06 | 1 |
| Enzo Fernandez | Over | 0.5 | 94.3% | 1.06 | 1 |
| Nahuel Molina | Over | 0.5 | 94.3% | 1.06 | 1 |
| Djed Spence | Over | 0.5 | 93.5% | 1.07 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Leandro Paredes | Yes | - | 28.6% | 3.50 | 2 |
| Cristian Romero | Yes | - | 28.0% | 3.75 | 2 |
| Nicolas Otamendi | Yes | - | 27.6% | 3.75 | 2 |
| Facundo Medina | Yes | - | 26.9% | 3.80 | 2 |
| Jude Bellingham | Yes | - | 25.5% | 4.00 | 2 |
| Dan Burn | Yes | - | 25.0% | 4.30 | 2 |
| Ivan Toney | Yes | - | 23.8% | 4.50 | 2 |
| Elliot Anderson | Yes | - | 23.6% | 4.80 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Leandro Paredes | Yes | - | 2.9% | 41.00 | 2 |
| Nicolas Otamendi | Yes | - | 2.8% | 46.00 | 2 |
| Cristian Romero | Yes | - | 2.6% | 46.00 | 2 |
| Lisandro Martinez | Yes | - | 2.4% | 71.00 | 2 |
| Gonzalo Montiel | Yes | - | 2.4% | 56.00 | 2 |
| Nicolas Gonzalez | Yes | - | 2.4% | 56.00 | 2 |
| Facundo Medina | Yes | - | 2.3% | 46.00 | 2 |
| Jude Bellingham | Yes | - | 2.3% | 46.00 | 2 |

## API Details

- Markets requested: `h2h,to_qualify,totals,btts,team_totals,alternate_team_totals,player_goal_scorer_anytime,player_shots_on_target,player_assists,player_goalie_saves_alternate,player_tackles_alternate,player_to_receive_card,player_to_receive_red_card`
- The `/events` endpoint is used first to map PDF fixtures to Odds API event IDs.
- The `/events/{eventId}/odds` endpoint is then used for the requested markets.
- Displayed team-market probabilities are consensus no-vig probabilities within each bookmaker market group, averaged across bookmakers. One-sided player-prop rows use implied probability from the best listed decimal price. Best decimal odds are the maximum listed price across returned bookmakers.

Quota headers observed:

- events call cost 0 credits; remaining 231
- France vs Spain: cost 13 credits; remaining 218
- England vs Argentina: cost 13 credits; remaining 205

References:

- The Odds API docs: https://the-odds-api.com/liveapi/guides/v4/
- The Odds API betting markets: https://the-odds-api.com/sports-odds-data/betting-markets.html
- The Odds API sport keys: https://the-odds-api.com/sports-odds-data/sports-apis.html
