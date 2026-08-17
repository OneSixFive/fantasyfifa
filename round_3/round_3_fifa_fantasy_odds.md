# FIFA Fantasy Round 3 Odds Tracker

Generated: 2026-06-24T18:50:45Z

## Scope

- Fixtures: `world_cup_round_3_fixtures.pdf` (22 matches listed)
- Fantasy rules: `fifa_fantasy_2026_guidelines.pdf`
- Odds source: The Odds API sport key `soccer_fifa_world_cup`
- Regions requested: `us`
- Fixture timezone assumption for event matching: `Europe/Stockholm`
- API status: fetched 22 matched events from The Odds API
- Fixture PDF caveat: the document says 24 upcoming fixtures, but its fixture tables list 22 matches.

## Relevant Markets

| Fantasy signal | Rule impact | Odds API market |
|---|---:|---|
| Clean sheets | GK/DEF +4, MID +1; GK/DEF lose points for goals conceded | `team_totals` / `alternate_team_totals` opponent Under 0.5; `btts` No as weaker proxy |
| Team attacking strength | Goal and assist upside for attackers | `team_totals`, `totals`, `h2h` |
| Match win/progression strength | Useful for captaincy and team stacking | `h2h` |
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
| B | 2026-06-24 19:00 | Switzerland vs Canada | `c9ef5822ee64fd5275f7c73251bb56c7` - Canada at Switzerland (2026-06-24T19:00:00Z) |
| B | 2026-06-24 19:00 | Bosnia & Herzegovina vs Qatar | `512ac18beb5aa936a59f7ea3e497ada2` - Qatar at Bosnia & Herzegovina (2026-06-24T19:00:00Z) |
| C | 2026-06-24 22:00 | Scotland vs Brazil | `885ba95805db310a7bcc3fb1a7a6dd28` - Brazil at Scotland (2026-06-24T22:00:00Z) |
| C | 2026-06-24 22:00 | Morocco vs Haiti | `d1279ce7f33136a33e99ad442fc855e8` - Haiti at Morocco (2026-06-24T22:00:00Z) |
| A | 2026-06-25 01:00 | South Africa vs South Korea | `c0355dfc6e26ec327e379b6ef5824a5f` - South Korea at South Africa (2026-06-25T01:00:00Z) |
| A | 2026-06-25 01:00 | Czechia vs Mexico | `5993bd5196ca09f83990f0c3261e442e` - Mexico at Czech Republic (2026-06-25T01:00:00Z) |
| E | 2026-06-25 20:00 | Ecuador vs Germany | `0ec28b84ec399bd4dffbe8d1bc72b3c4` - Germany at Ecuador (2026-06-25T20:00:00Z) |
| E | 2026-06-25 20:00 | Curacao vs Ivory Coast | `a5a0b544a984ab16e564264f3e859b43` - Ivory Coast at Curaçao (2026-06-25T20:00:00Z) |
| F | 2026-06-25 23:00 | Tunisia vs Netherlands | `f3c4657daa143a0c5bd62cb370d01ce4` - Netherlands at Tunisia (2026-06-25T23:00:00Z) |
| F | 2026-06-25 23:00 | Japan vs Sweden | `0ed0233bddc4eafc8507f86a9c17b998` - Sweden at Japan (2026-06-25T23:00:00Z) |
| D | 2026-06-26 02:00 | Paraguay vs Australia | `22f6ac06dfcc88a847920f62633e6459` - Australia at Paraguay (2026-06-26T02:00:00Z) |
| D | 2026-06-26 02:00 | Turkey vs USA | `f41aeac9a8343a84b4950f15ea25fba2` - USA at Turkey (2026-06-26T02:00:00Z) |
| I | 2026-06-26 19:00 | Norway vs France | `b86b4d60f773e9e3c46c00e9a6496e79` - France at Norway (2026-06-26T19:00:00Z) |
| I | 2026-06-26 19:00 | Senegal vs Iraq | `7e6aee294ea1a4792c59558791084528` - Iraq at Senegal (2026-06-26T19:00:00Z) |
| H | 2026-06-27 00:00 | Uruguay vs Spain | `dcff2e31c0bce001a4db5caaf4fa8822` - Spain at Uruguay (2026-06-27T00:00:00Z) |
| H | 2026-06-27 00:00 | Cape Verde vs Saudi Arabia | `e07b1926be5a4d515c7eb108dbcee9c5` - Saudi Arabia at Cape Verde (2026-06-27T00:00:00Z) |
| G | 2026-06-27 03:00 | Egypt vs Iran | `3e3b5fa2b3c963e74cf044c60db0b573` - Iran at Egypt (2026-06-27T03:00:00Z) |
| G | 2026-06-27 03:00 | New Zealand vs Belgium | `581691da05dcd75b5c6d3be91ee9d2ab` - Belgium at New Zealand (2026-06-27T03:00:00Z) |
| L | 2026-06-27 21:00 | Croatia vs Ghana | `537c0997cd899394f47f16545b7068b2` - Ghana at Croatia (2026-06-27T21:00:00Z) |
| L | 2026-06-27 21:00 | Panama vs England | `4be17c8e1ccfecb0f2a5ef79e045c415` - England at Panama (2026-06-27T21:00:00Z) |
| K | 2026-06-27 23:30 | Colombia vs Portugal | `67ae5751c401a98409b8566ae4897069` - Portugal at Colombia (2026-06-27T23:30:00Z) |
| K | 2026-06-27 23:30 | DR Congo vs Uzbekistan | `13eab94a136b9c264ba974cf437a5f71` - Uzbekistan at DR Congo (2026-06-27T23:30:00Z) |

## Quick Fantasy Angles

Strongest match-result favorites:

| Team | Fixture | Consensus probability | Best decimal | Books |
|---|---|---:|---:|---:|
| Netherlands | Tunisia vs Netherlands | 86.2% | 1.12 | 9 |
| Ivory Coast | Curacao vs Ivory Coast | 82.8% | 1.17 | 9 |
| Belgium | New Zealand vs Belgium | 81.8% | 1.19 | 9 |
| Morocco | Morocco vs Haiti | 81.7% | 1.18 | 9 |
| England | Panama vs England | 81.7% | 1.17 | 9 |
| Senegal | Senegal vs Iraq | 77.9% | 1.24 | 9 |
| Brazil | Scotland vs Brazil | 73.0% | 1.32 | 9 |
| Bosnia & Herzegovina | Bosnia & Herzegovina vs Qatar | 67.8% | 1.43 | 9 |
| Spain | Uruguay vs Spain | 63.5% | 1.53 | 9 |
| South Korea | South Africa vs South Korea | 60.1% | 1.62 | 9 |

Best direct clean-sheet proxies from opponent Under 0.5 team totals:

| Team | Fixture | Consensus probability | Best decimal | Books |
|---|---|---:|---:|---:|
| Netherlands | Tunisia vs Netherlands | 62.5% | 1.54 | 2 |
| Morocco | Morocco vs Haiti | 59.8% | 1.65 | 3 |
| Ivory Coast | Curacao vs Ivory Coast | 59.4% | 1.61 | 2 |
| Belgium | New Zealand vs Belgium | 56.2% | 1.72 | 2 |
| Brazil | Scotland vs Brazil | 55.4% | 1.74 | 3 |
| England | Panama vs England | 54.7% | 1.74 | 2 |
| Senegal | Senegal vs Iraq | 52.3% | 1.83 | 2 |
| Bosnia & Herzegovina | Bosnia & Herzegovina vs Qatar | 45.4% | 2.18 | 3 |
| South Korea | South Africa vs South Korea | 45.1% | 2.12 | 3 |
| Spain | Uruguay vs Spain | 44.8% | 2.12 | 2 |

Highest goal environments by Over 2.5:

| Fixture | Consensus probability | Best decimal | Books |
|---|---:|---:|---:|
| Norway vs France | 65.6% | 1.71 | 5 |
| Senegal vs Iraq | 60.8% | 1.55 | 1 |
| Morocco vs Haiti | 60.3% | 1.57 | 1 |
| Bosnia & Herzegovina vs Qatar | 57.8% | 1.69 | 2 |
| Turkey vs USA | 55.3% | 1.74 | 6 |
| Ecuador vs Germany | 55.1% | 1.74 | 6 |
| Japan vs Sweden | 54.8% | 1.78 | 7 |
| Colombia vs Portugal | 54.0% | 2.11 | 7 |
| Scotland vs Brazil | 53.1% | 1.83 | 7 |
| Uruguay vs Spain | 52.0% | 1.88 | 7 |

## Odds Summary

### Switzerland vs Canada

- Event: `c9ef5822ee64fd5275f7c73251bb56c7`
- API teams: Canada at Switzerland
- Commence time: 2026-06-24T19:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 37.8% (2.56, 9 books) | 32.3% (3.00, 9 books) | 29.9% (3.28, 9 books) |
| Total goals 2.5 | 42.8% (2.30, 6 books 2.5) | - | 57.2% (1.69, 6 books 2.5) |
| Both teams score | 52.1% (1.85, 5 books) | - | 47.9% (2.04, 5 books) |
| Clean-sheet proxy | 32.1% (3.10, 2 books 0.5) | BTTS No: 47.9% (2.04, 5 books) | 27.8% (3.80, 5 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Breel Embolo | Yes | - | 31.2% | 3.20 | 5 |
| Cyle Larin | Yes | - | 24.4% | 4.10 | 5 |
| Johan Manzambi | Yes | - | 20.4% | 4.90 | 5 |
| Granit Xhaka | Yes | - | 14.3% | 7.00 | 5 |
| Ali Ahmed | Yes | - | 12.5% | 8.00 | 5 |
| Djibril Sow | Yes | - | 8.3% | 12.00 | 5 |
| Alistair Johnston | Yes | - | 5.0% | 20.00 | 5 |
| Derek Cornelius | Yes | - | 3.4% | 29.00 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Breel Embolo | Over | 0.5 | 67.6% | 1.48 | 2 |
| Cyle Larin | Over | 0.5 | 61.0% | 1.64 | 2 |
| Breel Embolo | Over | 1.5 | 33.3% | 3.00 | 2 |
| Ali Ahmed | Over | 0.5 | 29.9% | 3.35 | 2 |
| Alistair Johnston | Over | 0.5 | 17.2% | 5.80 | 2 |
| Breel Embolo | Over | 2.5 | 13.3% | 7.50 | 2 |
| Ali Ahmed | Over | 1.5 | 8.3% | 12.00 | 1 |
| Breel Embolo | Over | 3.5 | 4.3% | 23.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ali Ahmed | Over | 0.5 | 20.8% | 4.80 | 1 |
| Johan Manzambi | Over | 0.5 | 19.6% | 5.10 | 1 |
| Breel Embolo | Over | 0.5 | 16.7% | 6.00 | 1 |
| Djibril Sow | Over | 0.5 | 16.7% | 6.00 | 1 |
| Granit Xhaka | Over | 0.5 | 16.7% | 6.00 | 1 |
| Cyle Larin | Over | 0.5 | 13.3% | 7.50 | 1 |
| Alistair Johnston | Over | 0.5 | 12.5% | 8.00 | 1 |
| Derek Cornelius | Over | 0.5 | 6.2% | 16.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Gregor Kobel | Over | 0.5 | 94.3% | 1.06 | 1 |
| Maxime Crepeau | Over | 1.5 | 84.0% | 1.19 | 1 |
| Gregor Kobel | Over | 1.5 | 76.9% | 1.30 | 1 |
| Maxime Crepeau | Over | 2.5 | 62.9% | 1.59 | 1 |
| Gregor Kobel | Over | 2.5 | 54.6% | 1.83 | 1 |
| Maxime Crepeau | Over | 3.5 | 40.8% | 2.45 | 1 |
| Gregor Kobel | Over | 3.5 | 30.3% | 3.30 | 1 |
| Gregor Kobel | Over | 4.5 | 15.4% | 6.50 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alistair Johnston | Over | 0.5 | 94.3% | 1.06 | 2 |
| Alfie Jones | Over | 0.5 | 87.0% | 1.15 | 1 |
| Ali Ahmed | Over | 0.5 | 87.0% | 1.15 | 2 |
| Alistair Johnston | Over | 1.5 | 74.6% | 1.34 | 2 |
| Ali Ahmed | Over | 1.5 | 58.5% | 1.71 | 2 |
| Alfie Jones | Over | 1.5 | 57.5% | 1.74 | 1 |
| Ali Ahmed | Over | 2.5 | 31.2% | 3.20 | 2 |
| Alfie Jones | Over | 2.5 | 30.3% | 3.30 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Aurele Amenda | Yes | - | 21.3% | 4.70 | 1 |
| Ardon Jashari | Yes | - | 19.0% | 5.25 | 1 |
| Alistair Johnston | Yes | - | 15.4% | 6.50 | 2 |
| Breel Embolo | Yes | - | 15.4% | 6.50 | 2 |
| Alphonso Davies | Yes | - | 14.3% | 7.00 | 1 |
| Ali Ahmed | Yes | - | 13.3% | 7.50 | 2 |
| Cedric Itten | Yes | - | 13.3% | 7.50 | 1 |
| Christian Fassnacht | Yes | - | 12.5% | 8.00 | 1 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Aurele Amenda | Yes | - | 1.8% | 56.00 | 1 |
| Ardon Jashari | Yes | - | 1.5% | 66.00 | 2 |
| Breel Embolo | Yes | - | 1.5% | 66.00 | 2 |
| Alistair Johnston | Yes | - | 1.3% | 76.00 | 2 |
| Ali Ahmed | Yes | - | 1.2% | 81.00 | 2 |
| Alphonso Davies | Yes | - | 1.2% | 81.00 | 1 |
| Cedric Itten | Yes | - | 1.2% | 81.00 | 2 |
| Christian Fassnacht | Yes | - | 1.1% | 91.00 | 1 |

### Bosnia & Herzegovina vs Qatar

- Event: `512ac18beb5aa936a59f7ea3e497ada2`
- API teams: Qatar at Bosnia & Herzegovina
- Commence time: 2026-06-24T19:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 67.8% (1.43, 9 books) | 19.0% (5.20, 9 books) | 13.2% (8.00, 9 books) |
| Total goals 2.5 | 57.8% (1.69, 2 books 2.5) | - | 61.5% (2.32, 3 books 2.5) |
| Both teams score | 49.3% (1.96, 5 books) | - | 50.7% (1.93, 5 books) |
| Clean-sheet proxy | 45.4% (2.18, 3 books 0.5) | BTTS No: 50.7% (1.93, 5 books) | 13.7% (7.30, 5 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Edin Dzeko | Yes | - | 48.1% | 2.08 | 5 |
| Ermedin Demirovic | Yes | - | 37.7% | 2.65 | 5 |
| Esmir Bajraktarevic | Yes | - | 25.0% | 4.00 | 5 |
| Akram Afif | Yes | - | 20.0% | 5.00 | 5 |
| Edmilson Junior | Yes | - | 14.3% | 7.00 | 5 |
| Boualem Khoukhi | Yes | - | 5.6% | 18.00 | 5 |
| Ahmed Fathi | Yes | - | 4.8% | 21.00 | 5 |
| Arjan Malic | Yes | - | 4.8% | 21.00 | 4 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Edin Dzeko | Over | 0.5 | 77.5% | 1.29 | 2 |
| Akram Afif | Over | 0.5 | 42.6% | 2.35 | 2 |
| Arjan Malic | Over | 0.5 | 24.4% | 4.10 | 2 |
| Boualem Khoukhi | Over | 0.5 | 23.3% | 4.30 | 2 |
| Ahmed Fathi | Over | 0.5 | 15.4% | 6.50 | 2 |
| Akram Afif | Over | 1.5 | 10.5% | 9.50 | 2 |
| Boualem Khoukhi | Over | 1.5 | 5.9% | 17.00 | 1 |
| Arjan Malic | Over | 1.5 | 3.6% | 28.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Edin Dzeko | Over | 0.5 | 32.3% | 3.10 | 1 |
| Esmir Bajraktarevic | Over | 0.5 | 28.6% | 3.50 | 1 |
| Ermedin Demirovic | Over | 0.5 | 21.7% | 4.60 | 1 |
| Akram Afif | Over | 0.5 | 17.2% | 5.80 | 1 |
| Arjan Malic | Over | 0.5 | 11.8% | 8.50 | 1 |
| Edmilson Junior | Over | 0.5 | 11.8% | 8.50 | 1 |
| Ahmed Fathi | Over | 0.5 | 8.3% | 12.00 | 1 |
| Boualem Khoukhi | Over | 0.5 | 4.8% | 21.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Mahmoud Abunada | Over | 1.5 | 94.3% | 1.06 | 1 |
| Nikola Vasilj | Over | 0.5 | 90.9% | 1.10 | 1 |
| Mahmoud Abunada | Over | 2.5 | 80.6% | 1.24 | 1 |
| Nikola Vasilj | Over | 1.5 | 65.4% | 1.53 | 1 |
| Mahmoud Abunada | Over | 3.5 | 62.1% | 1.61 | 1 |
| Mahmoud Abunada | Over | 4.5 | 42.6% | 2.35 | 1 |
| Nikola Vasilj | Over | 2.5 | 38.5% | 2.60 | 1 |
| Nikola Vasilj | Over | 3.5 | 19.0% | 5.25 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ahmed Fathi | Over | 0.5 | 94.3% | 1.06 | 2 |
| Arjan Malic | Over | 0.5 | 87.7% | 1.14 | 2 |
| Ahmed Fathi | Over | 1.5 | 77.5% | 1.29 | 2 |
| Akram Afif | Over | 0.5 | 59.2% | 1.69 | 2 |
| Ahmed Fathi | Over | 2.5 | 52.4% | 1.91 | 2 |
| Akram Afif | Over | 1.5 | 43.5% | 2.30 | 1 |
| Ahmed Fathi | Over | 3.5 | 35.7% | 2.80 | 1 |
| Akram Afif | Over | 2.5 | 19.0% | 5.25 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ahmed Fathi | Yes | - | 37.0% | 2.70 | 2 |
| Ali Almoez | Yes | - | 33.3% | 3.00 | 1 |
| Al Hashmi Al Hussain | Yes | - | 30.3% | 3.30 | 1 |
| Abdulaziz Hatem | Yes | - | 28.2% | 3.55 | 1 |
| Ahmed Alaaeldin | Yes | - | 20.8% | 4.80 | 1 |
| Amar Dedic | Yes | - | 19.0% | 5.25 | 1 |
| Akram Afif | Yes | - | 18.2% | 5.50 | 2 |
| Amar Memic | Yes | - | 15.4% | 6.50 | 1 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ahmed Fathi | Yes | - | 3.2% | 31.00 | 1 |
| Ali Almoez | Yes | - | 2.8% | 36.00 | 1 |
| Al Hashmi Al Hussain | Yes | - | 2.4% | 41.00 | 1 |
| Abdulaziz Hatem | Yes | - | 2.2% | 46.00 | 1 |
| Akram Afif | Yes | - | 1.8% | 56.00 | 1 |
| Ahmed Alaaeldin | Yes | - | 1.6% | 61.00 | 1 |
| Amar Dedic | Yes | - | 1.5% | 66.00 | 1 |
| Amar Memic | Yes | - | 1.3% | 76.00 | 1 |

### Scotland vs Brazil

- Event: `885ba95805db310a7bcc3fb1a7a6dd28`
- API teams: Brazil at Scotland
- Commence time: 2026-06-24T22:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 9.6% (10.50, 9 books) | 17.4% (5.70, 9 books) | 73.0% (1.32, 9 books) |
| Total goals 2.5 | 53.1% (1.83, 7 books 2.5) | - | 46.9% (2.05, 7 books 2.5) |
| Both teams score | 40.7% (2.38, 5 books) | - | 59.3% (1.63, 5 books) |
| Clean-sheet proxy | 13.5% (7.80, 4 books 0.5) | BTTS No: 59.3% (1.63, 5 books) | 55.4% (1.74, 3 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Carlos Casemiro | Yes | - | 16.0% | 6.25 | 5 |
| Che Adams | Yes | - | 15.4% | 6.50 | 5 |
| Bruno Guimaraes | Yes | - | 14.3% | 7.00 | 5 |
| Ben Doak | Yes | - | 8.3% | 12.00 | 2 |
| Alex Sandro Lobo | Yes | - | 6.7% | 15.00 | 4 |
| Aaron Hickey | Yes | - | 2.4% | 41.00 | 5 |
| Andrew Robertson | Yes | - | 2.4% | 41.00 | 5 |
| Anthony Ralston | Yes | - | 2.4% | 41.00 | 4 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Carlos Casemiro | Over | 0.5 | 40.0% | 2.50 | 2 |
| Bruno Guimaraes | Over | 0.5 | 33.9% | 2.95 | 2 |
| Alex Sandro Lobo | Over | 0.5 | 19.2% | 5.20 | 1 |
| Andrew Robertson | Over | 0.5 | 12.5% | 8.00 | 2 |
| Carlos Casemiro | Over | 1.5 | 12.5% | 8.00 | 2 |
| Aaron Hickey | Over | 0.5 | 11.8% | 8.50 | 2 |
| Anthony Ralston | Over | 0.5 | 11.8% | 8.50 | 1 |
| Bruno Guimaraes | Over | 1.5 | 11.8% | 8.50 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Endrick Felipe Moreira de Sousa | Over | 0.5 | 28.6% | 3.50 | 1 |
| Carlos Casemiro | Over | 0.5 | 20.8% | 4.80 | 1 |
| Bruno Guimaraes | Over | 0.5 | 20.4% | 4.90 | 1 |
| Douglas Santos de Melo | Over | 0.5 | 20.4% | 4.90 | 1 |
| Danilo Luiz da Silva | Over | 0.5 | 15.4% | 6.50 | 1 |
| Che Adams | Over | 0.5 | 10.5% | 9.50 | 1 |
| Andrew Robertson | Over | 0.5 | 9.1% | 11.00 | 1 |
| Aaron Hickey | Over | 0.5 | 5.6% | 18.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Angus Gunn | Over | 1.5 | 94.3% | 1.06 | 1 |
| Angus Gunn | Over | 2.5 | 82.0% | 1.22 | 1 |
| Angus Gunn | Over | 3.5 | 64.1% | 1.56 | 1 |
| Angus Gunn | Over | 4.5 | 44.4% | 2.25 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Aaron Hickey | Over | 0.5 | 95.2% | 1.05 | 1 |
| Andrew Robertson | Over | 0.5 | 90.1% | 1.11 | 2 |
| Alex Sandro Lobo | Over | 0.5 | 87.0% | 1.15 | 2 |
| Aaron Hickey | Over | 1.5 | 71.4% | 1.40 | 2 |
| Andrew Robertson | Over | 1.5 | 62.1% | 1.61 | 2 |
| Alex Sandro Lobo | Over | 1.5 | 56.5% | 1.77 | 2 |
| Aaron Hickey | Over | 2.5 | 45.5% | 2.20 | 2 |
| Alex Sandro Lobo | Over | 2.5 | 28.6% | 3.50 | 2 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Aaron Hickey | Yes | - | 26.3% | 3.80 | 2 |
| Carlos Casemiro | Yes | - | 24.4% | 4.10 | 2 |
| Ben Doak | Yes | - | 23.8% | 4.20 | 1 |
| Andrew Robertson | Yes | - | 19.0% | 5.25 | 2 |
| Bruno Guimaraes | Yes | - | 19.0% | 5.25 | 2 |
| Alex Sandro Lobo | Yes | - | 18.2% | 5.50 | 2 |
| Anthony Ralston | Yes | - | 16.7% | 6.00 | 2 |
| Angus Gunn | Yes | - | 9.1% | 11.00 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Aaron Hickey | Yes | - | 2.2% | 46.00 | 2 |
| Ben Doak | Yes | - | 2.0% | 51.00 | 1 |
| Carlos Casemiro | Yes | - | 2.0% | 51.00 | 2 |
| Andrew Robertson | Yes | - | 1.6% | 61.00 | 2 |
| Bruno Guimaraes | Yes | - | 1.6% | 61.00 | 2 |
| Alex Sandro Lobo | Yes | - | 1.5% | 66.00 | 1 |
| Angus Gunn | Yes | - | 1.4% | 71.00 | 1 |
| Anthony Ralston | Yes | - | 1.3% | 76.00 | 2 |

### Morocco vs Haiti

- Event: `d1279ce7f33136a33e99ad442fc855e8`
- API teams: Haiti at Morocco
- Commence time: 2026-06-24T22:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 81.7% (1.18, 9 books) | 12.6% (8.25, 9 books) | 5.7% (19.00, 9 books) |
| Total goals 2.5 | 60.3% (1.57, 1 books 2.5) | - | 39.7% (2.38, 1 books 2.5) |
| Both teams score | 38.0% (2.60, 5 books) | - | 62.0% (1.55, 5 books) |
| Clean-sheet proxy | 59.8% (1.65, 3 books 0.5) | BTTS No: 62.0% (1.55, 5 books) | 9.1% (11.60, 4 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ayoub El Kaabi | Yes | - | 43.5% | 2.30 | 4 |
| Brahim Diaz | Yes | - | 42.6% | 2.35 | 5 |
| Azzedine Ounahi | Yes | - | 29.4% | 3.40 | 5 |
| Ayoube Amaimouni-Echghouyab | Yes | - | 27.4% | 3.65 | 3 |
| Achraf Hakimi | Yes | - | 22.7% | 4.40 | 5 |
| Bilal El Khannous | Yes | - | 21.3% | 4.70 | 5 |
| Ayyoub Bouaddi | Yes | - | 11.8% | 8.50 | 5 |
| Anass Salah-Eddine | Yes | - | 6.2% | 16.00 | 4 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ayoub El Kaabi | Over | 0.5 | 68.0% | 1.47 | 1 |
| Achraf Hakimi | Over | 0.5 | 52.4% | 1.91 | 2 |
| Ayoub El Kaabi | Over | 1.5 | 33.3% | 3.00 | 1 |
| Ayyoub Bouaddi | Over | 0.5 | 25.0% | 4.00 | 2 |
| Anass Salah-Eddine | Over | 0.5 | 21.3% | 4.70 | 1 |
| Achraf Hakimi | Over | 1.5 | 18.2% | 5.50 | 2 |
| Ayoub El Kaabi | Over | 2.5 | 14.3% | 7.00 | 1 |
| Achraf Hakimi | Over | 2.5 | 4.8% | 21.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Bilal El Khannous | Over | 0.5 | 39.2% | 2.55 | 1 |
| Achraf Hakimi | Over | 0.5 | 35.1% | 2.85 | 1 |
| Azzedine Ounahi | Over | 0.5 | 33.9% | 2.95 | 1 |
| Brahim Diaz | Over | 0.5 | 33.9% | 2.95 | 1 |
| Ayyoub Bouaddi | Over | 0.5 | 18.2% | 5.50 | 1 |
| Chadi Riad | Over | 0.5 | 13.3% | 7.50 | 1 |
| Carlens Arcus | Over | 0.5 | 7.7% | 13.00 | 1 |
| Danley Jean Jacques | Over | 0.5 | 6.7% | 15.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Johnny Placide | Over | 1.5 | 96.2% | 1.04 | 1 |
| Johnny Placide | Over | 2.5 | 87.0% | 1.15 | 1 |
| Yassine Bounou | Over | 0.5 | 87.0% | 1.15 | 1 |
| Johnny Placide | Over | 3.5 | 69.9% | 1.43 | 1 |
| Yassine Bounou | Over | 1.5 | 58.5% | 1.71 | 1 |
| Johnny Placide | Over | 4.5 | 51.3% | 1.95 | 1 |
| Yassine Bounou | Over | 2.5 | 31.2% | 3.20 | 1 |
| Yassine Bounou | Over | 3.5 | 13.3% | 7.50 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Achraf Hakimi | Over | 0.5 | 90.1% | 1.11 | 2 |
| Anass Salah-Eddine | Over | 0.5 | 90.1% | 1.11 | 2 |
| Anass Salah-Eddine | Over | 1.5 | 64.9% | 1.54 | 2 |
| Achraf Hakimi | Over | 1.5 | 62.1% | 1.61 | 2 |
| Ayoub El Kaabi | Over | 0.5 | 61.7% | 1.62 | 2 |
| Ayoub El Kaabi | Over | 1.5 | 40.8% | 2.45 | 1 |
| Anass Salah-Eddine | Over | 2.5 | 39.2% | 2.55 | 2 |
| Achraf Hakimi | Over | 2.5 | 34.7% | 2.88 | 2 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ayyoub Bouaddi | Yes | - | 13.3% | 7.50 | 2 |
| Achraf Hakimi | Yes | - | 12.5% | 8.00 | 2 |
| Azzedine Ounahi | Yes | - | 11.8% | 8.50 | 2 |
| Ayoube Amaimouni-Echghouyab | Yes | - | 10.5% | 9.50 | 2 |
| Alexandre Pierre | Yes | - | 9.1% | 11.00 | 2 |
| Anass Salah-Eddine | Yes | - | 8.3% | 12.00 | 2 |
| Ayoub El Kaabi | Yes | - | 5.3% | 19.00 | 2 |
| Ahmed Tagnaouti | Yes | - | 4.8% | 21.00 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alexandre Pierre | Yes | - | 1.4% | 71.00 | 1 |
| Ayyoub Bouaddi | Yes | - | 1.3% | 76.00 | 2 |
| Achraf Hakimi | Yes | - | 1.1% | 91.00 | 2 |
| Azzedine Ounahi | Yes | - | 1.1% | 91.00 | 2 |
| Ahmed Tagnaouti | Yes | - | 1.0% | 101.00 | 1 |
| Ayoube Amaimouni-Echghouyab | Yes | - | 1.0% | 101.00 | 2 |
| Anass Salah-Eddine | Yes | - | 0.8% | 121.00 | 2 |
| Ayoub El Kaabi | Yes | - | 0.6% | 171.00 | 1 |

### South Africa vs South Korea

- Event: `c0355dfc6e26ec327e379b6ef5824a5f`
- API teams: South Korea at South Africa
- Commence time: 2026-06-25T01:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 15.8% (6.45, 9 books) | 24.0% (4.10, 9 books) | 60.1% (1.62, 9 books) |
| Total goals 2.5 | 47.4% (2.09, 7 books 2.5) | - | 52.6% (1.86, 7 books 2.5) |
| Both teams score | 46.6% (2.05, 5 books) | - | 53.4% (1.77, 5 books) |
| Clean-sheet proxy | 18.2% (5.70, 5 books 0.5) | BTTS No: 53.4% (1.77, 5 books) | 45.1% (2.12, 3 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Cho Gue-sung | Yes | - | 30.3% | 3.30 | 4 |
| Bae Jun-ho | Yes | - | 21.7% | 4.60 | 3 |
| Eom Ji-sung | Yes | - | 21.7% | 4.60 | 3 |
| Evidence Makgopa | Yes | - | 16.7% | 6.00 | 5 |
| Cho Wi-je | Yes | - | 7.1% | 14.00 | 3 |
| Aubrey Modiba | Yes | - | 4.3% | 23.00 | 5 |
| Gi-hyuk Lee | Yes | - | 3.4% | 29.00 | 5 |
| Bradley Cross | Yes | - | 2.2% | 46.00 | 3 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Cho Gue-sung | Over | 0.5 | 55.6% | 1.80 | 1 |
| Evidence Makgopa | Over | 0.5 | 48.8% | 2.05 | 2 |
| Cho Gue-sung | Over | 1.5 | 22.7% | 4.40 | 1 |
| Aubrey Modiba | Over | 0.5 | 20.0% | 5.00 | 2 |
| Gi-hyuk Lee | Over | 0.5 | 20.0% | 5.00 | 2 |
| Evidence Makgopa | Over | 1.5 | 16.7% | 6.00 | 2 |
| Evidence Makgopa | Over | 2.5 | 4.3% | 23.00 | 1 |
| Aubrey Modiba | Over | 1.5 | 3.2% | 31.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Heung-Min Son | Over | 0.5 | 35.7% | 2.80 | 1 |
| Hwang In-beom | Over | 0.5 | 22.2% | 4.50 | 1 |
| Hwang Hee-Chan | Over | 0.5 | 19.6% | 5.10 | 1 |
| Evidence Makgopa | Over | 0.5 | 10.5% | 9.50 | 1 |
| Aubrey Modiba | Over | 0.5 | 9.5% | 10.50 | 1 |
| Gi-hyuk Lee | Over | 0.5 | 7.7% | 13.00 | 1 |
| Han-beom Lee | Over | 0.5 | 7.7% | 13.00 | 1 |
| Ime Okon | Over | 0.5 | 3.8% | 26.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Kim Seung-gyu | Over | 0.5 | 91.7% | 1.09 | 1 |
| Ronwen Williams | Over | 1.5 | 89.3% | 1.12 | 1 |
| Ronwen Williams | Over | 2.5 | 70.9% | 1.41 | 1 |
| Kim Seung-gyu | Over | 1.5 | 69.4% | 1.44 | 1 |
| Ronwen Williams | Over | 3.5 | 50.0% | 2.00 | 1 |
| Kim Seung-gyu | Over | 2.5 | 42.6% | 2.35 | 1 |
| Kim Seung-gyu | Over | 3.5 | 22.2% | 4.50 | 1 |
| Kim Seung-gyu | Over | 4.5 | 10.0% | 10.00 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Aubrey Modiba | Over | 0.5 | 94.3% | 1.06 | 2 |
| Bradley Cross | Over | 0.5 | 94.3% | 1.06 | 2 |
| Bae Jun-ho | Over | 0.5 | 76.9% | 1.30 | 2 |
| Aubrey Modiba | Over | 1.5 | 74.6% | 1.34 | 2 |
| Aubrey Modiba | Over | 2.5 | 48.8% | 2.05 | 2 |
| Bae Jun-ho | Over | 1.5 | 41.7% | 2.40 | 2 |
| Aubrey Modiba | Over | 3.5 | 27.8% | 3.60 | 1 |
| Bae Jun-ho | Over | 2.5 | 18.2% | 5.50 | 2 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Gi-hyuk Lee | Yes | - | 24.4% | 4.10 | 2 |
| Cho Wi-je | Yes | - | 22.2% | 4.50 | 2 |
| Aubrey Modiba | Yes | - | 20.0% | 5.00 | 2 |
| Cho Gue-sung | Yes | - | 16.7% | 6.00 | 2 |
| Bradley Cross | Yes | - | 14.3% | 7.00 | 2 |
| Bae Jun-ho | Yes | - | 10.5% | 9.50 | 2 |
| Eom Ji-sung | Yes | - | 10.5% | 9.50 | 2 |
| Evidence Makgopa | Yes | - | 9.1% | 11.00 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Gi-hyuk Lee | Yes | - | 2.0% | 51.00 | 1 |
| Cho Wi-je | Yes | - | 1.8% | 56.00 | 1 |
| Aubrey Modiba | Yes | - | 1.6% | 61.00 | 1 |
| Cho Gue-sung | Yes | - | 1.4% | 71.00 | 1 |
| Bradley Cross | Yes | - | 1.2% | 81.00 | 1 |
| Bae Jun-ho | Yes | - | 1.0% | 101.00 | 1 |
| Eom Ji-sung | Yes | - | 1.0% | 101.00 | 1 |
| Evidence Makgopa | Yes | - | 0.9% | 111.00 | 1 |

### Czechia vs Mexico

- Event: `5993bd5196ca09f83990f0c3261e442e`
- API teams: Mexico at Czech Republic
- Commence time: 2026-06-25T01:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 25.5% (3.88, 9 books) | 25.0% (4.00, 9 books) | 49.5% (1.95, 9 books) |
| Total goals 2.5 | 47.7% (2.02, 7 books 2.5) | - | 52.3% (1.85, 7 books 2.5) |
| Both teams score | 50.7% (1.93, 5 books) | - | 49.3% (1.93, 5 books) |
| Clean-sheet proxy | 22.9% (4.20, 4 books 0.5) | BTTS No: 49.3% (1.93, 5 books) | 36.2% (2.70, 3 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Armando Gonzalez Alba | Yes | - | 33.9% | 2.95 | 3 |
| Cesar Saul Huerta Valera | Yes | - | 21.3% | 4.70 | 5 |
| Adam Hlozek | Yes | - | 17.9% | 5.60 | 5 |
| Brian Gutierrez | Yes | - | 17.9% | 5.60 | 5 |
| Alvaro Fidalgo | Yes | - | 14.3% | 7.00 | 5 |
| Cesar Montes | Yes | - | 8.3% | 12.00 | 5 |
| Alexandr Sojka | Yes | - | 7.7% | 13.00 | 5 |
| David Doudera | Yes | - | 7.7% | 13.00 | 3 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Adam Hlozek | Over | 0.5 | 53.5% | 1.87 | 2 |
| Brian Gutierrez | Over | 0.5 | 48.8% | 2.05 | 2 |
| Alvaro Fidalgo | Over | 0.5 | 28.6% | 3.50 | 2 |
| Alexandr Sojka | Over | 0.5 | 21.7% | 4.60 | 2 |
| Adam Hlozek | Over | 1.5 | 18.5% | 5.40 | 2 |
| Brian Gutierrez | Over | 1.5 | 13.3% | 7.50 | 1 |
| Adam Hlozek | Over | 2.5 | 5.3% | 19.00 | 1 |
| Alvaro Fidalgo | Over | 1.5 | 5.3% | 19.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Cesar Saul Huerta Valera | Over | 0.5 | 26.3% | 3.80 | 1 |
| Brian Gutierrez | Over | 0.5 | 18.5% | 5.40 | 1 |
| Alvaro Fidalgo | Over | 0.5 | 16.9% | 5.90 | 1 |
| Adam Hlozek | Over | 0.5 | 15.4% | 6.50 | 1 |
| Alexandr Sojka | Over | 0.5 | 12.5% | 8.00 | 1 |
| David Jurasek | Over | 0.5 | 11.8% | 8.50 | 1 |
| Edson Alvarez | Over | 0.5 | 11.1% | 9.00 | 1 |
| Cesar Montes | Over | 0.5 | 8.3% | 12.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Jose Raul Rangel Aguilar | Over | 0.5 | 95.2% | 1.05 | 1 |
| Matej Kovar | Over | 1.5 | 84.0% | 1.19 | 1 |
| Jose Raul Rangel Aguilar | Over | 1.5 | 77.5% | 1.29 | 1 |
| Matej Kovar | Over | 2.5 | 62.9% | 1.59 | 1 |
| Jose Raul Rangel Aguilar | Over | 2.5 | 53.5% | 1.87 | 1 |
| Matej Kovar | Over | 3.5 | 41.7% | 2.40 | 1 |
| Jose Raul Rangel Aguilar | Over | 3.5 | 31.7% | 3.15 | 1 |
| Jose Raul Rangel Aguilar | Over | 4.5 | 16.7% | 6.00 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alexandr Sojka | Over | 0.5 | 87.7% | 1.14 | 2 |
| Alvaro Fidalgo | Over | 0.5 | 82.6% | 1.21 | 2 |
| Adam Hlozek | Over | 0.5 | 61.7% | 1.62 | 2 |
| Alexandr Sojka | Over | 1.5 | 57.5% | 1.74 | 2 |
| Alvaro Fidalgo | Over | 1.5 | 47.6% | 2.10 | 2 |
| Alexandr Sojka | Over | 2.5 | 31.2% | 3.20 | 2 |
| Adam Hlozek | Over | 1.5 | 26.3% | 3.80 | 1 |
| Adam Hlozek | Over | 2.5 | 8.3% | 12.00 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Cesar Saul Huerta Valera | Yes | - | 25.0% | 4.00 | 2 |
| Cesar Montes | Yes | - | 18.2% | 5.50 | 2 |
| Armando Gonzalez Alba | Yes | - | 16.7% | 6.00 | 2 |
| Alexandr Sojka | Yes | - | 15.4% | 6.50 | 2 |
| Brian Gutierrez | Yes | - | 12.5% | 8.00 | 2 |
| Alvaro Fidalgo | Yes | - | 10.5% | 9.50 | 2 |
| Adam Hlozek | Yes | - | 9.1% | 11.00 | 2 |
| Carlos Acevedo | Yes | - | 8.3% | 12.00 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Cesar Saul Huerta Valera | Yes | - | 2.0% | 51.00 | 2 |
| Cesar Montes | Yes | - | 1.5% | 66.00 | 2 |
| Armando Gonzalez Alba | Yes | - | 1.4% | 71.00 | 2 |
| Alexandr Sojka | Yes | - | 1.3% | 76.00 | 2 |
| Brian Gutierrez | Yes | - | 1.1% | 91.00 | 2 |
| Alvaro Fidalgo | Yes | - | 1.0% | 101.00 | 2 |
| Carlos Acevedo | Yes | - | 1.0% | 101.00 | 2 |
| Adam Hlozek | Yes | - | 0.8% | 121.00 | 2 |

### Ecuador vs Germany

- Event: `0ec28b84ec399bd4dffbe8d1bc72b3c4`
- API teams: Germany at Ecuador
- Commence time: 2026-06-25T20:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 24.8% (3.95, 9 books) | 23.4% (4.25, 9 books) | 51.8% (1.87, 9 books) |
| Total goals 2.5 | 55.1% (1.74, 6 books 2.5) | - | 44.9% (2.20, 6 books 2.5) |
| Both teams score | 56.1% (1.69, 5 books) | - | 43.9% (2.18, 5 books) |
| Clean-sheet proxy | 19.0% (5.20, 4 books 0.5) | BTTS No: 43.9% (2.18, 5 books) | 32.6% (3.00, 2 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Anthony Valencia | Yes | - | 16.7% | 6.00 | 3 |
| Alan Steve Minda Garcia | Yes | - | 14.8% | 6.75 | 5 |
| Aleksandar Pavlovic | Yes | - | 9.1% | 11.00 | 5 |
| Angelo Preciado | Yes | - | 9.1% | 11.00 | 4 |
| David Raum | Yes | - | 7.1% | 14.00 | 5 |
| Alan Steven Franco Palma | Yes | - | 6.2% | 16.00 | 5 |
| Angelo Stiller | Yes | - | 6.2% | 16.00 | 5 |
| Antonio Rudiger | Yes | - | 5.3% | 19.00 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alan Steve Minda Garcia | Over | 0.5 | 32.3% | 3.10 | 2 |
| Aleksandar Pavlovic | Over | 0.5 | 23.8% | 4.20 | 2 |
| Angelo Preciado | Over | 0.5 | 22.2% | 4.50 | 1 |
| Angelo Stiller | Over | 0.5 | 22.2% | 4.50 | 2 |
| Alan Steven Franco Palma | Over | 0.5 | 16.7% | 6.00 | 2 |
| Alan Steve Minda Garcia | Over | 1.5 | 13.3% | 7.50 | 1 |
| Alan Steven Franco Palma | Over | 1.5 | 4.8% | 21.00 | 1 |
| Aleksandar Pavlovic | Over | 1.5 | 4.3% | 23.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| David Raum | Over | 0.5 | 27.8% | 3.60 | 1 |
| Deniz Undav | Over | 0.5 | 26.3% | 3.80 | 1 |
| Angelo Stiller | Over | 0.5 | 24.4% | 4.10 | 1 |
| Alan Steve Minda Garcia | Over | 0.5 | 16.7% | 6.00 | 1 |
| Alan Steven Franco Palma | Over | 0.5 | 14.3% | 7.00 | 1 |
| Aleksandar Pavlovic | Over | 0.5 | 14.3% | 7.00 | 1 |
| Enner Valencia | Over | 0.5 | 10.5% | 9.50 | 1 |
| Antonio Rudiger | Over | 0.5 | 7.7% | 13.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alexander Nubel | Over | 0.5 | 94.3% | 1.06 | 1 |
| Gonzalo Roberto Valle Bustamante | Over | 1.5 | 89.3% | 1.12 | 1 |
| Alexander Nubel | Over | 1.5 | 75.8% | 1.32 | 1 |
| Gonzalo Roberto Valle Bustamante | Over | 2.5 | 70.9% | 1.41 | 1 |
| Alexander Nubel | Over | 2.5 | 51.3% | 1.95 | 1 |
| Gonzalo Roberto Valle Bustamante | Over | 3.5 | 48.8% | 2.05 | 1 |
| Alexander Nubel | Over | 3.5 | 29.0% | 3.45 | 1 |
| Alexander Nubel | Over | 4.5 | 14.3% | 7.00 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alan Steven Franco Palma | Over | 0.5 | 92.6% | 1.08 | 1 |
| Aleksandar Pavlovic | Over | 0.5 | 92.6% | 1.08 | 1 |
| Alan Steve Minda Garcia | Over | 0.5 | 70.4% | 1.42 | 1 |
| Aleksandar Pavlovic | Over | 1.5 | 70.4% | 1.42 | 1 |
| Alan Steven Franco Palma | Over | 1.5 | 69.9% | 1.43 | 1 |
| Alan Steven Franco Palma | Over | 2.5 | 44.4% | 2.25 | 1 |
| Alan Steve Minda Garcia | Over | 1.5 | 34.5% | 2.90 | 1 |
| Alan Steve Minda Garcia | Over | 2.5 | 13.3% | 7.50 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Angelo Preciado | Yes | - | 25.6% | 3.90 | 2 |
| Alan Steven Franco Palma | Yes | - | 22.2% | 4.50 | 2 |
| Aleksandar Pavlovic | Yes | - | 21.7% | 4.60 | 2 |
| Antonio Rudiger | Yes | - | 17.4% | 5.75 | 2 |
| Anthony Valencia | Yes | - | 16.7% | 6.00 | 2 |
| Angelo Stiller | Yes | - | 15.4% | 6.50 | 2 |
| Alan Steve Minda Garcia | Yes | - | 11.1% | 9.00 | 2 |
| Alexander Nubel | Yes | - | 7.7% | 13.00 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Angelo Preciado | Yes | - | 2.2% | 46.00 | 2 |
| Alan Steven Franco Palma | Yes | - | 1.8% | 56.00 | 2 |
| Aleksandar Pavlovic | Yes | - | 1.8% | 56.00 | 2 |
| Antonio Rudiger | Yes | - | 1.5% | 66.00 | 2 |
| Anthony Valencia | Yes | - | 1.4% | 71.00 | 2 |
| Angelo Stiller | Yes | - | 1.2% | 81.00 | 2 |
| Alan Steve Minda Garcia | Yes | - | 1.0% | 101.00 | 2 |
| Alexander Nubel | Yes | - | 1.0% | 101.00 | 2 |

### Curacao vs Ivory Coast

- Event: `a5a0b544a984ab16e564264f3e859b43`
- API teams: Ivory Coast at Curaçao
- Commence time: 2026-06-25T20:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 5.5% (20.00, 9 books) | 11.7% (8.50, 9 books) | 82.8% (1.17, 9 books) |
| Total goals 2.5 | - | - | - |
| Both teams score | 37.5% (2.56, 5 books) | - | 62.5% (1.53, 5 books) |
| Clean-sheet proxy | 8.8% (11.60, 3 books 0.5) | BTTS No: 62.5% (1.53, 5 books) | 59.4% (1.61, 2 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ange-Yoan Bonny | Yes | - | 45.5% | 2.20 | 5 |
| Amad Diallo | Yes | - | 40.8% | 2.45 | 5 |
| Bazoumana Toure | Yes | - | 30.3% | 3.30 | 4 |
| Christ Ravynel Inao Oulai | Yes | - | 20.0% | 5.00 | 5 |
| Christopher Operi | Yes | - | 17.4% | 5.75 | 3 |
| Brandley Kuwas | Yes | - | 11.8% | 8.50 | 3 |
| Arjany Martha | Yes | - | 5.3% | 19.00 | 3 |
| Armando Obispo | Yes | - | 2.4% | 41.00 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Amad Diallo | Over | 0.5 | 77.5% | 1.29 | 2 |
| Ange-Yoan Bonny | Over | 0.5 | 77.5% | 1.29 | 2 |
| Amad Diallo | Over | 1.5 | 44.4% | 2.25 | 2 |
| Ange-Yoan Bonny | Over | 1.5 | 43.5% | 2.30 | 2 |
| Amad Diallo | Over | 2.5 | 23.3% | 4.30 | 2 |
| Ange-Yoan Bonny | Over | 2.5 | 21.3% | 4.70 | 2 |
| Amad Diallo | Over | 3.5 | 11.1% | 9.00 | 1 |
| Ange-Yoan Bonny | Over | 3.5 | 8.3% | 12.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Amad Diallo | Over | 0.5 | 35.7% | 2.80 | 1 |
| Franck Kessie | Over | 0.5 | 32.3% | 3.10 | 1 |
| Ange-Yoan Bonny | Over | 0.5 | 30.3% | 3.30 | 1 |
| Evann Guessand | Over | 0.5 | 25.0% | 4.00 | 1 |
| Christ Ravynel Inao Oulai | Over | 0.5 | 22.7% | 4.40 | 1 |
| Emmanuel Agbadou | Over | 0.5 | 13.3% | 7.50 | 1 |
| Deveron Fonville | Over | 0.5 | 7.1% | 14.00 | 1 |
| Armando Obispo | Over | 0.5 | 3.2% | 31.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Eloy Room | Over | 1.5 | 97.1% | 1.03 | 1 |
| Eloy Room | Over | 2.5 | 87.7% | 1.14 | 1 |
| Alban Lafont | Over | 0.5 | 87.0% | 1.15 | 1 |
| Eloy Room | Over | 3.5 | 72.5% | 1.38 | 1 |
| Alban Lafont | Over | 1.5 | 58.5% | 1.71 | 1 |
| Eloy Room | Over | 4.5 | 54.6% | 1.83 | 1 |
| Alban Lafont | Over | 2.5 | 30.8% | 3.25 | 1 |
| Alban Lafont | Over | 3.5 | 14.3% | 7.00 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Amad Diallo | Over | 0.5 | 88.5% | 1.13 | 1 |
| Arjany Martha | Over | 0.5 | 88.5% | 1.13 | 1 |
| Ange-Yoan Bonny | Over | 0.5 | 64.1% | 1.56 | 1 |
| Amad Diallo | Over | 1.5 | 62.1% | 1.61 | 1 |
| Arjany Martha | Over | 1.5 | 61.7% | 1.62 | 1 |
| Amad Diallo | Over | 2.5 | 35.1% | 2.85 | 1 |
| Ange-Yoan Bonny | Over | 1.5 | 27.4% | 3.65 | 1 |
| Ange-Yoan Bonny | Over | 2.5 | 9.1% | 11.00 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Christ Ravynel Inao Oulai | Yes | - | 26.0% | 3.85 | 2 |
| Arjany Martha | Yes | - | 22.2% | 4.50 | 2 |
| Armando Obispo | Yes | - | 18.2% | 5.50 | 2 |
| Brandley Kuwas | Yes | - | 11.1% | 9.00 | 2 |
| Ange-Yoan Bonny | Yes | - | 10.5% | 9.50 | 2 |
| Bazoumana Toure | Yes | - | 10.5% | 9.50 | 2 |
| Amad Diallo | Yes | - | 9.1% | 11.00 | 2 |
| Alban Lafont | Yes | - | 7.1% | 14.00 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Christ Ravynel Inao Oulai | Yes | - | 2.2% | 46.00 | 1 |
| Arjany Martha | Yes | - | 1.8% | 56.00 | 1 |
| Armando Obispo | Yes | - | 1.5% | 66.00 | 1 |
| Alban Lafont | Yes | - | 1.1% | 91.00 | 1 |
| Ange-Yoan Bonny | Yes | - | 1.0% | 101.00 | 1 |
| Bazoumana Toure | Yes | - | 1.0% | 101.00 | 1 |
| Brandley Kuwas | Yes | - | 1.0% | 101.00 | 1 |
| Amad Diallo | Yes | - | 0.9% | 111.00 | 1 |

### Tunisia vs Netherlands

- Event: `f3c4657daa143a0c5bd62cb370d01ce4`
- API teams: Netherlands at Tunisia
- Commence time: 2026-06-25T23:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 4.1% (26.00, 9 books) | 9.7% (10.50, 9 books) | 86.2% (1.12, 9 books) |
| Total goals 2.5 | - | - | - |
| Both teams score | 36.1% (2.75, 5 books) | - | 63.9% (1.56, 5 books) |
| Clean-sheet proxy | 7.3% (14.00, 3 books 0.5) | BTTS No: 63.9% (1.56, 5 books) | 62.5% (1.54, 2 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Brian Brobbey | Yes | - | 51.3% | 1.95 | 4 |
| Cody Gakpo | Yes | - | 51.3% | 1.95 | 5 |
| Donyell Malen | Yes | - | 44.4% | 2.25 | 5 |
| Crysencio Summerville | Yes | - | 37.7% | 2.65 | 5 |
| Denzel Dumfries | Yes | - | 18.2% | 5.50 | 5 |
| Anis Slimane | Yes | - | 10.0% | 10.00 | 4 |
| Ali Abdi | Yes | - | 5.6% | 18.00 | 5 |
| Adam Arous | Yes | - | 1.4% | 71.00 | 2 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Brian Brobbey | Over | 0.5 | 83.3% | 1.20 | 1 |
| Cody Gakpo | Over | 0.5 | 83.3% | 1.20 | 2 |
| Cody Gakpo | Over | 1.5 | 52.4% | 1.91 | 2 |
| Brian Brobbey | Over | 1.5 | 52.1% | 1.92 | 1 |
| Anis Slimane | Over | 0.5 | 29.4% | 3.40 | 1 |
| Brian Brobbey | Over | 2.5 | 29.4% | 3.40 | 1 |
| Ali Abdi | Over | 0.5 | 14.8% | 6.75 | 2 |
| Brian Brobbey | Over | 3.5 | 14.3% | 7.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Cody Gakpo | Over | 0.5 | 42.6% | 2.35 | 1 |
| Crysencio Summerville | Over | 0.5 | 37.0% | 2.70 | 1 |
| Denzel Dumfries | Over | 0.5 | 35.1% | 2.85 | 1 |
| Donyell Malen | Over | 0.5 | 27.8% | 3.60 | 1 |
| Ali Abdi | Over | 0.5 | 8.3% | 12.00 | 1 |
| Elias Saad | Over | 0.5 | 6.2% | 16.00 | 1 |
| Ellyes Skhiri | Over | 0.5 | 3.6% | 28.00 | 1 |
| Dylan Bronn | Over | 0.5 | 3.2% | 31.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Aymen Dahmen | Over | 2.5 | 90.1% | 1.11 | 1 |
| Abdelmouhib Chamakh | Over | 2.5 | 89.3% | 1.12 | 1 |
| Bart Verbruggen | Over | 0.5 | 83.3% | 1.20 | 1 |
| Aymen Dahmen | Over | 3.5 | 76.3% | 1.31 | 1 |
| Abdelmouhib Chamakh | Over | 3.5 | 74.6% | 1.34 | 1 |
| Aymen Dahmen | Over | 4.5 | 59.2% | 1.69 | 1 |
| Abdelmouhib Chamakh | Over | 4.5 | 57.5% | 1.74 | 1 |
| Bart Verbruggen | Over | 1.5 | 52.4% | 1.91 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ali Abdi | Over | 0.5 | 94.3% | 1.06 | 1 |
| Adam Arous | Over | 0.5 | 92.6% | 1.08 | 1 |
| Anis Slimane | Over | 0.5 | 90.1% | 1.11 | 1 |
| Ali Abdi | Over | 1.5 | 75.2% | 1.33 | 1 |
| Adam Arous | Over | 1.5 | 69.9% | 1.43 | 1 |
| Anis Slimane | Over | 1.5 | 65.4% | 1.53 | 1 |
| Ali Abdi | Over | 2.5 | 50.0% | 2.00 | 1 |
| Adam Arous | Over | 2.5 | 44.4% | 2.25 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Anis Slimane | Yes | - | 18.2% | 5.50 | 2 |
| Abdelmouhib Chamakh | Yes | - | 16.7% | 6.00 | 2 |
| Ali Abdi | Yes | - | 16.7% | 6.00 | 2 |
| Adam Arous | Yes | - | 11.1% | 9.00 | 2 |
| Brian Brobbey | Yes | - | 11.1% | 9.00 | 2 |
| Aymen Dahmen | Yes | - | 9.1% | 11.00 | 2 |
| Cody Gakpo | Yes | - | 6.7% | 15.00 | 2 |
| Bart Verbruggen | Yes | - | 5.9% | 17.00 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Abdelmouhib Chamakh | Yes | - | 2.2% | 46.00 | 1 |
| Anis Slimane | Yes | - | 1.5% | 66.00 | 1 |
| Ali Abdi | Yes | - | 1.4% | 71.00 | 1 |
| Aymen Dahmen | Yes | - | 1.3% | 76.00 | 1 |
| Brian Brobbey | Yes | - | 1.1% | 91.00 | 1 |
| Adam Arous | Yes | - | 1.0% | 101.00 | 1 |
| Bart Verbruggen | Yes | - | 1.0% | 101.00 | 1 |
| Cody Gakpo | Yes | - | 0.7% | 151.00 | 1 |

### Japan vs Sweden

- Event: `0ed0233bddc4eafc8507f86a9c17b998`
- API teams: Sweden at Japan
- Commence time: 2026-06-25T23:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 51.0% (1.89, 9 books) | 27.1% (3.60, 9 books) | 21.9% (4.50, 9 books) |
| Total goals 2.5 | 54.8% (1.78, 7 books 2.5) | - | 45.2% (2.16, 7 books 2.5) |
| Both teams score | 58.5% (1.65, 5 books) | - | 41.5% (2.36, 5 books) |
| Clean-sheet proxy | 33.3% (2.80, 1 books 0.5) | BTTS No: 41.5% (2.36, 5 books) | 17.5% (6.20, 5 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ayase Ueda | Yes | - | 38.5% | 2.60 | 5 |
| Alexander Isak | Yes | - | 30.3% | 3.30 | 5 |
| Anthony Elanga | Yes | - | 16.7% | 6.00 | 5 |
| Benjamin Nygren | Yes | - | 14.3% | 7.00 | 4 |
| Ao Tanaka | Yes | - | 13.3% | 7.50 | 5 |
| Besfort Zeneli | Yes | - | 9.1% | 11.00 | 3 |
| Alexander Bernhardsson | Yes | - | 6.7% | 15.00 | 4 |
| Ayumu Seko | Yes | - | 4.3% | 23.00 | 4 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alexander Isak | Over | 0.5 | 64.1% | 1.56 | 2 |
| Anthony Elanga | Over | 0.5 | 48.1% | 2.08 | 2 |
| Alexander Bernhardsson | Over | 0.5 | 32.3% | 3.10 | 2 |
| Alexander Isak | Over | 1.5 | 29.4% | 3.40 | 2 |
| Anthony Elanga | Over | 1.5 | 13.3% | 7.50 | 2 |
| Alexander Isak | Over | 2.5 | 9.5% | 10.50 | 2 |
| Alexander Bernhardsson | Over | 1.5 | 5.9% | 17.00 | 1 |
| Anthony Elanga | Over | 2.5 | 3.2% | 31.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Daichi Kamada | Over | 0.5 | 22.7% | 4.40 | 1 |
| Ayase Ueda | Over | 0.5 | 21.7% | 4.60 | 1 |
| Benjamin Nygren | Over | 0.5 | 18.9% | 5.30 | 1 |
| Alexander Isak | Over | 0.5 | 18.5% | 5.40 | 1 |
| Alexander Bernhardsson | Over | 0.5 | 17.9% | 5.60 | 1 |
| Anthony Elanga | Over | 0.5 | 16.7% | 6.00 | 1 |
| Ao Tanaka | Over | 0.5 | 14.3% | 7.00 | 1 |
| Carl Starfelt | Over | 0.5 | 6.2% | 16.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Keisuke Goto | Over | 0.5 | 96.2% | 1.04 | 1 |
| Jacob Widell Zetterstrom | Over | 1.5 | 87.0% | 1.15 | 1 |
| Keisuke Goto | Over | 1.5 | 80.0% | 1.25 | 1 |
| Jacob Widell Zetterstrom | Over | 2.5 | 68.0% | 1.47 | 1 |
| Keisuke Goto | Over | 2.5 | 54.6% | 1.83 | 1 |
| Jacob Widell Zetterstrom | Over | 3.5 | 47.6% | 2.10 | 1 |
| Keisuke Goto | Over | 3.5 | 31.2% | 3.20 | 1 |
| Jacob Widell Zetterstrom | Over | 4.5 | 29.0% | 3.45 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alexander Bernhardsson | Over | 0.5 | 84.7% | 1.18 | 1 |
| Anthony Elanga | Over | 0.5 | 73.5% | 1.36 | 1 |
| Alexander Isak | Over | 0.5 | 62.9% | 1.59 | 1 |
| Alexander Bernhardsson | Over | 1.5 | 54.6% | 1.83 | 1 |
| Anthony Elanga | Over | 1.5 | 38.5% | 2.60 | 1 |
| Alexander Bernhardsson | Over | 2.5 | 27.4% | 3.65 | 1 |
| Alexander Isak | Over | 1.5 | 26.3% | 3.80 | 1 |
| Alexander Isak | Over | 2.5 | 8.3% | 12.00 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ayumu Seko | Yes | - | 21.7% | 4.60 | 2 |
| Alexander Bernhardsson | Yes | - | 20.0% | 5.00 | 2 |
| Ao Tanaka | Yes | - | 17.4% | 5.75 | 2 |
| Benjamin Nygren | Yes | - | 17.4% | 5.75 | 2 |
| Alexander Isak | Yes | - | 14.3% | 7.00 | 2 |
| Besfort Zeneli | Yes | - | 14.3% | 7.00 | 2 |
| Anthony Elanga | Yes | - | 9.5% | 10.50 | 2 |
| Ayase Ueda | Yes | - | 9.1% | 11.00 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ayumu Seko | Yes | - | 1.8% | 56.00 | 2 |
| Alexander Bernhardsson | Yes | - | 1.6% | 61.00 | 2 |
| Ao Tanaka | Yes | - | 1.5% | 67.00 | 2 |
| Benjamin Nygren | Yes | - | 1.4% | 71.00 | 2 |
| Alexander Isak | Yes | - | 1.2% | 81.00 | 2 |
| Besfort Zeneli | Yes | - | 1.2% | 81.00 | 2 |
| Anthony Elanga | Yes | - | 0.9% | 111.00 | 2 |
| Ayase Ueda | Yes | - | 0.9% | 111.00 | 2 |

### Paraguay vs Australia

- Event: `22f6ac06dfcc88a847920f62633e6459`
- API teams: Australia at Paraguay
- Commence time: 2026-06-26T02:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 33.3% (2.93, 9 books) | 42.7% (2.26, 9 books) | 24.1% (4.20, 9 books) |
| Total goals 2.5 | 29.8% (3.20, 1 books 2.5) | - | 70.2% (1.36, 1 books 2.5) |
| Both teams score | 42.7% (2.30, 5 books) | - | 57.3% (1.69, 5 books) |
| Clean-sheet proxy | 41.2% (2.28, 2 books 0.5) | BTTS No: 57.3% (1.69, 5 books) | 36.4% (2.62, 2 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alex Adrian Arce Barrios | Yes | - | 22.7% | 4.40 | 5 |
| Antonio Sanabria | Yes | - | 21.3% | 4.70 | 5 |
| Alejandro Romero Gamarra | Yes | - | 14.3% | 7.00 | 4 |
| Awer Mabil | Yes | - | 12.5% | 8.00 | 4 |
| Ajdin Hrustic | Yes | - | 11.1% | 9.00 | 5 |
| Aiden O'Neill | Yes | - | 5.6% | 18.00 | 5 |
| Alexandro Maidana | Yes | - | 5.0% | 20.00 | 5 |
| Alessandro Circati | Yes | - | 3.2% | 31.00 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alex Adrian Arce Barrios | Over | 0.5 | 51.5% | 1.94 | 2 |
| Alejandro Romero Gamarra | Over | 0.5 | 48.8% | 2.05 | 1 |
| Ajdin Hrustic | Over | 0.5 | 29.0% | 3.45 | 2 |
| Aiden O'Neill | Over | 0.5 | 18.2% | 5.50 | 2 |
| Alessandro Circati | Over | 0.5 | 14.8% | 6.75 | 2 |
| Alejandro Romero Gamarra | Over | 1.5 | 13.3% | 7.50 | 1 |
| Ajdin Hrustic | Over | 1.5 | 9.1% | 11.00 | 1 |
| Alejandro Romero Gamarra | Over | 2.5 | 3.2% | 31.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ajdin Hrustic | Over | 0.5 | 16.7% | 6.00 | 1 |
| Alejandro Romero Gamarra | Over | 0.5 | 15.4% | 6.50 | 1 |
| Awer Mabil | Over | 0.5 | 13.3% | 7.50 | 1 |
| Antonio Sanabria | Over | 0.5 | 11.1% | 9.00 | 1 |
| Alex Adrian Arce Barrios | Over | 0.5 | 10.0% | 10.00 | 1 |
| Aiden O'Neill | Over | 0.5 | 9.1% | 11.00 | 1 |
| Alexandro Maidana | Over | 0.5 | 8.3% | 12.00 | 1 |
| Alessandro Circati | Over | 0.5 | 5.3% | 19.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Mathew Ryan | Over | 0.5 | 97.1% | 1.03 | 1 |
| Gaston Olveira | Over | 0.5 | 93.5% | 1.07 | 1 |
| Mathew Ryan | Over | 1.5 | 82.0% | 1.22 | 1 |
| Gaston Olveira | Over | 1.5 | 73.5% | 1.36 | 1 |
| Mathew Ryan | Over | 2.5 | 58.5% | 1.71 | 1 |
| Gaston Olveira | Over | 2.5 | 48.8% | 2.05 | 1 |
| Gaston Olveira | Over | 3.5 | 28.6% | 3.50 | 1 |
| Gaston Olveira | Over | 4.5 | 14.3% | 7.00 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Aiden O'Neill | Over | 0.5 | 96.2% | 1.04 | 1 |
| Aiden O'Neill | Over | 1.5 | 80.6% | 1.24 | 1 |
| Alejandro Romero Gamarra | Over | 0.5 | 80.6% | 1.24 | 1 |
| Ajdin Hrustic | Over | 0.5 | 77.5% | 1.29 | 1 |
| Aiden O'Neill | Over | 2.5 | 58.5% | 1.71 | 1 |
| Alejandro Romero Gamarra | Over | 1.5 | 47.6% | 2.10 | 1 |
| Ajdin Hrustic | Over | 1.5 | 43.5% | 2.30 | 1 |
| Ajdin Hrustic | Over | 2.5 | 19.0% | 5.25 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Aiden O'Neill | Yes | - | 23.8% | 4.20 | 2 |
| Alessandro Circati | Yes | - | 18.2% | 5.50 | 2 |
| Ajdin Hrustic | Yes | - | 17.4% | 5.75 | 2 |
| Alexandro Maidana | Yes | - | 17.4% | 5.75 | 2 |
| Alex Adrian Arce Barrios | Yes | - | 15.4% | 6.50 | 2 |
| Awer Mabil | Yes | - | 14.3% | 7.00 | 2 |
| Alejandro Romero Gamarra | Yes | - | 13.3% | 7.50 | 2 |
| Antonio Sanabria | Yes | - | 11.8% | 8.50 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Aiden O'Neill | Yes | - | 2.0% | 51.00 | 1 |
| Alessandro Circati | Yes | - | 1.5% | 66.00 | 1 |
| Ajdin Hrustic | Yes | - | 1.4% | 71.00 | 1 |
| Alexandro Maidana | Yes | - | 1.4% | 71.00 | 1 |
| Alex Adrian Arce Barrios | Yes | - | 1.3% | 76.00 | 1 |
| Alejandro Romero Gamarra | Yes | - | 1.2% | 81.00 | 1 |
| Awer Mabil | Yes | - | 1.2% | 81.00 | 1 |
| Antonio Sanabria | Yes | - | 1.1% | 91.00 | 1 |

### Turkey vs USA

- Event: `f41aeac9a8343a84b4950f15ea25fba2`
- API teams: USA at Turkey
- Commence time: 2026-06-26T02:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 26.6% (3.70, 9 books) | 23.4% (4.30, 9 books) | 50.1% (1.95, 9 books) |
| Total goals 2.5 | 55.3% (1.74, 6 books 2.5) | - | 44.7% (2.19, 6 books 2.5) |
| Both teams score | 57.1% (1.67, 5 books) | - | 42.9% (2.24, 5 books) |
| Clean-sheet proxy | 19.7% (5.00, 4 books 0.5) | BTTS No: 42.9% (2.24, 5 books) | 31.6% (3.05, 5 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alejandro Zendejas | Yes | - | 26.3% | 3.80 | 2 |
| Brendan Aaronson | Yes | - | 24.4% | 4.10 | 4 |
| Arda Guler | Yes | - | 22.2% | 4.50 | 5 |
| Baris Alper Yilmaz | Yes | - | 16.7% | 6.00 | 5 |
| Antonee Robinson | Yes | - | 8.3% | 12.00 | 5 |
| Alex Freeman | Yes | - | 7.1% | 14.00 | 5 |
| Abdulkerim Bardakci | Yes | - | 5.3% | 19.00 | 5 |
| Auston Trusty | Yes | - | 5.3% | 19.00 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Arda Guler | Over | 0.5 | 53.2% | 1.88 | 2 |
| Alex Freeman | Over | 0.5 | 22.2% | 4.50 | 2 |
| Arda Guler | Over | 1.5 | 21.3% | 4.70 | 2 |
| Antonee Robinson | Over | 0.5 | 18.2% | 5.50 | 2 |
| Abdulkerim Bardakci | Over | 0.5 | 16.7% | 6.00 | 2 |
| Arda Guler | Over | 2.5 | 6.2% | 16.00 | 1 |
| Antonee Robinson | Over | 1.5 | 3.8% | 26.00 | 1 |
| Alex Freeman | Over | 1.5 | 3.2% | 31.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Brendan Aaronson | Over | 0.5 | 27.8% | 3.60 | 1 |
| Arda Guler | Over | 0.5 | 21.3% | 4.70 | 1 |
| Alex Freeman | Over | 0.5 | 18.5% | 5.40 | 1 |
| Antonee Robinson | Over | 0.5 | 16.7% | 6.00 | 1 |
| Baris Alper Yilmaz | Over | 0.5 | 16.7% | 6.00 | 1 |
| Auston Trusty | Over | 0.5 | 9.1% | 11.00 | 1 |
| Chris Richards | Over | 0.5 | 9.1% | 11.00 | 1 |
| Abdulkerim Bardakci | Over | 0.5 | 5.6% | 18.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Chris Brady | Over | 0.5 | 97.1% | 1.03 | 1 |
| Altay Bayindir | Over | 1.5 | 87.7% | 1.14 | 1 |
| Chris Brady | Over | 1.5 | 84.0% | 1.19 | 1 |
| Altay Bayindir | Over | 2.5 | 69.9% | 1.43 | 1 |
| Chris Brady | Over | 2.5 | 59.2% | 1.69 | 1 |
| Altay Bayindir | Over | 3.5 | 48.8% | 2.05 | 1 |
| Chris Brady | Over | 3.5 | 37.7% | 2.65 | 1 |
| Altay Bayindir | Over | 4.5 | 29.9% | 3.35 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alex Freeman | Over | 0.5 | 91.7% | 1.09 | 1 |
| Alejandro Zendejas | Over | 0.5 | 80.6% | 1.24 | 1 |
| Abdulkerim Bardakci | Over | 0.5 | 79.4% | 1.26 | 1 |
| Alex Freeman | Over | 1.5 | 69.4% | 1.44 | 1 |
| Alejandro Zendejas | Over | 1.5 | 48.8% | 2.05 | 1 |
| Abdulkerim Bardakci | Over | 1.5 | 45.5% | 2.20 | 1 |
| Alejandro Zendejas | Over | 2.5 | 22.7% | 4.40 | 1 |
| Abdulkerim Bardakci | Over | 2.5 | 20.4% | 4.90 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Baris Alper Yilmaz | Yes | - | 22.7% | 4.40 | 2 |
| Abdulkerim Bardakci | Yes | - | 20.8% | 4.80 | 2 |
| Alejandro Zendejas | Yes | - | 14.3% | 7.00 | 2 |
| Alex Freeman | Yes | - | 14.3% | 7.00 | 2 |
| Antonee Robinson | Yes | - | 14.3% | 7.00 | 2 |
| Auston Trusty | Yes | - | 13.3% | 7.50 | 2 |
| Arda Guler | Yes | - | 10.5% | 9.50 | 2 |
| Altay Bayindir | Yes | - | 10.0% | 10.00 | 2 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Abdulkerim Bardakci | Yes | - | 1.8% | 56.00 | 2 |
| Baris Alper Yilmaz | Yes | - | 1.8% | 56.00 | 2 |
| Altay Bayindir | Yes | - | 1.4% | 71.00 | 1 |
| Alejandro Zendejas | Yes | - | 1.2% | 81.00 | 1 |
| Alex Freeman | Yes | - | 1.2% | 81.00 | 2 |
| Antonee Robinson | Yes | - | 1.2% | 81.00 | 2 |
| Auston Trusty | Yes | - | 1.2% | 81.00 | 2 |
| Arda Guler | Yes | - | 1.0% | 101.00 | 2 |

### Norway vs France

- Event: `b86b4d60f773e9e3c46c00e9a6496e79`
- API teams: France at Norway
- Commence time: 2026-06-26T19:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 20.6% (4.70, 9 books) | 22.1% (4.50, 9 books) | 57.2% (1.69, 9 books) |
| Total goals 2.5 | 65.6% (1.71, 5 books 2.5) | - | 43.0% (2.28, 4 books 2.5) |
| Both teams score | 55.9% (1.71, 5 books) | - | 44.1% (2.16, 5 books) |
| Clean-sheet proxy | 16.1% (6.20, 4 books 0.5) | BTTS No: 44.1% (2.16, 5 books) | 35.8% (2.64, 2 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Bradley Barcola | Yes | - | 27.8% | 3.60 | 5 |
| Alexander Sorloth | Yes | - | 20.4% | 4.90 | 5 |
| Adrien Rabiot | Yes | - | 15.4% | 6.50 | 5 |
| Andreas Schjelderup | Yes | - | 12.5% | 8.00 | 5 |
| Antonio Nusa | Yes | - | 12.5% | 8.00 | 5 |
| Aurelien Tchouameni | Yes | - | 8.3% | 12.00 | 5 |
| Dayot Upamecano | Yes | - | 5.9% | 17.00 | 5 |
| David Moller Wolfe | Yes | - | 3.4% | 29.00 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alexander Sorloth | Over | 0.5 | 52.1% | 1.92 | 2 |
| Antonio Nusa | Over | 0.5 | 47.2% | 2.12 | 2 |
| Andreas Schjelderup | Over | 0.5 | 37.7% | 2.65 | 2 |
| Adrien Rabiot | Over | 0.5 | 32.3% | 3.10 | 2 |
| Alexander Sorloth | Over | 1.5 | 20.4% | 4.90 | 2 |
| Andreas Schjelderup | Over | 1.5 | 13.3% | 7.50 | 1 |
| Adrien Rabiot | Over | 1.5 | 12.5% | 8.00 | 1 |
| Alexander Sorloth | Over | 2.5 | 5.9% | 17.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Bradley Barcola | Over | 0.5 | 29.4% | 3.40 | 1 |
| Andreas Schjelderup | Over | 0.5 | 17.5% | 5.70 | 1 |
| Antonio Nusa | Over | 0.5 | 16.7% | 6.00 | 1 |
| Adrien Rabiot | Over | 0.5 | 15.4% | 6.50 | 1 |
| Alexander Sorloth | Over | 0.5 | 15.4% | 6.50 | 1 |
| Aurelien Tchouameni | Over | 0.5 | 15.4% | 6.50 | 1 |
| David Moller Wolfe | Over | 0.5 | 9.5% | 10.50 | 1 |
| Dayot Upamecano | Over | 0.5 | 8.3% | 12.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Brice Samba | Over | 0.5 | 94.3% | 1.06 | 1 |
| Egil Selvik | Over | 1.5 | 91.7% | 1.09 | 1 |
| Egil Selvik | Over | 2.5 | 76.3% | 1.31 | 1 |
| Brice Samba | Over | 1.5 | 75.2% | 1.33 | 1 |
| Egil Selvik | Over | 3.5 | 55.6% | 1.80 | 1 |
| Brice Samba | Over | 2.5 | 50.0% | 2.00 | 1 |
| Brice Samba | Over | 3.5 | 28.2% | 3.55 | 1 |
| Brice Samba | Over | 4.5 | 14.3% | 7.00 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Adrien Rabiot | Over | 0.5 | 94.3% | 1.06 | 1 |
| Alexander Sorloth | Over | 0.5 | 82.6% | 1.21 | 1 |
| Andreas Schjelderup | Over | 0.5 | 75.2% | 1.33 | 1 |
| Adrien Rabiot | Over | 1.5 | 74.6% | 1.34 | 1 |
| Alexander Sorloth | Over | 1.5 | 51.3% | 1.95 | 1 |
| Adrien Rabiot | Over | 2.5 | 50.0% | 2.00 | 1 |
| Andreas Schjelderup | Over | 1.5 | 40.0% | 2.50 | 1 |
| Alexander Sorloth | Over | 2.5 | 25.0% | 4.00 | 1 |

### Senegal vs Iraq

- Event: `7e6aee294ea1a4792c59558791084528`
- API teams: Iraq at Senegal
- Commence time: 2026-06-26T19:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 77.9% (1.24, 9 books) | 14.4% (7.00, 9 books) | 7.7% (13.00, 9 books) |
| Total goals 2.5 | 60.8% (1.55, 1 books 2.5) | - | 39.2% (2.40, 1 books 2.5) |
| Both teams score | 44.4% (2.20, 5 books) | - | 55.6% (1.75, 5 books) |
| Clean-sheet proxy | 52.3% (1.83, 2 books 0.5) | BTTS No: 55.6% (1.75, 5 books) | 9.8% (11.00, 4 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ali Al-Hamadi | Yes | - | 16.7% | 6.00 | 5 |
| Ali Yousif Hashim | Yes | - | 16.7% | 6.00 | 3 |
| Abdoulaye Seck | Yes | - | 10.0% | 10.00 | 3 |
| Ali Jasim Elaibi Al Tameemi | Yes | - | 8.3% | 12.00 | 3 |
| Ahmed Qasem | Yes | - | 7.7% | 13.00 | 5 |
| Aimar Sher | Yes | - | 4.3% | 23.00 | 3 |
| Ahmed Maknzi | Yes | - | 3.2% | 31.00 | 2 |
| Akam Hashim | Yes | - | 2.8% | 36.00 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ali Al-Hamadi | Over | 0.5 | 40.0% | 2.50 | 2 |
| Ahmed Qasem | Over | 0.5 | 23.3% | 4.30 | 2 |
| Ali Jasim Elaibi Al Tameemi | Over | 0.5 | 23.3% | 4.30 | 1 |
| Amir Al Ammari | Over | 0.5 | 17.9% | 5.60 | 2 |
| Ali Al-Hamadi | Over | 1.5 | 12.5% | 8.00 | 2 |
| Akam Hashim | Over | 0.5 | 10.5% | 9.50 | 2 |
| Ahmed Qasem | Over | 1.5 | 8.3% | 12.00 | 1 |
| Ali Al-Hamadi | Over | 2.5 | 3.8% | 26.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| El Hadji Diouf | Over | 0.5 | 35.1% | 2.85 | 1 |
| Idrissa Gana Gueye | Over | 0.5 | 19.6% | 5.10 | 1 |
| Ali Al-Hamadi | Over | 0.5 | 11.8% | 8.50 | 1 |
| Amir Al Ammari | Over | 0.5 | 10.0% | 10.00 | 1 |
| Ibraheem Bayesh | Over | 0.5 | 9.5% | 10.50 | 1 |
| Ahmed Qasem | Over | 0.5 | 9.1% | 11.00 | 1 |
| Hussein Ali | Over | 0.5 | 7.1% | 14.00 | 1 |
| Akam Hashim | Over | 0.5 | 3.8% | 26.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ahmed Basil | Over | 1.5 | 96.2% | 1.04 | 1 |
| Edouard Mendy | Over | 0.5 | 87.7% | 1.14 | 1 |
| Ahmed Basil | Over | 2.5 | 87.0% | 1.15 | 1 |
| Ahmed Basil | Over | 3.5 | 69.9% | 1.43 | 1 |
| Edouard Mendy | Over | 1.5 | 59.9% | 1.67 | 1 |
| Ahmed Basil | Over | 4.5 | 52.4% | 1.91 | 1 |
| Edouard Mendy | Over | 2.5 | 32.8% | 3.05 | 1 |
| Edouard Mendy | Over | 3.5 | 15.4% | 6.50 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Aimar Sher | Over | 0.5 | 94.3% | 1.06 | 1 |
| Ahmed Qasem | Over | 0.5 | 92.6% | 1.08 | 1 |
| Aimar Sher | Over | 1.5 | 75.2% | 1.33 | 1 |
| Abdoulaye Seck | Over | 0.5 | 72.5% | 1.38 | 1 |
| Ahmed Qasem | Over | 1.5 | 70.4% | 1.42 | 1 |
| Ahmed Qasem | Over | 2.5 | 44.4% | 2.25 | 1 |
| Abdoulaye Seck | Over | 1.5 | 37.0% | 2.70 | 1 |
| Abdoulaye Seck | Over | 2.5 | 14.3% | 7.00 | 1 |

### Uruguay vs Spain

- Event: `dcff2e31c0bce001a4db5caaf4fa8822`
- API teams: Spain at Uruguay
- Commence time: 2026-06-27T00:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 13.5% (7.50, 9 books) | 22.9% (4.28, 9 books) | 63.5% (1.53, 9 books) |
| Total goals 2.5 | 52.0% (1.88, 7 books 2.5) | - | 48.0% (2.07, 7 books 2.5) |
| Both teams score | 48.2% (1.98, 5 books) | - | 51.8% (1.87, 5 books) |
| Clean-sheet proxy | 15.8% (6.60, 4 books 0.5) | BTTS No: 51.8% (1.87, 5 books) | 44.8% (2.12, 2 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Borja Iglesias | Yes | - | 43.5% | 2.30 | 3 |
| Dani Olmo | Yes | - | 28.6% | 3.50 | 5 |
| Darwin Gabriel Nunez Ribeiro | Yes | - | 20.0% | 5.00 | 4 |
| Brian Rodriguez | Yes | - | 17.4% | 5.75 | 3 |
| Agustin Canobbio | Yes | - | 14.8% | 6.75 | 5 |
| Diego Nicolas De La Cruz Arcosa | Yes | - | 10.0% | 10.00 | 4 |
| Alex Grimaldo | Yes | - | 9.1% | 11.00 | 1 |
| Aymeric Laporte | Yes | - | 6.2% | 16.00 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Dani Olmo | Over | 0.5 | 60.6% | 1.65 | 2 |
| Darwin Gabriel Nunez Ribeiro | Over | 0.5 | 51.5% | 1.94 | 1 |
| Agustin Canobbio | Over | 0.5 | 33.3% | 3.00 | 2 |
| Dani Olmo | Over | 1.5 | 27.0% | 3.70 | 2 |
| Aymeric Laporte | Over | 0.5 | 22.2% | 4.50 | 2 |
| Agustin Canobbio | Over | 1.5 | 10.5% | 9.50 | 1 |
| Dani Olmo | Over | 2.5 | 9.1% | 11.00 | 1 |
| Aymeric Laporte | Over | 1.5 | 5.6% | 18.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lamine Yamal | Over | 0.5 | 33.9% | 2.95 | 1 |
| Dani Olmo | Over | 0.5 | 24.4% | 4.10 | 1 |
| Juan Manuel Sanabria | Over | 0.5 | 15.4% | 6.50 | 1 |
| Agustin Canobbio | Over | 0.5 | 12.5% | 8.00 | 1 |
| Federico Valverde | Over | 0.5 | 12.5% | 8.00 | 1 |
| Guillermo Varela | Over | 0.5 | 11.8% | 8.50 | 1 |
| Aymeric Laporte | Over | 0.5 | 10.0% | 10.00 | 1 |
| Federico Vinas | Over | 0.5 | 9.5% | 10.50 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| David Raya | Over | 0.5 | 92.6% | 1.08 | 1 |
| Fernando Muslera | Over | 1.5 | 91.7% | 1.09 | 1 |
| Fernando Muslera | Over | 2.5 | 76.3% | 1.31 | 1 |
| David Raya | Over | 1.5 | 69.9% | 1.43 | 1 |
| Fernando Muslera | Over | 3.5 | 56.5% | 1.77 | 1 |
| David Raya | Over | 2.5 | 43.5% | 2.30 | 1 |
| David Raya | Over | 3.5 | 22.7% | 4.40 | 1 |
| David Raya | Over | 4.5 | 10.5% | 9.50 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Agustin Canobbio | Over | 0.5 | 94.3% | 1.06 | 1 |
| Aymeric Laporte | Over | 0.5 | 88.5% | 1.13 | 1 |
| Borja Iglesias | Over | 0.5 | 77.5% | 1.29 | 1 |
| Agustin Canobbio | Over | 1.5 | 73.5% | 1.36 | 1 |
| Aymeric Laporte | Over | 1.5 | 61.7% | 1.62 | 1 |
| Agustin Canobbio | Over | 2.5 | 48.8% | 2.05 | 1 |
| Borja Iglesias | Over | 1.5 | 42.6% | 2.35 | 1 |
| Aymeric Laporte | Over | 2.5 | 35.1% | 2.85 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Diego Nicolas De La Cruz Arcosa | Yes | - | 26.7% | 3.75 | 1 |
| Agustin Canobbio | Yes | - | 25.6% | 3.90 | 1 |
| Aymeric Laporte | Yes | - | 20.8% | 4.80 | 1 |
| Darwin Gabriel Nunez Ribeiro | Yes | - | 20.0% | 5.00 | 1 |
| Borja Iglesias | Yes | - | 19.0% | 5.25 | 1 |
| Dani Olmo | Yes | - | 13.3% | 7.50 | 1 |
| Brian Rodriguez | Yes | - | 11.1% | 9.00 | 1 |
| David Raya | Yes | - | 8.3% | 12.00 | 1 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Agustin Canobbio | Yes | - | 2.2% | 46.00 | 1 |
| Diego Nicolas De La Cruz Arcosa | Yes | - | 2.2% | 46.00 | 1 |
| Aymeric Laporte | Yes | - | 1.6% | 61.00 | 1 |
| Borja Iglesias | Yes | - | 1.6% | 61.00 | 1 |
| Darwin Gabriel Nunez Ribeiro | Yes | - | 1.6% | 61.00 | 1 |
| Dani Olmo | Yes | - | 1.2% | 81.00 | 1 |
| David Raya | Yes | - | 1.2% | 81.00 | 1 |
| Brian Rodriguez | Yes | - | 1.0% | 101.00 | 1 |

### Cape Verde vs Saudi Arabia

- Event: `e07b1926be5a4d515c7eb108dbcee9c5`
- API teams: Saudi Arabia at Cape Verde
- Commence time: 2026-06-27T00:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 38.9% (2.50, 9 books) | 27.9% (3.55, 9 books) | 33.2% (3.00, 9 books) |
| Total goals 2.5 | 47.4% (2.05, 7 books 2.5) | - | 52.6% (1.84, 7 books 2.5) |
| Both teams score | 53.1% (1.78, 5 books) | - | 46.9% (2.05, 5 books) |
| Clean-sheet proxy | 30.0% (3.30, 5 books 0.5) | BTTS No: 46.9% (2.05, 5 books) | 27.1% (3.60, 5 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Dailon Rocha Livramento | Yes | - | 26.3% | 3.80 | 5 |
| Abdullah Al-Hamdan | Yes | - | 18.2% | 5.50 | 4 |
| Ayman Yahya | Yes | - | 11.1% | 9.00 | 5 |
| Alaa Al Hejji | Yes | - | 8.3% | 12.00 | 5 |
| Deroy Duarte | Yes | - | 8.3% | 12.00 | 5 |
| Abdulelah Al-Amri | Yes | - | 5.6% | 18.00 | 5 |
| Ali Majrashi | Yes | - | 3.8% | 26.00 | 4 |
| Abdullah Al-Khaibari | Yes | - | 3.6% | 28.00 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Dailon Rocha Livramento | Over | 0.5 | 52.1% | 1.92 | 1 |
| Ayman Yahya | Over | 0.5 | 35.7% | 2.80 | 1 |
| Diney Borges | Over | 0.5 | 31.2% | 3.20 | 1 |
| Deroy Duarte | Over | 0.5 | 28.6% | 3.50 | 1 |
| Abdulelah Al-Amri | Over | 0.5 | 25.0% | 4.00 | 1 |
| Alaa Al Hejji | Over | 0.5 | 22.2% | 4.50 | 1 |
| Abdullah Al-Khaibari | Over | 0.5 | 20.8% | 4.80 | 1 |
| Dailon Rocha Livramento | Over | 1.5 | 20.0% | 5.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ahmed Al-Kassar | Over | 0.5 | 97.1% | 1.03 | 1 |
| Marcio Rosa | Over | 0.5 | 96.2% | 1.04 | 1 |
| Ahmed Al-Kassar | Over | 1.5 | 83.3% | 1.20 | 1 |
| Marcio Rosa | Over | 1.5 | 80.0% | 1.25 | 1 |
| Ahmed Al-Kassar | Over | 2.5 | 61.7% | 1.62 | 1 |
| Marcio Rosa | Over | 2.5 | 56.5% | 1.77 | 1 |
| Ahmed Al-Kassar | Over | 3.5 | 39.2% | 2.55 | 1 |
| Ahmed Al-Kassar | Over | 4.5 | 21.7% | 4.60 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Abdulelah Al-Amri | Over | 0.5 | 90.9% | 1.10 | 1 |
| Abdullah Al-Khaibari | Over | 0.5 | 90.9% | 1.10 | 1 |
| Abdullah Al-Hamdan | Over | 0.5 | 74.6% | 1.34 | 1 |
| Abdullah Al-Khaibari | Over | 1.5 | 67.1% | 1.49 | 1 |
| Abdulelah Al-Amri | Over | 1.5 | 66.7% | 1.50 | 1 |
| Abdulelah Al-Amri | Over | 2.5 | 40.0% | 2.50 | 1 |
| Abdullah Al-Hamdan | Over | 1.5 | 39.2% | 2.55 | 1 |
| Abdullah Al-Hamdan | Over | 2.5 | 16.7% | 6.00 | 1 |

### Egypt vs Iran

- Event: `3e3b5fa2b3c963e74cf044c60db0b573`
- API teams: Iran at Egypt
- Commence time: 2026-06-27T03:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 38.4% (2.55, 9 books) | 36.2% (2.70, 9 books) | 25.3% (4.00, 9 books) |
| Total goals 2.5 | - | - | 100.0% (1.43, 1 books 2.5) |
| Both teams score | 44.5% (2.18, 5 books) | - | 55.5% (1.77, 5 books) |
| Clean-sheet proxy | 38.4% (2.58, 2 books 0.5) | BTTS No: 55.5% (1.77, 5 books) | 31.7% (3.10, 2 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ali Alipour | Yes | - | 19.0% | 5.25 | 4 |
| Amirhossein Hosseinzadeh | Yes | - | 16.7% | 6.00 | 3 |
| Ahmed Zizo | Yes | - | 14.3% | 7.00 | 3 |
| Alireza Jahanbakhsh | Yes | - | 11.1% | 9.00 | 5 |
| Aria Yousefi | Yes | - | 9.1% | 11.00 | 3 |
| Amirmohammad Razzaghinia | Yes | - | 8.3% | 12.00 | 3 |
| Ahmed Aboul-Fetouh | Yes | - | 6.7% | 15.00 | 1 |
| Ali Nemati | Yes | - | 3.2% | 31.00 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ali Alipour | Over | 0.5 | 50.8% | 1.97 | 1 |
| Ahmed Zizo | Over | 0.5 | 37.0% | 2.70 | 1 |
| Alireza Jahanbakhsh | Over | 0.5 | 29.4% | 3.40 | 2 |
| Ali Alipour | Over | 1.5 | 18.9% | 5.30 | 1 |
| Ahmed Aboul-Fetouh | Over | 0.5 | 17.2% | 5.80 | 1 |
| Danial Eiri | Over | 0.5 | 15.4% | 6.50 | 1 |
| Alireza Jahanbakhsh | Over | 1.5 | 13.3% | 7.50 | 1 |
| Ali Nemati | Over | 0.5 | 11.1% | 9.00 | 2 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Mohamed Salah | Over | 0.5 | 23.8% | 4.20 | 1 |
| Emam Ashour | Over | 0.5 | 18.2% | 5.50 | 1 |
| Alireza Jahanbakhsh | Over | 0.5 | 16.7% | 6.00 | 1 |
| Mehdi Taremi | Over | 0.5 | 15.4% | 6.50 | 1 |
| Mohamed Hany | Over | 0.5 | 13.3% | 7.50 | 1 |
| Marwan Attia | Over | 0.5 | 12.5% | 8.00 | 1 |
| Ehsan Hajsafi | Over | 0.5 | 11.1% | 9.00 | 1 |
| Ali Nemati | Over | 0.5 | 5.6% | 18.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alireza Beiranvand | Over | 0.5 | 96.2% | 1.04 | 1 |
| Hossein Hosseini | Over | 0.5 | 96.2% | 1.04 | 1 |
| Alireza Beiranvand | Over | 1.5 | 80.6% | 1.24 | 1 |
| Hossein Hosseini | Over | 1.5 | 80.6% | 1.24 | 1 |
| Alireza Beiranvand | Over | 2.5 | 57.5% | 1.74 | 1 |
| Hossein Hosseini | Over | 2.5 | 57.5% | 1.74 | 1 |
| Alireza Beiranvand | Over | 3.5 | 35.1% | 2.85 | 1 |
| Alireza Beiranvand | Over | 4.5 | 18.2% | 5.50 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ali Nemati | Over | 0.5 | 80.6% | 1.24 | 1 |
| Alireza Jahanbakhsh | Over | 0.5 | 80.6% | 1.24 | 1 |
| Ali Alipour | Over | 0.5 | 76.9% | 1.30 | 1 |
| Ali Nemati | Over | 1.5 | 47.6% | 2.10 | 1 |
| Alireza Jahanbakhsh | Over | 1.5 | 47.6% | 2.10 | 1 |
| Ali Alipour | Over | 1.5 | 41.7% | 2.40 | 1 |
| Ali Nemati | Over | 2.5 | 22.2% | 4.50 | 1 |
| Ali Alipour | Over | 2.5 | 18.2% | 5.50 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Aria Yousefi | Yes | - | 25.6% | 3.90 | 1 |
| Alireza Jahanbakhsh | Yes | - | 25.0% | 4.00 | 1 |
| Ali Nemati | Yes | - | 18.2% | 5.50 | 1 |
| Amirmohammad Razzaghinia | Yes | - | 14.3% | 7.00 | 1 |
| Ali Alipour | Yes | - | 13.3% | 7.50 | 1 |
| Alireza Beiranvand | Yes | - | 11.1% | 9.00 | 1 |
| Al Mahdi Soliman | Yes | - | 10.0% | 10.00 | 1 |
| Amirhossein Hosseinzadeh | Yes | - | 10.0% | 10.00 | 1 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alireza Jahanbakhsh | Yes | - | 2.2% | 46.00 | 1 |
| Aria Yousefi | Yes | - | 2.2% | 46.00 | 1 |
| Alireza Beiranvand | Yes | - | 1.6% | 61.00 | 1 |
| Ali Nemati | Yes | - | 1.5% | 66.00 | 1 |
| Al Mahdi Soliman | Yes | - | 1.4% | 71.00 | 1 |
| Ali Alipour | Yes | - | 1.2% | 81.00 | 1 |
| Amirmohammad Razzaghinia | Yes | - | 1.2% | 81.00 | 1 |
| Amirhossein Hosseinzadeh | Yes | - | 1.0% | 101.00 | 1 |

### New Zealand vs Belgium

- Event: `581691da05dcd75b5c6d3be91ee9d2ab`
- API teams: Belgium at New Zealand
- Commence time: 2026-06-27T03:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 5.9% (17.56, 9 books) | 12.4% (8.26, 9 books) | 81.8% (1.19, 9 books) |
| Total goals 2.5 | - | - | - |
| Both teams score | 40.2% (2.40, 5 books) | - | 59.8% (1.60, 5 books) |
| Clean-sheet proxy | 8.5% (13.00, 3 books 0.5) | BTTS No: 59.8% (1.60, 5 books) | 56.2% (1.72, 2 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alexis Saelemaekers | Yes | - | 23.3% | 4.30 | 5 |
| Axel Witsel | Yes | - | 15.4% | 6.50 | 3 |
| Amadou Onana | Yes | - | 13.3% | 7.50 | 5 |
| Ben Waine | Yes | - | 13.3% | 7.50 | 3 |
| Brandon Mechele | Yes | - | 11.1% | 9.00 | 5 |
| Arthur Theate | Yes | - | 9.1% | 11.00 | 5 |
| Ben Old | Yes | - | 6.7% | 15.00 | 3 |
| Alex Rufer | Yes | - | 3.4% | 29.00 | 3 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alexis Saelemaekers | Over | 0.5 | 52.9% | 1.89 | 2 |
| Alexis Saelemaekers | Over | 1.5 | 33.3% | 3.00 | 1 |
| Amadou Onana | Over | 0.5 | 27.8% | 3.60 | 2 |
| Arthur Theate | Over | 0.5 | 25.6% | 3.90 | 2 |
| Amadou Onana | Over | 1.5 | 12.5% | 8.00 | 1 |
| Alexis Saelemaekers | Over | 2.5 | 11.8% | 8.50 | 1 |
| Arthur Theate | Over | 1.5 | 7.1% | 14.00 | 1 |
| Alexis Saelemaekers | Over | 3.5 | 3.2% | 31.00 | 1 |

Top assists:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alexis Saelemaekers | Over | 0.5 | 42.6% | 2.35 | 1 |
| Amadou Onana | Over | 0.5 | 17.9% | 5.60 | 1 |
| Brandon Mechele | Over | 0.5 | 14.3% | 7.00 | 1 |
| Arthur Theate | Over | 0.5 | 12.5% | 8.00 | 1 |
| Elijah Just | Over | 0.5 | 11.1% | 9.00 | 1 |
| Callum McCowatt | Over | 0.5 | 10.5% | 9.50 | 1 |
| Chris Wood | Over | 0.5 | 9.1% | 11.00 | 1 |
| Finn Surman | Over | 0.5 | 3.8% | 26.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alex Paulsen | Over | 1.5 | 97.1% | 1.03 | 1 |
| Alex Paulsen | Over | 2.5 | 89.3% | 1.12 | 1 |
| Max Crocombe | Over | 2.5 | 89.3% | 1.12 | 1 |
| Michael Woud | Over | 2.5 | 89.3% | 1.12 | 1 |
| Max Crocombe | Over | 3.5 | 74.6% | 1.34 | 1 |
| Alex Paulsen | Over | 3.5 | 74.1% | 1.35 | 1 |
| Max Crocombe | Over | 4.5 | 57.5% | 1.74 | 1 |
| Alex Paulsen | Over | 4.5 | 56.5% | 1.77 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alex Rufer | Over | 0.5 | 94.3% | 1.06 | 1 |
| Amadou Onana | Over | 0.5 | 94.3% | 1.06 | 1 |
| Alexis Saelemaekers | Over | 0.5 | 89.3% | 1.12 | 1 |
| Amadou Onana | Over | 1.5 | 75.8% | 1.32 | 1 |
| Alex Rufer | Over | 1.5 | 75.2% | 1.33 | 1 |
| Alexis Saelemaekers | Over | 1.5 | 63.7% | 1.57 | 1 |
| Alex Rufer | Over | 2.5 | 50.0% | 2.00 | 1 |
| Alexis Saelemaekers | Over | 2.5 | 36.4% | 2.75 | 1 |

Top card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alex Rufer | Yes | - | 33.9% | 2.95 | 1 |
| Amadou Onana | Yes | - | 22.7% | 4.40 | 1 |
| Alexis Saelemaekers | Yes | - | 20.4% | 4.90 | 1 |
| Arthur Theate | Yes | - | 17.4% | 5.75 | 1 |
| Axel Witsel | Yes | - | 14.3% | 7.00 | 1 |
| Ben Waine | Yes | - | 13.3% | 7.50 | 1 |
| Ben Old | Yes | - | 11.1% | 9.00 | 1 |
| Alex Paulsen | Yes | - | 9.1% | 11.00 | 1 |

Top red-card risk:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alex Rufer | Yes | - | 2.8% | 36.00 | 1 |
| Amadou Onana | Yes | - | 1.8% | 56.00 | 1 |
| Alexis Saelemaekers | Yes | - | 1.6% | 61.00 | 1 |
| Arthur Theate | Yes | - | 1.4% | 71.00 | 1 |
| Alex Paulsen | Yes | - | 1.3% | 76.00 | 1 |
| Axel Witsel | Yes | - | 1.2% | 81.00 | 1 |
| Ben Waine | Yes | - | 1.1% | 91.00 | 1 |
| Ben Old | Yes | - | 1.0% | 101.00 | 1 |

### Croatia vs Ghana

- Event: `537c0997cd899394f47f16545b7068b2`
- API teams: Ghana at Croatia
- Commence time: 2026-06-27T21:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 54.0% (1.80, 9 books) | 28.9% (3.40, 9 books) | 17.1% (6.00, 9 books) |
| Total goals 2.5 | 42.6% (2.30, 5 books 2.5) | - | 57.4% (1.71, 5 books 2.5) |
| Both teams score | 46.0% (2.10, 5 books) | - | 54.0% (1.82, 5 books) |
| Clean-sheet proxy | 43.4% (2.24, 2 books 0.5) | BTTS No: 54.0% (1.82, 5 books) | 21.5% (4.90, 4 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ante Budimir | Yes | - | 32.3% | 3.10 | 5 |
| Andrej Kramaric | Yes | - | 31.2% | 3.20 | 5 |
| Antoine Semenyo | Yes | - | 19.2% | 5.20 | 5 |
| Augustine Boakye | Yes | - | 13.3% | 7.50 | 4 |
| Abdul Fatawu Issahaku | Yes | - | 12.5% | 8.00 | 5 |
| Abdul Rahman Baba | Yes | - | 3.2% | 31.00 | 5 |
| Abdul Mumin | Yes | - | 2.4% | 41.00 | 4 |
| Alidu Seidu | Yes | - | 2.2% | 46.00 | 4 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Ante Budimir | Over | 0.5 | 66.7% | 1.50 | 1 |
| Andrej Kramaric | Over | 0.5 | 64.1% | 1.56 | 1 |
| Abdul Fatawu Issahaku | Over | 0.5 | 33.3% | 3.00 | 1 |
| Ante Budimir | Over | 1.5 | 32.3% | 3.10 | 1 |
| Andrej Kramaric | Over | 1.5 | 30.3% | 3.30 | 1 |
| Ante Budimir | Over | 2.5 | 13.3% | 7.50 | 1 |
| Abdul Rahman Baba | Over | 0.5 | 12.5% | 8.00 | 1 |
| Andrej Kramaric | Over | 2.5 | 11.8% | 8.50 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Dominik Kotarski | Over | 0.5 | 92.6% | 1.08 | 1 |
| Benjamin Asare | Over | 1.5 | 89.3% | 1.12 | 1 |
| Benjamin Asare | Over | 2.5 | 70.9% | 1.41 | 1 |
| Dominik Kotarski | Over | 1.5 | 69.9% | 1.43 | 1 |
| Benjamin Asare | Over | 3.5 | 50.0% | 2.00 | 1 |
| Dominik Kotarski | Over | 2.5 | 43.5% | 2.30 | 1 |
| Benjamin Asare | Over | 4.5 | 30.8% | 3.25 | 1 |
| Dominik Kotarski | Over | 3.5 | 22.7% | 4.40 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Abdul Rahman Baba | Over | 0.5 | 92.6% | 1.08 | 1 |
| Abdul Mumin | Over | 0.5 | 83.3% | 1.20 | 1 |
| Abdul Fatawu Issahaku | Over | 0.5 | 82.0% | 1.22 | 1 |
| Abdul Rahman Baba | Over | 1.5 | 69.9% | 1.43 | 1 |
| Abdul Mumin | Over | 1.5 | 52.4% | 1.91 | 1 |
| Abdul Fatawu Issahaku | Over | 1.5 | 50.0% | 2.00 | 1 |
| Abdul Mumin | Over | 2.5 | 25.6% | 3.90 | 1 |
| Abdul Fatawu Issahaku | Over | 2.5 | 24.4% | 4.10 | 1 |

### Panama vs England

- Event: `4be17c8e1ccfecb0f2a5ef79e045c415`
- API teams: England at Panama
- Commence time: 2026-06-27T21:00:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 6.2% (17.00, 9 books) | 12.1% (8.05, 9 books) | 81.7% (1.17, 9 books) |
| Total goals 2.5 | - | - | - |
| Both teams score | 43.1% (2.25, 5 books) | - | 56.9% (1.71, 5 books) |
| Clean-sheet proxy | 8.6% (12.00, 3 books 0.5) | BTTS No: 56.9% (1.71, 5 books) | 54.7% (1.74, 2 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Bukayo Saka | Yes | - | 37.0% | 2.70 | 5 |
| Anthony Gordon | Yes | - | 34.5% | 2.90 | 5 |
| Azarias Londono | Yes | - | 10.5% | 9.50 | 4 |
| Alberto Quintero Medina | Yes | - | 9.1% | 11.00 | 4 |
| Adalberto Carrasquilla | Yes | - | 5.9% | 17.00 | 3 |
| Carlos Harvey | Yes | - | 4.3% | 23.00 | 5 |
| Anibal Godoy | Yes | - | 3.2% | 31.00 | 4 |
| Andres Andrade | Yes | - | 1.8% | 56.00 | 4 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Bukayo Saka | Over | 0.5 | 66.2% | 1.51 | 1 |
| Anthony Gordon | Over | 0.5 | 63.7% | 1.57 | 1 |
| Cecilio Waterman | Over | 0.5 | 40.3% | 2.48 | 1 |
| Bukayo Saka | Over | 1.5 | 30.8% | 3.25 | 1 |
| Anthony Gordon | Over | 1.5 | 29.4% | 3.40 | 1 |
| Carlos Harvey | Over | 0.5 | 11.8% | 8.50 | 1 |
| Cecilio Waterman | Over | 1.5 | 11.8% | 8.50 | 1 |
| Andres Andrade | Over | 0.5 | 10.5% | 9.50 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Dean Henderson | Over | 0.5 | 87.0% | 1.15 | 1 |
| James Trafford | Over | 0.5 | 87.0% | 1.15 | 1 |
| Dean Henderson | Over | 1.5 | 57.5% | 1.74 | 1 |
| James Trafford | Over | 1.5 | 57.5% | 1.74 | 1 |
| Dean Henderson | Over | 2.5 | 30.3% | 3.30 | 1 |
| James Trafford | Over | 2.5 | 30.3% | 3.30 | 1 |
| Dean Henderson | Over | 3.5 | 13.3% | 7.50 | 1 |
| James Trafford | Over | 3.5 | 13.3% | 7.50 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Adalberto Carrasquilla | Over | 0.5 | 92.6% | 1.08 | 1 |
| Andres Andrade | Over | 0.5 | 90.1% | 1.11 | 1 |
| Alberto Quintero Medina | Over | 0.5 | 84.0% | 1.19 | 1 |
| Adalberto Carrasquilla | Over | 1.5 | 69.9% | 1.43 | 1 |
| Andres Andrade | Over | 1.5 | 67.1% | 1.49 | 1 |
| Alberto Quintero Medina | Over | 1.5 | 53.5% | 1.87 | 1 |
| Adalberto Carrasquilla | Over | 2.5 | 44.4% | 2.25 | 1 |
| Alberto Quintero Medina | Over | 2.5 | 27.0% | 3.70 | 1 |

### Colombia vs Portugal

- Event: `67ae5751c401a98409b8566ae4897069`
- API teams: Portugal at Colombia
- Commence time: 2026-06-27T23:30:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 23.8% (4.11, 9 books) | 25.7% (3.80, 9 books) | 50.4% (1.91, 9 books) |
| Total goals 2.5 | 54.0% (2.11, 7 books 2.5) | - | 53.6% (1.80, 6 books 2.5) |
| Both teams score | 49.8% (1.94, 5 books) | - | 50.2% (1.91, 5 books) |
| Clean-sheet proxy | 22.2% (4.40, 4 books 0.5) | BTTS No: 50.2% (1.91, 5 books) | 38.6% (2.44, 2 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Cristiano Ronaldo | Yes | - | 43.5% | 2.30 | 5 |
| Bruno Fernandes | Yes | - | 23.3% | 4.30 | 5 |
| Bernardo Silva | Yes | - | 16.7% | 6.00 | 5 |
| Carlos Andres Gomez | Yes | - | 15.4% | 6.50 | 4 |
| Daniel Munoz | Yes | - | 4.8% | 21.00 | 5 |
| Deiver Machado | Yes | - | 4.8% | 21.00 | 5 |
| Diogo Dalot | Yes | - | 4.8% | 21.00 | 4 |
| Davinson Sanchez | Yes | - | 4.3% | 23.00 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Cristiano Ronaldo | Over | 0.5 | 84.7% | 1.18 | 1 |
| Bruno Fernandes | Over | 0.5 | 56.5% | 1.77 | 1 |
| Cristiano Ronaldo | Over | 1.5 | 54.9% | 1.82 | 1 |
| Bernardo Silva | Over | 0.5 | 42.6% | 2.35 | 1 |
| Cristiano Ronaldo | Over | 2.5 | 31.2% | 3.20 | 1 |
| Bruno Fernandes | Over | 1.5 | 23.8% | 4.20 | 1 |
| Daniel Munoz | Over | 0.5 | 20.4% | 4.90 | 1 |
| Cristiano Ronaldo | Over | 3.5 | 16.0% | 6.25 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Alvaro Montero | Over | 1.5 | 87.7% | 1.14 | 1 |
| Camilo Vargas | Over | 1.5 | 87.7% | 1.14 | 1 |
| Camilo Vargas | Over | 2.5 | 68.0% | 1.47 | 1 |
| Alvaro Montero | Over | 2.5 | 67.6% | 1.48 | 1 |
| Alvaro Montero | Over | 3.5 | 46.5% | 2.15 | 1 |
| Camilo Vargas | Over | 3.5 | 46.5% | 2.15 | 1 |
| Alvaro Montero | Over | 4.5 | 27.8% | 3.60 | 1 |
| Camilo Vargas | Over | 4.5 | 27.8% | 3.60 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Bernardo Silva | Over | 0.5 | 90.9% | 1.10 | 1 |
| Bruno Fernandes | Over | 0.5 | 87.0% | 1.15 | 1 |
| Carlos Andres Gomez | Over | 0.5 | 85.5% | 1.17 | 1 |
| Bernardo Silva | Over | 1.5 | 67.6% | 1.48 | 1 |
| Bruno Fernandes | Over | 1.5 | 58.5% | 1.71 | 1 |
| Carlos Andres Gomez | Over | 1.5 | 56.5% | 1.77 | 1 |
| Bernardo Silva | Over | 2.5 | 40.8% | 2.45 | 1 |
| Bruno Fernandes | Over | 2.5 | 31.2% | 3.20 | 1 |

### DR Congo vs Uzbekistan

- Event: `13eab94a136b9c264ba974cf437a5f71`
- API teams: Uzbekistan at DR Congo
- Commence time: 2026-06-27T23:30:00Z

| Signal | Home | Draw / shared | Away |
|---|---:|---:|---:|
| Match result | 53.2% (1.83, 9 books) | 23.7% (4.15, 9 books) | 23.1% (4.23, 9 books) |
| Total goals 2.5 | 50.5% (1.93, 8 books 2.5) | - | 49.5% (1.99, 8 books 2.5) |
| Both teams score | 51.1% (1.91, 5 books) | - | 48.9% (1.98, 5 books) |
| Clean-sheet proxy | 37.7% (2.55, 2 books 0.5) | BTTS No: 48.9% (1.98, 5 books) | 20.6% (4.60, 4 books 0.5) |

Top anytime goal scorers:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Abbosbek Fayzullaev | Yes | - | 15.4% | 6.50 | 5 |
| Aaron Tshibola | Yes | - | 9.1% | 11.00 | 4 |
| Arthur Masuaku | Yes | - | 7.7% | 13.00 | 5 |
| Akmal Mozgovoy | Yes | - | 6.7% | 15.00 | 5 |
| Avazbek Ulmasaliev | Yes | - | 5.0% | 20.00 | 4 |
| Abdulla Kahramonjon ogly Abdullaev | Yes | - | 4.8% | 21.00 | 4 |
| Aaron Wan-Bissaka | Yes | - | 4.3% | 23.00 | 5 |
| Abdukodir Khusanov | Yes | - | 2.2% | 46.00 | 5 |

Top shots on target:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Abbosbek Fayzullaev | Over | 0.5 | 39.2% | 2.55 | 1 |
| Aaron Wan-Bissaka | Over | 0.5 | 25.0% | 4.00 | 1 |
| Abdukodir Khusanov | Over | 0.5 | 24.4% | 4.10 | 1 |
| Akmal Mozgovoy | Over | 0.5 | 22.2% | 4.50 | 1 |
| Axel Tuanzebe | Over | 0.5 | 19.2% | 5.20 | 1 |
| Arthur Masuaku | Over | 0.5 | 18.9% | 5.30 | 1 |
| Abdulla Kahramonjon ogly Abdullaev | Over | 0.5 | 15.4% | 6.50 | 1 |
| Abbosbek Fayzullaev | Over | 1.5 | 11.1% | 9.00 | 1 |

Top goalkeeper saves:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Lionel Mpasi-Nzau | Over | 0.5 | 93.5% | 1.07 | 1 |
| Matthieu Epolo | Over | 0.5 | 93.5% | 1.07 | 1 |
| Lionel Mpasi-Nzau | Over | 1.5 | 72.5% | 1.38 | 1 |
| Matthieu Epolo | Over | 1.5 | 72.5% | 1.38 | 1 |
| Lionel Mpasi-Nzau | Over | 2.5 | 46.5% | 2.15 | 1 |
| Matthieu Epolo | Over | 2.5 | 46.5% | 2.15 | 1 |
| Lionel Mpasi-Nzau | Over | 3.5 | 25.3% | 3.95 | 1 |
| Lionel Mpasi-Nzau | Over | 4.5 | 12.5% | 8.00 | 1 |

Top tackles:

| Player | Outcome | Line | Probability | Best decimal | Books |
|---|---:|---:|---:|---:|---:|
| Aaron Tshibola | Over | 0.5 | 91.7% | 1.09 | 1 |
| Aaron Wan-Bissaka | Over | 0.5 | 87.7% | 1.14 | 1 |
| Abbosbek Fayzullaev | Over | 0.5 | 87.0% | 1.15 | 1 |
| Aaron Tshibola | Over | 1.5 | 69.4% | 1.44 | 1 |
| Aaron Wan-Bissaka | Over | 1.5 | 59.2% | 1.69 | 1 |
| Abbosbek Fayzullaev | Over | 1.5 | 57.5% | 1.74 | 1 |
| Aaron Tshibola | Over | 2.5 | 43.5% | 2.30 | 1 |
| Aaron Wan-Bissaka | Over | 2.5 | 31.7% | 3.15 | 1 |

## API Details

- Markets requested: `h2h,totals,btts,team_totals,alternate_team_totals,player_goal_scorer_anytime,player_shots_on_target,player_assists,player_goalie_saves_alternate,player_tackles_alternate,player_to_receive_card,player_to_receive_red_card`
- The `/events` endpoint is used first to map PDF fixtures to Odds API event IDs.
- The `/events/{eventId}/odds` endpoint is then used for the requested markets.
- Displayed team-market probabilities are consensus no-vig probabilities within each bookmaker market group, averaged across bookmakers. One-sided player-prop rows use implied probability from the best listed decimal price. Best decimal odds are the maximum listed price across returned bookmakers.

Quota headers observed:

- events call cost 0 credits; remaining 278
- Switzerland vs Canada: cost 12 credits; remaining 266
- Bosnia & Herzegovina vs Qatar: cost 12 credits; remaining 254
- Scotland vs Brazil: cost 12 credits; remaining 242
- Morocco vs Haiti: cost 12 credits; remaining 230
- South Africa vs South Korea: cost 12 credits; remaining 218
- Czechia vs Mexico: cost 12 credits; remaining 206
- Ecuador vs Germany: cost 12 credits; remaining 194
- Curacao vs Ivory Coast: cost 12 credits; remaining 182
- Tunisia vs Netherlands: cost 12 credits; remaining 170
- Japan vs Sweden: cost 12 credits; remaining 158
- Paraguay vs Australia: cost 12 credits; remaining 146
- Turkey vs USA: cost 12 credits; remaining 134
- Norway vs France: cost 10 credits; remaining 124
- Senegal vs Iraq: cost 10 credits; remaining 114
- Uruguay vs Spain: cost 12 credits; remaining 102
- Cape Verde vs Saudi Arabia: cost 9 credits; remaining 93
- Egypt vs Iran: cost 12 credits; remaining 81
- New Zealand vs Belgium: cost 12 credits; remaining 69
- Croatia vs Ghana: cost 9 credits; remaining 60
- Panama vs England: cost 9 credits; remaining 51
- Colombia vs Portugal: cost 9 credits; remaining 42
- DR Congo vs Uzbekistan: cost 9 credits; remaining 33

References:

- The Odds API docs: https://the-odds-api.com/liveapi/guides/v4/
- The Odds API betting markets: https://the-odds-api.com/sports-odds-data/betting-markets.html
- The Odds API sport keys: https://the-odds-api.com/sports-odds-data/sports-apis.html
