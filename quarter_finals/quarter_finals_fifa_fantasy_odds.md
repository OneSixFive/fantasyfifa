# FIFA Fantasy Quarter-finals Odds Tracker

Generated: 2026-07-09T15:30:53Z

## Scope

- Fixtures: `quarter_finals/world_cup_2026_quarter_finals_fixtures.md` (4 matches listed)
- Fantasy rules: `fifa_fantasy_2026_guidelines.pdf`
- Odds source: The Odds API sport key `soccer_fifa_world_cup`
- Regions requested: `us`
- Fixture timezone assumption for event matching: `Europe/Amsterdam`
- API status: fetched 4 matched events from The Odds API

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
| QF-97 | 2026-07-09 22:00 | France vs Morocco | `b6e926d7f026782b9cab2fa02b823d92` - Morocco at France (2026-07-09T20:00:00Z) |
| QF-99 | 2026-07-10 21:00 | Spain vs Belgium | `fca257de4583bd4bc592e8b2a8f24ad7` - Belgium at Spain (2026-07-10T19:00:00Z) |
| QF-98 | 2026-07-11 23:00 | Norway vs England | `e66e4478b739fa0657a7a11235e1fcee` - England at Norway (2026-07-11T21:00:00Z) |
| QF-100 | 2026-07-12 03:00 | Argentina vs Switzerland | `200d9cd5eda092c7eb778cc104cd2fd2` - Switzerland at Argentina (2026-07-12T01:00:00Z) |

## Quick Fantasy Angles

Strongest match-result favorites:

| Team | Fixture | Consensus probability | Best decimal | Books |
|---|---|---:|---:|---:|
| France | France vs Morocco | 60.2% | 1.60 | 9 |
| Spain | Spain vs Belgium | 58.1% | 1.66 | 9 |
| Argentina | Argentina vs Switzerland | 56.1% | 1.71 | 9 |
| England | Norway vs England | 51.4% | 1.87 | 9 |
| Norway | Norway vs England | 22.7% | 4.36 | 9 |
| Belgium | Spain vs Belgium | 17.6% | 5.65 | 9 |
| Switzerland | Argentina vs Switzerland | 17.1% | 5.90 | 9 |
| Morocco | France vs Morocco | 15.2% | 6.77 | 9 |

Best qualification probabilities:

| Team | Fixture | Consensus probability | Best decimal | Books |
|---|---|---:|---:|---:|
| France | France vs Morocco | 75.9% | 1.29 | 7 |
| Spain | Spain vs Belgium | 72.7% | 1.32 | 7 |
| Argentina | Argentina vs Switzerland | 72.5% | 1.33 | 7 |
| England | Norway vs England | 65.6% | 1.51 | 7 |
| Norway | Norway vs England | 34.4% | 2.90 | 7 |
| Switzerland | Argentina vs Switzerland | 27.5% | 3.70 | 7 |
| Belgium | Spain vs Belgium | 27.3% | 3.60 | 7 |
| Morocco | France vs Morocco | 24.1% | 4.14 | 7 |

Best direct clean-sheet proxies from opponent Under 0.5 team totals:

| Team | Fixture | Consensus probability | Best decimal | Books |
|---|---|---:|---:|---:|
| Argentina | Argentina vs Switzerland | 45.2% | 2.12 | 3 |
| France | France vs Morocco | 45.0% | 2.15 | 3 |
| Spain | Spain vs Belgium | 38.4% | 2.58 | 3 |
| England | Norway vs England | 33.0% | 3.00 | 3 |
| Switzerland | Argentina vs Switzerland | 20.9% | 4.90 | 4 |
| Norway | Norway vs England | 18.2% | 5.80 | 5 |
| Morocco | France vs Morocco | 17.7% | 5.70 | 5 |
| Belgium | Spain vs Belgium | 15.9% | 7.00 | 5 |

Highest goal environments by Over 2.5:

| Fixture | Consensus probability | Best decimal | Books |
|---|---:|---:|---:|
| Norway vs England | 54.3% | 1.78 | 7 |
| Spain vs Belgium | 53.3% | 1.81 | 7 |
| France vs Morocco | 47.3% | 2.08 | 7 |
| Argentina vs Switzerland | 42.5% | 2.25 | 3 |

## Odds Summary

### France vs Morocco

- Event: `b6e926d7f026782b9cab2fa02b823d92`
- API teams: Morocco at France
- Commence time: 2026-07-09T20:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 60.2% (1.60, 9 books) | 24.6% (3.94, 9 books) | 15.2% (6.77, 9 books) |
| Total goals 2.5 | 47.3% (2.08, 7 books 2.5) | - | 52.7% (1.83, 7 books 2.5) |
| Both teams score | 47.1% (2.05, 5 books) | - | 52.9% (1.80, 5 books) |
| Qualification | 75.9% (1.29, 7 books) | - | 24.1% (4.14, 7 books) |
| Clean-sheet proxy | 45.0% (2.15, 3 books 0.5) | BTTS No: 52.9% (1.80, 5 books) | 17.7% (5.70, 5 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Kylian Mbappe | Yes | - | 52.8% | 1.95 | 5 |
| Jean-Philippe Mateta | Yes | - | 33.7% | 3.15 | 3 |
| Marcus Thuram | Yes | - | 33.1% | 3.15 | 3 |
| Ousmane Dembele | Yes | - | 32.5% | 3.20 | 5 |
| Bradley Barcola | Yes | - | 27.5% | 4.00 | 5 |
| Desire Doue | Yes | - | 26.9% | 4.00 | 5 |
| Michael Olise | Yes | - | 26.3% | 4.20 | 5 |
| Rayan Cherki | Yes | - | 25.1% | 4.20 | 3 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Kylian Mbappe | Over | 0.5 | 90.5% | 1.11 | 2 |
| Kylian Mbappe | Over | 1.5 | 65.8% | 1.56 | 2 |
| Michael Olise | Over | 0.5 | 65.3% | 1.65 | 2 |
| Ousmane Dembele | Over | 0.5 | 64.5% | 1.57 | 2 |
| Bradley Barcola | Over | 0.5 | 59.9% | 1.82 | 2 |
| Desire Doue | Over | 0.5 | 59.9% | 1.82 | 2 |
| Soufiane Rahimi | Over | 0.5 | 56.8% | 1.89 | 2 |
| Brahim Diaz | Over | 0.5 | 49.2% | 2.07 | 2 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Michael Olise | Over | 0.5 | 29.4% | 3.40 | 1 |
| Kylian Mbappe | Over | 0.5 | 27.8% | 3.60 | 1 |
| Desire Doue | Over | 0.5 | 25.0% | 4.00 | 1 |
| Ousmane Dembele | Over | 0.5 | 25.0% | 4.00 | 1 |
| Lucas Digne | Over | 0.5 | 23.8% | 4.20 | 1 |
| Bradley Barcola | Over | 0.5 | 23.3% | 4.30 | 1 |
| Adrien Rabiot | Over | 0.5 | 14.3% | 7.00 | 1 |
| Aurelien Tchouameni | Over | 0.5 | 14.3% | 7.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Mike Maignan | Over | 0.5 | 90.9% | 1.12 | 2 |
| Yassine Bounou | Over | 1.5 | 90.1% | 1.11 | 1 |
| Yassine Bounou | Over | 2.5 | 77.9% | 1.33 | 2 |
| Mike Maignan | Over | 1.5 | 73.1% | 1.43 | 2 |
| Yassine Bounou | Over | 3.5 | 60.1% | 1.71 | 2 |
| Mike Maignan | Over | 2.5 | 47.9% | 2.30 | 2 |
| Yassine Bounou | Over | 4.5 | 40.1% | 2.70 | 2 |
| Mike Maignan | Over | 3.5 | 26.7% | 4.40 | 2 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Samir El Mourabet | Over | 0.5 | 98.0% | 1.02 | 1 |
| Ayyoub Bouaddi | Over | 0.5 | 97.1% | 1.03 | 1 |
| Gessime Yassine | Over | 0.5 | 97.1% | 1.03 | 1 |
| Bilal El Khannous | Over | 0.5 | 96.7% | 1.06 | 2 |
| N'Golo Kante | Over | 0.5 | 96.7% | 1.06 | 2 |
| Maghnes Akliouche | Over | 0.5 | 96.2% | 1.07 | 2 |
| Malo Gusto | Over | 0.5 | 96.2% | 1.06 | 2 |
| Aurelien Tchouameni | Over | 0.5 | 96.2% | 1.04 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Sofyan Amrabat | Yes | - | 36.1% | 3.10 | 2 |
| Marwane Saadane | Yes | - | 31.3% | 3.30 | 2 |
| Neil El Aynaoui | Yes | - | 28.4% | 3.65 | 2 |
| Ayyoub Bouaddi | Yes | - | 27.4% | 3.80 | 2 |
| Redouane Halhal | Yes | - | 27.2% | 4.00 | 2 |
| Manu Kone | Yes | - | 26.3% | 3.80 | 1 |
| Bilal El Khannous | Yes | - | 25.3% | 4.00 | 2 |
| Zakaria El Ouahdi | Yes | - | 25.1% | 4.20 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Achraf Hakimi | Yes | - | 3.8% | 51.00 | 2 |
| Issa Diop | Yes | - | 3.8% | 51.00 | 2 |
| Azzedine Ounahi | Yes | - | 3.2% | 51.00 | 2 |
| Bilal El Khannous | Yes | - | 3.0% | 46.00 | 2 |
| Aurelien Tchouameni | Yes | - | 2.9% | 51.00 | 2 |
| Dayot Upamecano | Yes | - | 2.9% | 51.00 | 2 |
| Adrien Rabiot | Yes | - | 2.7% | 61.00 | 2 |
| Marwane Saadane | Yes | - | 2.4% | 41.00 | 1 |

### Spain vs Belgium

- Event: `fca257de4583bd4bc592e8b2a8f24ad7`
- API teams: Belgium at Spain
- Commence time: 2026-07-10T19:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 58.1% (1.66, 9 books) | 24.3% (4.00, 9 books) | 17.6% (5.65, 9 books) |
| Total goals 2.5 | 53.3% (1.81, 7 books 2.5) | - | 46.8% (2.12, 8 books 2.5) |
| Both teams score | 53.2% (1.83, 5 books) | - | 46.8% (2.14, 5 books) |
| Qualification | 72.7% (1.32, 7 books) | - | 27.3% (3.60, 7 books) |
| Clean-sheet proxy | 38.4% (2.58, 3 books 0.5) | BTTS No: 46.8% (2.14, 5 books) | 15.9% (7.00, 5 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Mikel Oyarzabal | Yes | - | 46.5% | 2.20 | 5 |
| Borja Iglesias | Yes | - | 41.4% | 2.45 | 3 |
| Lamine Yamal | Yes | - | 38.5% | 2.70 | 5 |
| Ferran Torres Garcia | Yes | - | 36.3% | 3.00 | 5 |
| Nico Williams | Yes | - | 29.8% | 3.55 | 4 |
| Romelu Lukaku | Yes | - | 28.3% | 3.60 | 5 |
| Victor Munoz | Yes | - | 26.1% | 4.10 | 3 |
| Dani Olmo | Yes | - | 25.9% | 4.10 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lamine Yamal | Over | 0.5 | 81.3% | 1.25 | 2 |
| Mikel Oyarzabal | Over | 0.5 | 80.0% | 1.26 | 2 |
| Nico Williams | Over | 0.5 | 70.4% | 1.42 | 1 |
| Ferran Torres Garcia | Over | 0.5 | 69.7% | 1.60 | 2 |
| Alejandro Baena | Over | 0.5 | 58.8% | 1.80 | 2 |
| Romelu Lukaku | Over | 0.5 | 57.9% | 1.85 | 2 |
| Mikel Merino | Over | 0.5 | 57.9% | 2.02 | 2 |
| Dani Olmo | Over | 0.5 | 57.5% | 1.89 | 2 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lamine Yamal | Over | 0.5 | 37.0% | 2.70 | 1 |
| Nico Williams | Over | 0.5 | 29.4% | 3.40 | 1 |
| Fabian Ruiz | Over | 0.5 | 27.0% | 3.70 | 1 |
| Ferran Torres Garcia | Over | 0.5 | 26.3% | 3.80 | 1 |
| Alejandro Baena | Over | 0.5 | 23.8% | 4.20 | 1 |
| Pedro Gonzalez Lopez | Over | 0.5 | 23.8% | 4.20 | 1 |
| Dani Olmo | Over | 0.5 | 22.7% | 4.40 | 1 |
| Mikel Merino | Over | 0.5 | 22.7% | 4.40 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Unai Simon | Over | 0.5 | 93.5% | 1.08 | 2 |
| Thibaut Courtois | Over | 1.5 | 90.9% | 1.10 | 1 |
| Thibaut Courtois | Over | 2.5 | 75.8% | 1.34 | 2 |
| Unai Simon | Over | 1.5 | 69.9% | 1.52 | 2 |
| Thibaut Courtois | Over | 3.5 | 55.1% | 1.83 | 2 |
| Unai Simon | Over | 2.5 | 44.4% | 2.50 | 2 |
| Thibaut Courtois | Over | 4.5 | 35.4% | 2.90 | 2 |
| Unai Simon | Over | 3.5 | 23.8% | 4.85 | 2 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Nicolas Raskin | Over | 0.5 | 96.2% | 1.04 | 1 |
| Rodri | Over | 0.5 | 96.2% | 1.04 | 1 |
| Eric Garcia Martret | Over | 0.5 | 94.3% | 1.06 | 1 |
| Joaquin Seys | Over | 0.5 | 94.3% | 1.06 | 1 |
| Maxim de Cuyper | Over | 0.5 | 94.3% | 1.06 | 1 |
| Pablo Martin Paez Gavira | Over | 0.5 | 94.3% | 1.06 | 1 |
| Pedro Porro | Over | 0.5 | 94.3% | 1.06 | 1 |
| Youri Tielemans | Over | 0.5 | 94.3% | 1.06 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Nathan Ngoy | Yes | - | 33.5% | 3.20 | 2 |
| Nicolas Raskin | Yes | - | 32.9% | 3.25 | 2 |
| Alejandro Baena | Yes | - | 31.3% | 3.30 | 2 |
| Pablo Martin Paez Gavira | Yes | - | 30.1% | 3.40 | 2 |
| Diego Moreira | Yes | - | 30.0% | 3.60 | 2 |
| Alexis Saelemaekers | Yes | - | 29.8% | 3.60 | 2 |
| Koni De Winter | Yes | - | 27.0% | 3.80 | 2 |
| Amadou Onana | Yes | - | 26.7% | 3.75 | 1 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Nathan Ngoy | Yes | - | 3.3% | 36.00 | 2 |
| Nicolas Raskin | Yes | - | 3.1% | 41.00 | 2 |
| Alejandro Baena | Yes | - | 2.8% | 41.00 | 2 |
| Arthur Theate | Yes | - | 2.7% | 46.00 | 2 |
| Diego Moreira | Yes | - | 2.6% | 41.00 | 2 |
| Mikel Merino | Yes | - | 2.6% | 51.00 | 2 |
| Axel Witsel | Yes | - | 2.5% | 56.00 | 2 |
| Alexis Saelemaekers | Yes | - | 2.4% | 41.00 | 2 |

### Norway vs England

- Event: `e66e4478b739fa0657a7a11235e1fcee`
- API teams: England at Norway
- Commence time: 2026-07-11T21:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 22.7% (4.36, 9 books) | 25.9% (3.72, 9 books) | 51.4% (1.87, 9 books) |
| Total goals 2.5 | 54.3% (1.78, 7 books 2.5) | - | 45.7% (2.13, 7 books 2.5) |
| Both teams score | 57.2% (1.69, 5 books) | - | 42.8% (2.30, 5 books) |
| Qualification | 34.4% (2.90, 7 books) | - | 65.6% (1.51, 7 books) |
| Clean-sheet proxy | 18.2% (5.80, 5 books 0.5) | BTTS No: 42.8% (2.30, 5 books) | 33.0% (3.00, 3 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Harry Kane | Yes | - | 51.5% | 2.00 | 5 |
| Erling Braut Haaland | Yes | - | 44.3% | 2.35 | 5 |
| Ollie Watkins | Yes | - | 42.3% | 2.40 | 3 |
| Ivan Toney | Yes | - | 40.8% | 2.45 | 2 |
| Jude Bellingham | Yes | - | 29.5% | 3.50 | 5 |
| Marcus Rashford | Yes | - | 27.0% | 3.95 | 4 |
| Anthony Gordon | Yes | - | 25.3% | 4.20 | 5 |
| Bukayo Saka | Yes | - | 24.8% | 4.20 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Erling Braut Haaland | Over | 0.5 | 84.1% | 1.21 | 2 |
| Harry Kane | Over | 0.5 | 84.0% | 1.20 | 2 |
| Jude Bellingham | Over | 0.5 | 67.2% | 1.55 | 2 |
| Marcus Rashford | Over | 0.5 | 64.9% | 1.54 | 1 |
| Noni Madueke | Over | 0.5 | 62.9% | 1.59 | 1 |
| Anthony Gordon | Over | 0.5 | 57.9% | 1.85 | 2 |
| Bukayo Saka | Over | 0.5 | 56.0% | 1.87 | 2 |
| Erling Braut Haaland | Over | 1.5 | 54.5% | 1.94 | 2 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Marcus Rashford | Over | 0.5 | 30.3% | 3.30 | 1 |
| Noni Madueke | Over | 0.5 | 30.3% | 3.30 | 1 |
| Reece James | Over | 0.5 | 27.8% | 3.60 | 1 |
| Anthony Gordon | Over | 0.5 | 26.3% | 3.80 | 1 |
| Bukayo Saka | Over | 0.5 | 22.7% | 4.40 | 1 |
| Jude Bellingham | Over | 0.5 | 22.7% | 4.40 | 1 |
| Declan Rice | Over | 0.5 | 22.2% | 4.50 | 1 |
| Elliot Anderson | Over | 0.5 | 20.4% | 4.90 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Dean Henderson | Over | 0.5 | 95.2% | 1.05 | 1 |
| James Trafford | Over | 0.5 | 95.2% | 1.05 | 1 |
| Jordan Pickford | Over | 0.5 | 95.2% | 1.05 | 1 |
| Orjan Nyland | Over | 1.5 | 90.9% | 1.10 | 1 |
| Egil Selvik | Over | 1.5 | 90.1% | 1.11 | 1 |
| Jordan Pickford | Over | 1.5 | 79.1% | 1.29 | 2 |
| Dean Henderson | Over | 1.5 | 77.5% | 1.29 | 1 |
| James Trafford | Over | 1.5 | 77.5% | 1.29 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Elliot Anderson | Over | 0.5 | 96.2% | 1.04 | 1 |
| Julian Ryerson | Over | 0.5 | 96.2% | 1.04 | 1 |
| Declan Rice | Over | 0.5 | 93.5% | 1.07 | 1 |
| Marcus Pedersen | Over | 0.5 | 93.5% | 1.07 | 1 |
| Nico O'Reilly | Over | 0.5 | 93.5% | 1.07 | 1 |
| Fredrik Aursnes | Over | 0.5 | 92.6% | 1.08 | 1 |
| Jude Bellingham | Over | 0.5 | 92.6% | 1.08 | 1 |
| Dan Burn | Over | 0.5 | 91.7% | 1.09 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Leo Skiri Ostigard | Yes | - | 28.4% | 3.90 | 2 |
| Kristian Thorstvedt | Yes | - | 27.4% | 4.00 | 2 |
| Morten Thorsby | Yes | - | 26.6% | 4.20 | 2 |
| Ivan Toney | Yes | - | 25.0% | 4.00 | 1 |
| Jude Bellingham | Yes | - | 24.6% | 4.20 | 2 |
| Julian Ryerson | Yes | - | 24.1% | 4.50 | 2 |
| Dan Burn | Yes | - | 22.9% | 4.80 | 2 |
| Elliot Anderson | Yes | - | 22.7% | 4.90 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Leo Skiri Ostigard | Yes | - | 3.1% | 41.00 | 2 |
| Morten Thorsby | Yes | - | 3.1% | 41.00 | 2 |
| Kristian Thorstvedt | Yes | - | 2.8% | 41.00 | 2 |
| Kristoffer Ajer | Yes | - | 2.8% | 56.00 | 2 |
| Marcus Pedersen | Yes | - | 2.8% | 56.00 | 2 |
| David Moller Wolfe | Yes | - | 2.7% | 61.00 | 2 |
| Julian Ryerson | Yes | - | 2.7% | 46.00 | 2 |
| Alexander Sorloth | Yes | - | 2.5% | 56.00 | 2 |

### Argentina vs Switzerland

- Event: `200d9cd5eda092c7eb778cc104cd2fd2`
- API teams: Switzerland at Argentina
- Commence time: 2026-07-12T01:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 56.1% (1.71, 9 books) | 26.8% (3.60, 9 books) | 17.1% (5.90, 9 books) |
| Total goals 2.5 | 42.5% (2.25, 3 books 2.5) | - | 57.5% (1.65, 3 books 2.5) |
| Both teams score | 44.8% (2.15, 5 books) | - | 55.2% (1.75, 5 books) |
| Qualification | 72.5% (1.33, 7 books) | - | 27.5% (3.70, 7 books) |
| Clean-sheet proxy | 45.2% (2.12, 3 books 0.5) | BTTS No: 55.2% (1.75, 5 books) | 20.9% (4.90, 4 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lionel Messi | Yes | - | 50.2% | 2.05 | 5 |
| Lautaro Martinez | Yes | - | 35.5% | 3.05 | 5 |
| Julian Alvarez | Yes | - | 34.2% | 3.20 | 5 |
| Jose Manuel Alberto Lopez | Yes | - | 32.6% | 3.25 | 3 |
| Nicolas Paz Martinez | Yes | - | 23.7% | 4.80 | 3 |
| Breel Embolo | Yes | - | 22.7% | 4.90 | 5 |
| Giuliano Simeone | Yes | - | 20.8% | 4.80 | 3 |
| Thiago Almada | Yes | - | 19.9% | 5.25 | 3 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lionel Messi | Over | 0.5 | 90.9% | 1.12 | 2 |
| Julian Alvarez | Over | 0.5 | 71.0% | 1.55 | 2 |
| Lautaro Martinez | Over | 0.5 | 68.3% | 1.50 | 2 |
| Lionel Messi | Over | 1.5 | 66.0% | 1.61 | 2 |
| Breel Embolo | Over | 0.5 | 58.4% | 1.78 | 2 |
| Dan Ndoye | Over | 0.5 | 50.0% | 2.10 | 2 |
| Johan Manzambi | Over | 0.5 | 45.8% | 2.40 | 2 |
| Enzo Fernandez | Over | 0.5 | 44.5% | 2.65 | 2 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lionel Messi | Over | 0.5 | 37.7% | 2.65 | 1 |
| Julian Alvarez | Over | 0.5 | 24.4% | 4.10 | 1 |
| Enzo Fernandez | Over | 0.5 | 19.6% | 5.10 | 1 |
| Alexis Mac Allister | Over | 0.5 | 17.9% | 5.60 | 1 |
| Leandro Paredes | Over | 0.5 | 16.9% | 5.90 | 1 |
| Lautaro Martinez | Over | 0.5 | 16.7% | 6.00 | 1 |
| Rodrigo Javier De Paul | Over | 0.5 | 16.7% | 6.00 | 1 |
| Gonzalo Montiel | Over | 0.5 | 15.4% | 6.50 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Damian Emiliano Martinez | Over | 0.5 | 92.6% | 1.08 | 1 |
| Gregor Kobel | Over | 1.5 | 88.5% | 1.13 | 1 |
| Gregor Kobel | Over | 2.5 | 72.6% | 1.43 | 2 |
| Damian Emiliano Martinez | Over | 1.5 | 72.3% | 1.44 | 2 |
| Gregor Kobel | Over | 3.5 | 51.1% | 2.05 | 2 |
| Damian Emiliano Martinez | Over | 2.5 | 46.5% | 2.30 | 2 |
| Gregor Kobel | Over | 4.5 | 31.9% | 3.40 | 2 |
| Damian Emiliano Martinez | Over | 3.5 | 25.4% | 4.40 | 2 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Denis Zakaria | Over | 0.5 | 96.2% | 1.04 | 1 |
| Exequiel Palacios | Over | 0.5 | 96.2% | 1.04 | 1 |
| Remo Freuler | Over | 0.5 | 96.2% | 1.04 | 1 |
| Aurele Amenda | Over | 0.5 | 94.3% | 1.06 | 1 |
| Michel Aebischer | Over | 0.5 | 94.3% | 1.06 | 1 |
| Miro Muheim | Over | 0.5 | 94.3% | 1.06 | 1 |
| Alexis Mac Allister | Over | 0.5 | 93.5% | 1.07 | 1 |
| Cristian Romero | Over | 0.5 | 93.5% | 1.07 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Eray Cumart | Yes | - | 32.3% | 3.10 | 1 |
| Miro Muheim | Yes | - | 32.3% | 3.10 | 1 |
| Aurele Amenda | Yes | - | 31.2% | 3.20 | 1 |
| Ardon Jashari | Yes | - | 29.4% | 3.40 | 1 |
| Cristian Romero | Yes | - | 28.6% | 3.50 | 1 |
| Denis Zakaria | Yes | - | 28.6% | 3.50 | 1 |
| Granit Xhaka | Yes | - | 28.6% | 3.50 | 1 |
| Luca Jaquez | Yes | - | 27.8% | 3.60 | 1 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Leandro Paredes | Yes | - | 2.8% | 36.00 | 1 |
| Lisandro Martinez | Yes | - | 2.8% | 36.00 | 1 |
| Nicolas Otamendi | Yes | - | 2.8% | 36.00 | 1 |
| Cristian Romero | Yes | - | 2.2% | 46.00 | 1 |
| Dan Ndoye | Yes | - | 2.2% | 46.00 | 1 |
| Enzo Fernandez | Yes | - | 2.2% | 46.00 | 1 |
| Fabian Rieder | Yes | - | 2.2% | 46.00 | 1 |
| Granit Xhaka | Yes | - | 2.2% | 46.00 | 1 |

## API Details

- Markets requested: `h2h,to_qualify,totals,btts,team_totals,alternate_team_totals,player_goal_scorer_anytime,player_shots_on_target,player_assists,player_goalie_saves_alternate,player_tackles_alternate,player_to_receive_card,player_to_receive_red_card`
- The `/events` endpoint is used first to map PDF fixtures to Odds API event IDs.
- The `/events/{eventId}/odds` endpoint is then used for the requested markets.
- Displayed team-market probabilities are consensus no-vig probabilities within each bookmaker market group, averaged across bookmakers. One-sided player-prop rows use implied probability from the best listed decimal price. Best decimal odds are the maximum listed price across returned bookmakers.

Quota headers observed:

- events call cost 0 credits; remaining 296
- France vs Morocco: cost 13 credits; remaining 283
- Spain vs Belgium: cost 13 credits; remaining 270
- Norway vs England: cost 13 credits; remaining 257
- Argentina vs Switzerland: cost 13 credits; remaining 244

References:

- The Odds API docs: https://the-odds-api.com/liveapi/guides/v4/
- The Odds API betting markets: https://the-odds-api.com/sports-odds-data/betting-markets.html
- The Odds API sport keys: https://the-odds-api.com/sports-odds-data/sports-apis.html
