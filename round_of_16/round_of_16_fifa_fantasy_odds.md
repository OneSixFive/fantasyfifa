# FIFA Fantasy Round of 16 Odds Tracker

Generated: 2026-07-04T11:13:27Z

## Scope

- Fixtures: `round_of_16/world_cup_2026_round_of_16_fixtures.md` (8 matches listed)
- Fantasy rules: `fifa_fantasy_2026_guidelines.pdf`
- Odds source: The Odds API sport key `soccer_fifa_world_cup`
- Regions requested: `us`
- Fixture timezone assumption for event matching: `Europe/Amsterdam`
- API status: fetched 8 matched events from The Odds API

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
| R16-89 | 2026-07-04 23:00 | Paraguay vs France | `c798a1ffdeda28e82d930e7145a8ff10` - France at Paraguay (2026-07-04T21:00:00Z) |
| R16-90 | 2026-07-04 19:00 | Canada vs Morocco | `9c7073ae2c29ee4881bb695f92168c68` - Morocco at Canada (2026-07-04T17:00:00Z) |
| R16-91 | 2026-07-05 22:00 | Brazil vs Norway | `a4634eae056c18d705e3feffb347163f` - Norway at Brazil (2026-07-05T20:00:00Z) |
| R16-92 | 2026-07-06 02:00 | Mexico vs England | `e61a7b471cadc8e3849158ed59d49cab` - England at Mexico (2026-07-06T00:00:00Z) |
| R16-93 | 2026-07-06 21:00 | Portugal vs Spain | `16ed3adcf661b3a9bea39871a2d204df` - Spain at Portugal (2026-07-06T19:00:00Z) |
| R16-94 | 2026-07-07 02:00 | USA vs Belgium | `810f80b3ae79f5e86b3747ca15718ed8` - Belgium at USA (2026-07-07T00:00:00Z) |
| R16-95 | 2026-07-07 18:00 | Argentina vs Egypt | `190922affd0be754bfefd71548dbf90d` - Egypt at Argentina (2026-07-07T16:00:00Z) |
| R16-96 | 2026-07-07 22:00 | Switzerland vs Colombia | `a6da973c5749ce60adab77d64b3664f4` - Colombia at Switzerland (2026-07-07T20:00:00Z) |

## Quick Fantasy Angles

Strongest match-result favorites:

| Team | Fixture | Consensus probability | Best decimal | Books |
|---|---|---:|---:|---:|
| France | Paraguay vs France | 81.3% | 1.21 | 8 |
| Argentina | Argentina vs Egypt | 70.3% | 1.36 | 8 |
| Morocco | Canada vs Morocco | 53.5% | 1.80 | 8 |
| Brazil | Brazil vs Norway | 52.5% | 1.83 | 8 |
| Spain | Portugal vs Spain | 50.3% | 1.91 | 8 |
| Colombia | Switzerland vs Colombia | 42.8% | 2.28 | 7 |
| England | Mexico vs England | 39.2% | 2.49 | 8 |
| Belgium | USA vs Belgium | 36.7% | 2.65 | 8 |
| USA | USA vs Belgium | 34.9% | 2.80 | 8 |
| Mexico | Mexico vs England | 30.9% | 3.15 | 8 |

Best qualification probabilities:

| Team | Fixture | Consensus probability | Best decimal | Books |
|---|---|---:|---:|---:|
| France | Paraguay vs France | 90.5% | 1.07 | 3 |
| Argentina | Argentina vs Egypt | 84.1% | 1.17 | 3 |
| Morocco | Canada vs Morocco | 71.2% | 1.38 | 3 |
| Brazil | Brazil vs Norway | 67.5% | 1.45 | 3 |
| Spain | Portugal vs Spain | 66.2% | 1.47 | 3 |
| Colombia | Switzerland vs Colombia | 59.2% | 1.62 | 3 |
| England | Mexico vs England | 53.9% | 1.83 | 3 |
| Belgium | USA vs Belgium | 50.8% | 1.91 | 3 |
| USA | USA vs Belgium | 49.2% | 1.96 | 3 |
| Mexico | Mexico vs England | 46.1% | 2.12 | 3 |

Best direct clean-sheet proxies from opponent Under 0.5 team totals:

| Team | Fixture | Consensus probability | Best decimal | Books |
|---|---|---:|---:|---:|
| France | Paraguay vs France | 59.0% | 1.63 | 3 |
| Argentina | Argentina vs Egypt | 55.2% | 1.72 | 2 |
| Morocco | Canada vs Morocco | 42.3% | 2.30 | 3 |
| England | Mexico vs England | 36.7% | 2.65 | 2 |
| Colombia | Switzerland vs Colombia | 35.8% | 2.64 | 2 |
| Spain | Portugal vs Spain | 33.8% | 2.86 | 2 |
| Brazil | Brazil vs Norway | 33.2% | 2.86 | 2 |
| Mexico | Mexico vs England | 29.8% | 3.30 | 5 |
| Switzerland | Switzerland vs Colombia | 27.3% | 3.60 | 5 |
| Belgium | USA vs Belgium | 24.5% | 4.10 | 5 |

Highest goal environments by Over 2.5:

| Fixture | Consensus probability | Best decimal | Books |
|---|---:|---:|---:|
| Paraguay vs France | 58.5% | 1.62 | 2 |
| Brazil vs Norway | 54.8% | 1.78 | 6 |
| USA vs Belgium | 54.1% | 1.80 | 6 |
| Portugal vs Spain | 52.0% | 1.87 | 7 |
| Argentina vs Egypt | 47.6% | 2.04 | 6 |
| Canada vs Morocco | 43.6% | 2.25 | 5 |
| Switzerland vs Colombia | 41.1% | 2.32 | 3 |
| Mexico vs England | 39.7% | 2.42 | 4 |

## Odds Summary

### Paraguay vs France

- Event: `c798a1ffdeda28e82d930e7145a8ff10`
- API teams: France at Paraguay
- Commence time: 2026-07-04T21:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 5.3% (26.05, 8 books) | 13.4% (8.18, 8 books) | 81.3% (1.21, 8 books) |
| Total goals 2.5 | 58.5% (1.62, 2 books 2.5) | - | 41.5% (2.28, 2 books 2.5) |
| Both teams score | 38.8% (2.45, 5 books) | - | 61.2% (1.56, 5 books) |
| Qualification | 9.5% (12.20, 3 books) | - | 90.5% (1.07, 3 books) |
| Clean-sheet proxy | 9.6% (11.60, 4 books 0.5) | BTTS No: 61.2% (1.56, 5 books) | 59.0% (1.63, 3 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Kylian Mbappe | Yes | - | 65.0% | 1.57 | 5 |
| Jean-Philippe Mateta | Yes | - | 45.7% | 2.30 | 3 |
| Marcus Thuram | Yes | - | 44.2% | 2.35 | 3 |
| Ousmane Dembele | Yes | - | 43.5% | 2.40 | 5 |
| Michael Olise | Yes | - | 36.5% | 2.95 | 5 |
| Desire Doue | Yes | - | 36.2% | 3.00 | 5 |
| Bradley Barcola | Yes | - | 35.8% | 3.20 | 5 |
| Rayan Cherki | Yes | - | 34.5% | 2.95 | 3 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Kylian Mbappe | Over | 0.5 | 94.3% | 1.07 | 2 |
| Michael Olise | Over | 0.5 | 76.7% | 1.35 | 2 |
| Ousmane Dembele | Over | 0.5 | 75.8% | 1.32 | 2 |
| Kylian Mbappe | Over | 1.5 | 74.1% | 1.38 | 2 |
| Desire Doue | Over | 0.5 | 71.3% | 1.47 | 2 |
| Bradley Barcola | Over | 0.5 | 68.2% | 1.62 | 2 |
| Julio Cesar Enciso | Over | 0.5 | 49.5% | 2.10 | 2 |
| Kylian Mbappe | Over | 2.5 | 49.5% | 2.10 | 2 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Michael Olise | Over | 0.5 | 40.0% | 2.50 | 1 |
| Kylian Mbappe | Over | 0.5 | 37.0% | 2.70 | 1 |
| Desire Doue | Over | 0.5 | 33.9% | 2.95 | 1 |
| Ousmane Dembele | Over | 0.5 | 33.3% | 3.00 | 1 |
| Bradley Barcola | Over | 0.5 | 32.3% | 3.10 | 1 |
| Lucas Digne | Over | 0.5 | 32.3% | 3.10 | 1 |
| Theo Hernandez | Over | 0.5 | 25.6% | 3.90 | 1 |
| Manu Kone | Over | 0.5 | 19.6% | 5.10 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Orlando Gill | Over | 1.5 | 97.1% | 1.03 | 1 |
| Orlando Gill | Over | 2.5 | 88.5% | 1.13 | 1 |
| Mike Maignan | Over | 0.5 | 85.5% | 1.17 | 1 |
| Orlando Gill | Over | 3.5 | 73.0% | 1.37 | 1 |
| Mike Maignan | Over | 1.5 | 56.5% | 1.77 | 1 |
| Orlando Gill | Over | 4.5 | 55.6% | 1.80 | 1 |
| Mike Maignan | Over | 2.5 | 29.9% | 3.35 | 1 |
| Mike Maignan | Over | 3.5 | 14.3% | 7.00 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Diego Alexander Gomez Amarilla | Over | 0.5 | 96.2% | 1.04 | 1 |
| Aurelien Tchouameni | Over | 0.5 | 95.7% | 1.06 | 2 |
| Jose Maria Canale Dominguez | Over | 0.5 | 95.3% | 1.07 | 2 |
| Junior Alonso | Over | 0.5 | 94.8% | 1.07 | 2 |
| Braian Ojeda | Over | 0.5 | 94.4% | 1.08 | 2 |
| Damian Bobadilla | Over | 0.5 | 94.3% | 1.06 | 1 |
| Malo Gusto | Over | 0.5 | 94.3% | 1.06 | 2 |
| Lucas Hernandez | Over | 0.5 | 93.9% | 1.09 | 2 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Adrian Cubas | Yes | - | 27.3% | 4.10 | 2 |
| Matias Galarza Fonda | Yes | - | 25.8% | 3.90 | 2 |
| Juan Jose Caceres | Yes | - | 25.5% | 4.10 | 2 |
| Omar Alderete | Yes | - | 24.0% | 4.40 | 2 |
| Diego Alexander Gomez Amarilla | Yes | - | 23.4% | 4.60 | 2 |
| Gustavo Gomez | Yes | - | 22.8% | 4.60 | 2 |
| Damian Bobadilla | Yes | - | 21.4% | 5.00 | 2 |
| Victor Gustavo Velazquez | Yes | - | 20.4% | 5.00 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Juan Jose Caceres | Yes | - | 2.7% | 51.00 | 2 |
| Matias Galarza Fonda | Yes | - | 2.6% | 46.00 | 2 |
| Damian Bobadilla | Yes | - | 2.5% | 61.00 | 2 |
| Adrian Cubas | Yes | - | 2.5% | 51.00 | 2 |
| Gustavo Gomez | Yes | - | 2.5% | 51.00 | 2 |
| Omar Alderete | Yes | - | 2.5% | 51.00 | 2 |
| Diego Alexander Gomez Amarilla | Yes | - | 2.4% | 56.00 | 2 |
| Alejandro Romero Gamarra | Yes | - | 2.3% | 81.00 | 2 |

### Canada vs Morocco

- Event: `9c7073ae2c29ee4881bb695f92168c68`
- API teams: Morocco at Canada
- Commence time: 2026-07-04T17:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 18.5% (5.61, 8 books) | 28.0% (3.48, 8 books) | 53.5% (1.80, 8 books) |
| Total goals 2.5 | 43.6% (2.25, 5 books 2.5) | - | 56.4% (1.75, 5 books 2.5) |
| Both teams score | 47.0% (2.05, 5 books) | - | 53.0% (1.82, 5 books) |
| Qualification | 28.8% (3.50, 3 books) | - | 71.2% (1.38, 3 books) |
| Clean-sheet proxy | 21.4% (5.00, 5 books 0.5) | BTTS No: 53.0% (1.82, 5 books) | 42.3% (2.30, 3 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ismael Saibari | Yes | - | 36.9% | 2.80 | 5 |
| Ayoub El Kaabi | Yes | - | 34.3% | 3.10 | 4 |
| Soufiane Rahimi | Yes | - | 32.2% | 3.20 | 4 |
| Brahim Diaz | Yes | - | 28.8% | 3.60 | 5 |
| Jonathan David | Yes | - | 23.3% | 4.50 | 5 |
| Mohamed Amine Sbai | Yes | - | 21.6% | 4.70 | 3 |
| Promise Oluwatobi Emmanuel David | Yes | - | 21.5% | 5.25 | 3 |
| Azzedine Ounahi | Yes | - | 20.9% | 5.25 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ismael Saibari | Over | 0.5 | 69.3% | 1.51 | 2 |
| Ayoub El Kaabi | Over | 0.5 | 69.0% | 1.45 | 1 |
| Brahim Diaz | Over | 0.5 | 60.3% | 1.77 | 2 |
| Soufiane Rahimi | Over | 0.5 | 58.8% | 1.70 | 1 |
| Jonathan David | Over | 0.5 | 56.0% | 1.87 | 2 |
| Chemsdine Talbi | Over | 0.5 | 53.5% | 1.87 | 1 |
| Achraf Hakimi | Over | 0.5 | 51.2% | 1.96 | 2 |
| Tani Oluwaseyi | Over | 0.5 | 49.1% | 2.18 | 2 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Bilal El Khannous | Over | 0.5 | 25.0% | 4.00 | 1 |
| Achraf Hakimi | Over | 0.5 | 22.7% | 4.40 | 1 |
| Azzedine Ounahi | Over | 0.5 | 21.7% | 4.60 | 1 |
| Brahim Diaz | Over | 0.5 | 21.7% | 4.60 | 1 |
| Ismael Saibari | Over | 0.5 | 19.6% | 5.10 | 1 |
| Chemsdine Talbi | Over | 0.5 | 18.9% | 5.30 | 1 |
| Ayoub El Kaabi | Over | 0.5 | 17.9% | 5.60 | 1 |
| Ali Ahmed | Over | 0.5 | 16.7% | 6.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Yassine Bounou | Over | 0.5 | 94.3% | 1.06 | 1 |
| Maxime Crepeau | Over | 1.5 | 87.0% | 1.15 | 1 |
| Yassine Bounou | Over | 1.5 | 74.1% | 1.35 | 1 |
| Maxime Crepeau | Over | 2.5 | 66.2% | 1.51 | 1 |
| Yassine Bounou | Over | 2.5 | 51.3% | 1.95 | 1 |
| Maxime Crepeau | Over | 3.5 | 44.4% | 2.25 | 1 |
| Yassine Bounou | Over | 3.5 | 28.6% | 3.50 | 1 |
| Maxime Crepeau | Over | 4.5 | 27.4% | 3.65 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ayyoub Bouaddi | Over | 0.5 | 97.6% | 1.04 | 2 |
| Noussair Mazraoui | Over | 0.5 | 97.1% | 1.03 | 1 |
| Nathan-Dylan Saliba | Over | 0.5 | 96.2% | 1.04 | 1 |
| Stephen Eustaquio | Over | 0.5 | 95.7% | 1.07 | 2 |
| Alistair Johnston | Over | 0.5 | 95.7% | 1.06 | 2 |
| Sofyan Amrabat | Over | 0.5 | 95.4% | 1.09 | 2 |
| Achraf Hakimi | Over | 0.5 | 95.3% | 1.08 | 2 |
| Mathieu Choiniere | Over | 0.5 | 95.3% | 1.07 | 2 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Nathan-Dylan Saliba | Yes | - | 27.2% | 4.00 | 2 |
| Joel Waterman | Yes | - | 27.0% | 3.80 | 2 |
| Richie Laryea | Yes | - | 26.9% | 4.10 | 2 |
| Derek Cornelius | Yes | - | 26.5% | 4.10 | 2 |
| Sofyan Amrabat | Yes | - | 24.3% | 4.50 | 2 |
| Promise Oluwatobi Emmanuel David | Yes | - | 23.9% | 4.40 | 2 |
| Moise Bombito | Yes | - | 23.0% | 4.50 | 2 |
| Stephen Eustaquio | Yes | - | 22.7% | 4.50 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Moise Bombito | Yes | - | 3.1% | 56.00 | 2 |
| Derek Cornelius | Yes | - | 2.7% | 51.00 | 2 |
| Joel Waterman | Yes | - | 2.6% | 46.00 | 2 |
| Nathan-Dylan Saliba | Yes | - | 2.5% | 51.00 | 2 |
| Richie Laryea | Yes | - | 2.5% | 51.00 | 2 |
| Sofyan Amrabat | Yes | - | 2.4% | 56.00 | 2 |
| Stephen Eustaquio | Yes | - | 2.4% | 56.00 | 2 |
| Jayden Nelson | Yes | - | 2.3% | 61.00 | 2 |

### Brazil vs Norway

- Event: `a4634eae056c18d705e3feffb347163f`
- API teams: Norway at Brazil
- Commence time: 2026-07-05T20:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 52.5% (1.83, 8 books) | 25.5% (3.85, 8 books) | 22.0% (4.70, 8 books) |
| Total goals 2.5 | 54.8% (1.78, 6 books 2.5) | - | 45.2% (2.15, 6 books 2.5) |
| Both teams score | 57.1% (1.67, 5 books) | - | 42.9% (2.22, 5 books) |
| Qualification | 67.5% (1.45, 3 books) | - | 32.5% (3.10, 3 books) |
| Clean-sheet proxy | 33.2% (2.86, 2 books 0.5) | BTTS No: 42.9% (2.22, 5 books) | 17.4% (6.00, 5 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Erling Braut Haaland | Yes | - | 42.2% | 2.45 | 5 |
| Vinicius Junior | Yes | - | 42.0% | 2.45 | 5 |
| Endrick Felipe Moreira de Sousa | Yes | - | 36.7% | 2.80 | 4 |
| Igor Thiago Nascimento Rodrigues | Yes | - | 36.6% | 2.95 | 2 |
| Neymar | Yes | - | 36.0% | 2.85 | 3 |
| Matheus Cunha | Yes | - | 35.9% | 3.00 | 5 |
| Raphael Dias Belloli | Yes | - | 34.0% | 2.95 | 4 |
| Rayan Vitor | Yes | - | 28.5% | 3.70 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Erling Braut Haaland | Over | 0.5 | 81.0% | 1.26 | 2 |
| Vinicius Junior | Over | 0.5 | 79.1% | 1.29 | 2 |
| Matheus Cunha | Over | 0.5 | 72.7% | 1.38 | 2 |
| Endrick Felipe Moreira de Sousa | Over | 0.5 | 69.9% | 1.43 | 1 |
| Raphael Dias Belloli | Over | 0.5 | 69.0% | 1.45 | 1 |
| Rayan Vitor | Over | 0.5 | 59.9% | 1.78 | 2 |
| Alexander Sorloth | Over | 0.5 | 57.1% | 1.82 | 2 |
| Danilo dos Santos de Oliveira | Over | 0.5 | 51.3% | 1.95 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Vinicius Junior | Over | 0.5 | 32.3% | 3.10 | 1 |
| Raphael Dias Belloli | Over | 0.5 | 28.6% | 3.50 | 1 |
| Bruno Guimaraes | Over | 0.5 | 22.7% | 4.40 | 1 |
| Matheus Cunha | Over | 0.5 | 21.3% | 4.70 | 1 |
| Rayan Vitor | Over | 0.5 | 21.3% | 4.70 | 1 |
| Martin Odegaard | Over | 0.5 | 18.2% | 5.50 | 1 |
| Carlos Casemiro | Over | 0.5 | 16.9% | 5.90 | 1 |
| Antonio Nusa | Over | 0.5 | 16.7% | 6.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alisson Becker | Over | 0.5 | 94.3% | 1.06 | 1 |
| Orjan Nyland | Over | 1.5 | 91.7% | 1.09 | 1 |
| Alisson Becker | Over | 1.5 | 76.3% | 1.31 | 1 |
| Orjan Nyland | Over | 2.5 | 73.5% | 1.36 | 1 |
| Orjan Nyland | Over | 3.5 | 53.5% | 1.87 | 1 |
| Alisson Becker | Over | 2.5 | 52.4% | 1.91 | 1 |
| Orjan Nyland | Over | 4.5 | 35.7% | 2.80 | 1 |
| Alisson Becker | Over | 3.5 | 30.3% | 3.30 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Bruno Guimaraes | Over | 0.5 | 96.2% | 1.04 | 1 |
| Douglas Santos de Melo | Over | 0.5 | 94.3% | 1.06 | 1 |
| Fabio Henrique Tavares | Over | 0.5 | 94.3% | 1.06 | 1 |
| Ederson Jose dos Santos Lourenco da Silva | Over | 0.5 | 93.5% | 1.07 | 1 |
| Lucas Paqueta | Over | 0.5 | 93.5% | 1.07 | 1 |
| Marcus Pedersen | Over | 0.5 | 93.5% | 1.07 | 1 |
| Torbjorn Lysaker Heggem | Over | 0.5 | 93.5% | 1.07 | 1 |
| Alex Sandro Lobo | Over | 0.5 | 92.6% | 1.08 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lucas Paqueta | Yes | - | 33.3% | 3.00 | 1 |
| Carlos Casemiro | Yes | - | 30.8% | 3.25 | 1 |
| Fabio Henrique Tavares | Yes | - | 26.3% | 3.80 | 1 |
| Julian Ryerson | Yes | - | 26.3% | 3.80 | 1 |
| Magalhaes Gabriel | Yes | - | 26.3% | 3.80 | 1 |
| Neymar | Yes | - | 26.3% | 3.80 | 1 |
| Danilo dos Santos de Oliveira | Yes | - | 25.6% | 3.90 | 1 |
| Gleison Bremer Silva Nascimento | Yes | - | 25.6% | 3.90 | 1 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alexander Sorloth | Yes | - | 4.8% | 21.00 | 1 |
| Endrick Felipe Moreira de Sousa | Yes | - | 4.3% | 23.00 | 1 |
| Bruno Guimaraes | Yes | - | 3.8% | 26.00 | 1 |
| Gabriel Martinelli | Yes | - | 3.8% | 26.00 | 1 |
| Matheus Cunha | Yes | - | 3.8% | 26.00 | 1 |
| Vinicius Junior | Yes | - | 3.8% | 26.00 | 1 |
| Erling Braut Haaland | Yes | - | 3.2% | 31.00 | 1 |
| Martin Odegaard | Yes | - | 3.2% | 31.00 | 1 |

### Mexico vs England

- Event: `e61a7b471cadc8e3849158ed59d49cab`
- API teams: England at Mexico
- Commence time: 2026-07-06T00:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 30.9% (3.15, 8 books) | 29.9% (3.28, 8 books) | 39.2% (2.49, 8 books) |
| Total goals 2.5 | 39.7% (2.42, 4 books 2.5) | - | 60.3% (1.60, 4 books 2.5) |
| Both teams score | 47.3% (2.02, 5 books) | - | 52.7% (1.83, 5 books) |
| Qualification | 46.1% (2.12, 3 books) | - | 53.9% (1.83, 3 books) |
| Clean-sheet proxy | 29.8% (3.30, 5 books 0.5) | BTTS No: 52.7% (1.83, 5 books) | 36.7% (2.65, 2 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Harry Kane | Yes | - | 38.3% | 2.80 | 5 |
| Ivan Toney | Yes | - | 32.3% | 3.15 | 3 |
| Ollie Watkins | Yes | - | 32.3% | 3.15 | 3 |
| Raul Jimenez | Yes | - | 28.0% | 3.70 | 5 |
| Armando Gonzalez Alba | Yes | - | 25.1% | 4.10 | 3 |
| Julian Quinones | Yes | - | 24.8% | 4.30 | 5 |
| Guillermo Martinez | Yes | - | 24.6% | 4.20 | 3 |
| Santiago Gimenez | Yes | - | 24.4% | 4.20 | 3 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Harry Kane | Over | 0.5 | 73.8% | 1.36 | 2 |
| Raul Jimenez | Over | 0.5 | 61.6% | 1.66 | 2 |
| Julian Quinones | Over | 0.5 | 57.8% | 1.74 | 2 |
| Jude Bellingham | Over | 0.5 | 55.3% | 1.85 | 2 |
| Marcus Rashford | Over | 0.5 | 51.1% | 2.10 | 2 |
| Bukayo Saka | Over | 0.5 | 49.1% | 2.18 | 2 |
| Anthony Gordon | Over | 0.5 | 48.8% | 2.10 | 2 |
| Noni Madueke | Over | 0.5 | 48.5% | 2.30 | 2 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Marcus Rashford | Over | 0.5 | 22.2% | 4.50 | 1 |
| Noni Madueke | Over | 0.5 | 21.7% | 4.60 | 1 |
| Reece James | Over | 0.5 | 19.6% | 5.10 | 1 |
| Roberto Alvarado | Over | 0.5 | 19.6% | 5.10 | 1 |
| Anthony Gordon | Over | 0.5 | 19.2% | 5.20 | 1 |
| Bukayo Saka | Over | 0.5 | 16.7% | 6.00 | 1 |
| Declan Rice | Over | 0.5 | 16.7% | 6.00 | 1 |
| Jude Bellingham | Over | 0.5 | 16.7% | 6.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Jose Raul Rangel Aguilar | Over | 0.5 | 97.1% | 1.03 | 1 |
| Jordan Pickford | Over | 0.5 | 95.2% | 1.05 | 1 |
| Jose Raul Rangel Aguilar | Over | 1.5 | 82.0% | 1.22 | 1 |
| Jordan Pickford | Over | 1.5 | 77.5% | 1.29 | 1 |
| Jose Raul Rangel Aguilar | Over | 2.5 | 59.2% | 1.69 | 1 |
| Jordan Pickford | Over | 2.5 | 53.5% | 1.87 | 1 |
| Jose Raul Rangel Aguilar | Over | 3.5 | 36.4% | 2.75 | 1 |
| Jordan Pickford | Over | 3.5 | 31.7% | 3.15 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Elliot Anderson | Over | 0.5 | 95.2% | 1.05 | 1 |
| Mateo Chavez Garcia | Over | 0.5 | 95.2% | 1.05 | 1 |
| Edson Alvarez | Over | 0.5 | 94.3% | 1.06 | 1 |
| Erik Lira | Over | 0.5 | 94.3% | 1.06 | 1 |
| Jesus Gallardo | Over | 0.5 | 94.3% | 1.06 | 1 |
| Jorge Eduardo Sanchez Ramos | Over | 0.5 | 94.3% | 1.06 | 1 |
| Luis Francisco Romo Barron | Over | 0.5 | 94.3% | 1.06 | 1 |
| Obed Vargas | Over | 0.5 | 94.3% | 1.06 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Mateo Chavez Garcia | Yes | - | 29.0% | 3.50 | 2 |
| Cesar Saul Huerta Valera | Yes | - | 27.0% | 3.75 | 2 |
| Edson Alvarez | Yes | - | 23.3% | 4.40 | 2 |
| Jesus Gallardo | Yes | - | 23.1% | 4.70 | 2 |
| Guillermo Martinez | Yes | - | 23.0% | 4.50 | 2 |
| Jude Bellingham | Yes | - | 22.5% | 5.00 | 2 |
| Ivan Toney | Yes | - | 22.3% | 4.80 | 2 |
| Johan Vasquez | Yes | - | 21.5% | 4.80 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Cesar Saul Huerta Valera | Yes | - | 2.8% | 46.00 | 2 |
| Jesus Gallardo | Yes | - | 2.6% | 56.00 | 2 |
| Johan Vasquez | Yes | - | 2.6% | 56.00 | 2 |
| Cesar Montes | Yes | - | 2.5% | 61.00 | 2 |
| Edson Alvarez | Yes | - | 2.5% | 51.00 | 2 |
| Guillermo Martinez | Yes | - | 2.4% | 56.00 | 2 |
| Jorge Eduardo Sanchez Ramos | Yes | - | 2.2% | 66.00 | 2 |
| Mateo Chavez Garcia | Yes | - | 2.2% | 51.00 | 2 |

### Portugal vs Spain

- Event: `16ed3adcf661b3a9bea39871a2d204df`
- API teams: Spain at Portugal
- Commence time: 2026-07-06T19:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 23.4% (4.30, 8 books) | 26.3% (3.70, 8 books) | 50.3% (1.91, 8 books) |
| Total goals 2.5 | 52.0% (1.87, 7 books 2.5) | - | 48.0% (2.05, 7 books 2.5) |
| Both teams score | 54.7% (1.74, 5 books) | - | 45.3% (2.14, 5 books) |
| Qualification | 33.8% (2.92, 3 books) | - | 66.2% (1.47, 3 books) |
| Clean-sheet proxy | 19.8% (5.30, 5 books 0.5) | BTTS No: 45.3% (2.14, 5 books) | 33.8% (2.86, 2 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Mikel Oyarzabal | Yes | - | 42.1% | 2.50 | 5 |
| Borja Iglesias | Yes | - | 39.0% | 2.60 | 3 |
| Lamine Yamal | Yes | - | 35.5% | 2.95 | 5 |
| Ferran Torres Garcia | Yes | - | 34.1% | 3.05 | 4 |
| Cristiano Ronaldo | Yes | - | 34.0% | 3.05 | 5 |
| Goncalo Matias Ramos | Yes | - | 27.6% | 4.00 | 4 |
| Nico Williams | Yes | - | 27.0% | 4.00 | 4 |
| Victor Munoz | Yes | - | 23.8% | 4.60 | 3 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lamine Yamal | Over | 0.5 | 76.4% | 1.33 | 2 |
| Mikel Oyarzabal | Over | 0.5 | 73.0% | 1.38 | 2 |
| Ferran Torres Garcia | Over | 0.5 | 70.4% | 1.42 | 1 |
| Cristiano Ronaldo | Over | 0.5 | 67.2% | 1.55 | 2 |
| Nico Williams | Over | 0.5 | 64.1% | 1.56 | 1 |
| Dani Olmo | Over | 0.5 | 55.1% | 1.93 | 2 |
| Joao Felix Sequeira | Over | 0.5 | 54.6% | 1.83 | 1 |
| Alejandro Baena | Over | 0.5 | 52.0% | 2.20 | 2 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lamine Yamal | Over | 0.5 | 33.3% | 3.00 | 1 |
| Nico Williams | Over | 0.5 | 27.0% | 3.70 | 1 |
| Fabian Ruiz | Over | 0.5 | 24.4% | 4.10 | 1 |
| Ferran Torres Garcia | Over | 0.5 | 24.4% | 4.10 | 1 |
| Alejandro Baena | Over | 0.5 | 22.2% | 4.50 | 1 |
| Pedro Gonzalez Lopez | Over | 0.5 | 21.7% | 4.60 | 1 |
| Dani Olmo | Over | 0.5 | 20.4% | 4.90 | 1 |
| Pedro Porro | Over | 0.5 | 20.0% | 5.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Unai Simon | Over | 0.5 | 94.3% | 1.06 | 1 |
| Diogo Costa | Over | 1.5 | 87.0% | 1.15 | 1 |
| Unai Simon | Over | 1.5 | 77.5% | 1.29 | 1 |
| Diogo Costa | Over | 2.5 | 67.1% | 1.49 | 1 |
| Unai Simon | Over | 2.5 | 52.4% | 1.91 | 1 |
| Diogo Costa | Over | 3.5 | 45.5% | 2.20 | 1 |
| Unai Simon | Over | 3.5 | 30.8% | 3.25 | 1 |
| Diogo Costa | Over | 4.5 | 27.0% | 3.70 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Samuel Almeida Costa | Over | 0.5 | 97.1% | 1.03 | 1 |
| Joao Pedro Goncalves Neves | Over | 0.5 | 96.2% | 1.04 | 1 |
| Rodri | Over | 0.5 | 95.2% | 1.05 | 1 |
| Alex Grimaldo | Over | 0.5 | 94.3% | 1.06 | 1 |
| Eric Garcia Martret | Over | 0.5 | 94.3% | 1.06 | 1 |
| Pedro Porro | Over | 0.5 | 94.3% | 1.06 | 1 |
| Diogo Dalot | Over | 0.5 | 93.5% | 1.07 | 1 |
| Pablo Martin Paez Gavira | Over | 0.5 | 93.5% | 1.07 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Mikel Merino | Yes | - | 35.7% | 2.80 | 1 |
| Samuel Almeida Costa | Yes | - | 35.1% | 2.85 | 1 |
| Alejandro Baena | Yes | - | 33.3% | 3.00 | 1 |
| Ruben Dias | Yes | - | 32.3% | 3.10 | 1 |
| Joao Cancelo | Yes | - | 31.2% | 3.20 | 1 |
| Pablo Martin Paez Gavira | Yes | - | 31.2% | 3.20 | 1 |
| Renato Veiga | Yes | - | 31.2% | 3.20 | 1 |
| Nelson Semedo | Yes | - | 30.3% | 3.30 | 1 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Francisco Conceicao | Yes | - | 4.3% | 23.00 | 1 |
| Samuel Almeida Costa | Yes | - | 4.3% | 23.00 | 1 |
| Bruno Fernandes | Yes | - | 3.8% | 26.00 | 1 |
| Joao Felix Sequeira | Yes | - | 3.8% | 26.00 | 1 |
| Bernardo Silva | Yes | - | 3.2% | 31.00 | 1 |
| Goncalo Guedes | Yes | - | 3.2% | 31.00 | 1 |
| Pedro Neto | Yes | - | 3.2% | 31.00 | 1 |
| Alejandro Baena | Yes | - | 2.4% | 41.00 | 1 |

### USA vs Belgium

- Event: `810f80b3ae79f5e86b3747ca15718ed8`
- API teams: Belgium at USA
- Commence time: 2026-07-07T00:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 34.9% (2.80, 8 books) | 28.4% (3.46, 8 books) | 36.7% (2.65, 8 books) |
| Total goals 2.5 | 54.1% (1.80, 6 books 2.5) | - | 45.9% (2.16, 6 books 2.5) |
| Both teams score | 59.5% (1.61, 5 books) | - | 40.5% (2.40, 5 books) |
| Qualification | 49.2% (1.96, 3 books) | - | 50.8% (1.91, 3 books) |
| Clean-sheet proxy | 23.6% (4.40, 5 books 0.5) | BTTS No: 40.5% (2.40, 5 books) | 24.5% (4.10, 5 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Romelu Lukaku | Yes | - | 40.2% | 2.70 | 5 |
| Ricardo Pepi | Yes | - | 33.0% | 3.15 | 5 |
| Christian Pulisic | Yes | - | 31.8% | 3.30 | 5 |
| Haji Wright | Yes | - | 31.6% | 3.25 | 3 |
| Charles De Ketelaere | Yes | - | 26.1% | 4.10 | 5 |
| Matias Fernandez Pardo | Yes | - | 26.1% | 4.10 | 3 |
| Kevin De Bruyne | Yes | - | 25.5% | 4.30 | 5 |
| Leandro Trossard | Yes | - | 25.2% | 4.30 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Romelu Lukaku | Over | 0.5 | 69.8% | 1.50 | 2 |
| Ricardo Pepi | Over | 0.5 | 67.6% | 1.65 | 2 |
| Christian Pulisic | Over | 0.5 | 61.9% | 1.70 | 2 |
| Kevin De Bruyne | Over | 0.5 | 60.7% | 1.71 | 2 |
| Brendan Aaronson | Over | 0.5 | 57.5% | 1.74 | 1 |
| Leandro Trossard | Over | 0.5 | 56.2% | 1.82 | 2 |
| Charles De Ketelaere | Over | 0.5 | 54.6% | 2.00 | 2 |
| Jeremy Doku | Over | 0.5 | 54.3% | 2.05 | 2 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Kevin De Bruyne | Over | 0.5 | 31.2% | 3.20 | 1 |
| Jeremy Doku | Over | 0.5 | 23.8% | 4.20 | 1 |
| Maxim de Cuyper | Over | 0.5 | 23.8% | 4.20 | 1 |
| Sebastian Berhalter | Over | 0.5 | 23.8% | 4.20 | 1 |
| Brendan Aaronson | Over | 0.5 | 23.3% | 4.30 | 1 |
| Charles De Ketelaere | Over | 0.5 | 22.7% | 4.40 | 1 |
| Dodi Lukebakio | Over | 0.5 | 21.7% | 4.60 | 1 |
| Weston McKennie | Over | 0.5 | 21.7% | 4.60 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Thibaut Courtois | Over | 1.5 | 87.0% | 1.15 | 1 |
| Matthew Freese | Over | 1.5 | 84.7% | 1.18 | 1 |
| Thibaut Courtois | Over | 2.5 | 66.2% | 1.51 | 1 |
| Matthew Freese | Over | 2.5 | 63.7% | 1.57 | 1 |
| Thibaut Courtois | Over | 3.5 | 44.4% | 2.25 | 1 |
| Matthew Freese | Over | 3.5 | 41.7% | 2.40 | 1 |
| Matthew Freese | Over | 4.5 | 25.0% | 4.00 | 1 |
| Thibaut Courtois | Over | 4.5 | 25.0% | 4.00 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Nicolas Raskin | Over | 0.5 | 96.2% | 1.04 | 1 |
| Tyler Adams | Over | 0.5 | 96.2% | 1.04 | 1 |
| Antonee Robinson | Over | 0.5 | 95.2% | 1.05 | 1 |
| Amadou Onana | Over | 0.5 | 94.3% | 1.06 | 1 |
| Malik Tillman | Over | 0.5 | 94.3% | 1.06 | 1 |
| Sebastian Berhalter | Over | 0.5 | 94.3% | 1.06 | 1 |
| Youri Tielemans | Over | 0.5 | 94.3% | 1.06 | 1 |
| Cristian Roldan | Over | 0.5 | 93.5% | 1.07 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Sebastian Berhalter | Yes | - | 31.2% | 3.20 | 1 |
| Nicolas Raskin | Yes | - | 30.8% | 3.25 | 1 |
| Koni De Winter | Yes | - | 29.4% | 3.40 | 1 |
| Tyler Adams | Yes | - | 28.6% | 3.50 | 1 |
| Chris Richards | Yes | - | 27.8% | 3.60 | 1 |
| Thomas Meunier | Yes | - | 27.8% | 3.60 | 1 |
| Alejandro Zendejas | Yes | - | 26.3% | 3.80 | 1 |
| Miles Robinson | Yes | - | 26.3% | 3.80 | 1 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Amadou Onana | Yes | - | 2.8% | 36.00 | 1 |
| Nathan Ngoy | Yes | - | 2.8% | 36.00 | 1 |
| Nicolas Raskin | Yes | - | 2.8% | 36.00 | 1 |
| Arthur Theate | Yes | - | 2.4% | 41.00 | 1 |
| Sebastian Berhalter | Yes | - | 2.4% | 41.00 | 1 |
| Alejandro Zendejas | Yes | - | 2.0% | 51.00 | 1 |
| Alexis Saelemaekers | Yes | - | 2.0% | 51.00 | 1 |
| Antonee Robinson | Yes | - | 2.0% | 51.00 | 1 |

### Argentina vs Egypt

- Event: `190922affd0be754bfefd71548dbf90d`
- API teams: Egypt at Argentina
- Commence time: 2026-07-07T16:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 70.3% (1.36, 8 books) | 19.8% (5.00, 8 books) | 9.9% (10.50, 8 books) |
| Total goals 2.5 | 47.6% (2.04, 6 books 2.5) | - | 52.4% (1.85, 6 books 2.5) |
| Both teams score | 38.9% (2.48, 5 books) | - | 61.1% (1.60, 5 books) |
| Qualification | 84.1% (1.17, 3 books) | - | 15.9% (6.50, 3 books) |
| Clean-sheet proxy | 55.2% (1.72, 2 books 0.5) | BTTS No: 61.1% (1.60, 5 books) | 14.9% (7.00, 5 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lionel Messi | Yes | - | 56.0% | 1.85 | 5 |
| Lautaro Martinez | Yes | - | 41.6% | 2.55 | 5 |
| Jose Manuel Alberto Lopez | Yes | - | 40.2% | 2.75 | 3 |
| Julian Alvarez | Yes | - | 39.9% | 2.70 | 5 |
| Nicolas Paz Martinez | Yes | - | 28.5% | 4.00 | 4 |
| Giuliano Simeone | Yes | - | 24.8% | 4.10 | 4 |
| Thiago Almada | Yes | - | 23.7% | 5.00 | 5 |
| Nicolas Gonzalez | Yes | - | 20.9% | 5.50 | 4 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lionel Messi | Over | 0.5 | 90.1% | 1.11 | 1 |
| Lautaro Martinez | Over | 0.5 | 69.0% | 1.45 | 1 |
| Julian Alvarez | Over | 0.5 | 68.0% | 1.47 | 1 |
| Lionel Messi | Over | 1.5 | 64.1% | 1.56 | 1 |
| Thiago Almada | Over | 0.5 | 42.6% | 2.35 | 1 |
| Mohamed Salah | Over | 0.5 | 41.7% | 2.40 | 1 |
| Giovani Lo Celso | Over | 0.5 | 40.8% | 2.45 | 1 |
| Enzo Fernandez | Over | 0.5 | 40.0% | 2.50 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Mohamed El-Shenawy | Over | 1.5 | 93.5% | 1.07 | 1 |
| Al Mahdi Soliman | Over | 1.5 | 92.6% | 1.08 | 1 |
| Mohamed Alaa | Over | 1.5 | 92.6% | 1.08 | 1 |
| Mostafa Ahmed Shobeir | Over | 1.5 | 92.6% | 1.08 | 1 |
| Damian Emiliano Martinez | Over | 0.5 | 89.3% | 1.12 | 1 |
| Geronimo Rulli | Over | 0.5 | 89.3% | 1.12 | 1 |
| Juan Musso | Over | 0.5 | 89.3% | 1.12 | 1 |
| Mohamed El-Shenawy | Over | 2.5 | 78.7% | 1.27 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Mohanad Lasheen | Over | 0.5 | 96.2% | 1.04 | 1 |
| Exequiel Palacios | Over | 0.5 | 95.2% | 1.05 | 1 |
| Marwan Attia | Over | 0.5 | 95.2% | 1.05 | 1 |
| Mohamed Hany | Over | 0.5 | 95.2% | 1.05 | 1 |
| Yasser Ibrahim | Over | 0.5 | 94.3% | 1.06 | 1 |
| Enzo Fernandez | Over | 0.5 | 93.5% | 1.07 | 1 |
| Cristian Romero | Over | 0.5 | 92.6% | 1.08 | 1 |
| Nicolas Paz Martinez | Over | 0.5 | 92.6% | 1.08 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Nabil Emad Dunga | Yes | - | 35.7% | 2.80 | 1 |
| Hamdy Fathy | Yes | - | 33.3% | 3.00 | 1 |
| Mahmoud Saber | Yes | - | 33.3% | 3.00 | 1 |
| Marwan Attia | Yes | - | 32.3% | 3.10 | 1 |
| Hossam Abdelmaguid Abdelsalam | Yes | - | 30.8% | 3.25 | 1 |
| Ibrahim Adel | Yes | - | 30.3% | 3.30 | 1 |
| Karim Hafez | Yes | - | 28.6% | 3.50 | 1 |
| Mohanad Lasheen | Yes | - | 28.6% | 3.50 | 1 |

### Switzerland vs Colombia

- Event: `a6da973c5749ce60adab77d64b3664f4`
- API teams: Colombia at Switzerland
- Commence time: 2026-07-07T20:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 27.5% (3.60, 7 books) | 29.7% (3.30, 7 books) | 42.8% (2.28, 7 books) |
| Total goals 2.5 | 41.1% (2.32, 3 books 2.5) | - | 58.9% (1.62, 3 books 2.5) |
| Both teams score | 48.3% (1.96, 5 books) | - | 51.7% (1.83, 5 books) |
| Qualification | 40.8% (2.40, 3 books) | - | 59.2% (1.62, 3 books) |
| Clean-sheet proxy | 27.3% (3.60, 5 books 0.5) | BTTS No: 51.7% (1.83, 5 books) | 35.8% (2.64, 2 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Luis Fernando Diaz Marulanda | Yes | - | 30.5% | 3.50 | 4 |
| Luis Javier Suarez Charris | Yes | - | 29.4% | 3.50 | 3 |
| Juan Camilo Hernandez Suarez | Yes | - | 29.4% | 3.40 | 1 |
| Breel Embolo | Yes | - | 28.6% | 3.70 | 3 |
| Jhon Cordoba | Yes | - | 28.0% | 3.65 | 2 |
| Cedric Itten | Yes | - | 23.8% | 4.20 | 3 |
| Mohamed Zeki Amdouni | Yes | - | 22.2% | 4.50 | 3 |
| Carlos Andres Gomez | Yes | - | 21.3% | 4.90 | 2 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Luis Fernando Diaz Marulanda | Over | 0.5 | 67.6% | 1.48 | 1 |
| Luis Javier Suarez Charris | Over | 0.5 | 59.5% | 1.68 | 1 |
| Breel Embolo | Over | 0.5 | 58.1% | 1.72 | 1 |
| Dan Ndoye | Over | 0.5 | 54.1% | 1.85 | 1 |
| Gustavo Puerta | Over | 0.5 | 50.0% | 2.00 | 1 |
| James Rodriguez | Over | 0.5 | 47.6% | 2.10 | 1 |
| Jhon Arias | Over | 0.5 | 46.5% | 2.15 | 1 |
| Johan Manzambi | Over | 0.5 | 45.5% | 2.20 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Gregor Kobel | Over | 0.5 | 97.1% | 1.03 | 1 |
| Marvin Keller | Over | 0.5 | 97.1% | 1.03 | 1 |
| Yvon Mvogo | Over | 0.5 | 97.1% | 1.03 | 1 |
| Alvaro Montero | Over | 0.5 | 95.2% | 1.05 | 1 |
| Camilo Vargas | Over | 0.5 | 95.2% | 1.05 | 1 |
| David Ospina | Over | 0.5 | 95.2% | 1.05 | 1 |
| Gregor Kobel | Over | 1.5 | 82.6% | 1.21 | 1 |
| Marvin Keller | Over | 1.5 | 82.6% | 1.21 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Richard Rios Montoya | Over | 0.5 | 97.1% | 1.03 | 1 |
| Remo Freuler | Over | 0.5 | 96.2% | 1.04 | 1 |
| Aurele Amenda | Over | 0.5 | 94.3% | 1.06 | 1 |
| Daniel Munoz | Over | 0.5 | 94.3% | 1.06 | 1 |
| Miro Muheim | Over | 0.5 | 94.3% | 1.06 | 1 |
| Denis Zakaria | Over | 0.5 | 93.5% | 1.07 | 1 |
| Kevin Castano | Over | 0.5 | 93.5% | 1.07 | 1 |
| Ricardo Rodríguez | Over | 0.5 | 93.5% | 1.07 | 1 |

## API Details

- Markets requested: `h2h,to_qualify,totals,btts,team_totals,alternate_team_totals,player_goal_scorer_anytime,player_shots_on_target,player_assists,player_goalie_saves_alternate,player_tackles_alternate,player_to_receive_card,player_to_receive_red_card`
- The `/events` endpoint is used first to map PDF fixtures to Odds API event IDs.
- The `/events/{eventId}/odds` endpoint is then used for the requested markets.
- Displayed team-market probabilities are consensus no-vig probabilities within each bookmaker market group, averaged across bookmakers. One-sided player-prop rows use implied probability from the best listed decimal price. Best decimal odds are the maximum listed price across returned bookmakers.

Quota headers observed:

- events call cost 0 credits; remaining 408
- Paraguay vs France: cost 13 credits; remaining 395
- Canada vs Morocco: cost 13 credits; remaining 382
- Brazil vs Norway: cost 13 credits; remaining 369
- Mexico vs England: cost 13 credits; remaining 356
- Portugal vs Spain: cost 13 credits; remaining 343
- USA vs Belgium: cost 13 credits; remaining 330
- Argentina vs Egypt: cost 11 credits; remaining 319
- Switzerland vs Colombia: cost 10 credits; remaining 309

References:

- The Odds API docs: https://the-odds-api.com/liveapi/guides/v4/
- The Odds API betting markets: https://the-odds-api.com/sports-odds-data/betting-markets.html
- The Odds API sport keys: https://the-odds-api.com/sports-odds-data/sports-apis.html
