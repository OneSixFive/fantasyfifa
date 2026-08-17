# Odds API Runbook For Future Rounds

Use this before touching odds, fixtures, or team recommendations.

## Start Here

1. Read the current rules PDF and fixtures PDF. Do not assume the old Round 3 fixture list is still valid.
2. Update `FIXTURES` in `fetch_fifa_fantasy_odds.py` for the new round.
3. Run the fetcher only after checking quota and markets.

```bash
THE_ODDS_API_KEY=... /Users/dima/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 fetch_fifa_fantasy_odds.py --regions us --include-player-props
```

If player props are not needed, use the cheaper team-market run:

```bash
THE_ODDS_API_KEY=... /Users/dima/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 fetch_fifa_fantasy_odds.py --regions eu
```

## Non-Obvious Things

- The fixture PDF can lie. Round 3 said 24 fixtures but listed only 22. Count the actual table rows and mention any mismatch in the output.
- The Odds API event times are UTC. The fixture PDF times were treated as display/PDF times for matching, but the final Markdown labels them as `PDF kickoff` to avoid pretending the timezone is certain.
- Use the bundled Python runtime when possible. Local system Python previously hit TLS certificate errors and older Python lacked `zoneinfo`.
- Event matching needs team aliases. Examples already handled: `Czech Republic` vs `Czechia`, `Curaçao` vs `Curacao`, `United States` vs `USA`, `DR Congo` variants, and `Ivory Coast` variants.
- The `/events` call cost 0 credits in the previous run. Per-event odds calls cost credits based on requested market count.
- A full US player-prop run over 22 fixtures was expensive and left only 33 credits. Probe one event first before spending quota.
- US region exposed the useful player props. EU had better/more team books but no useful player-prop coverage in the prior run.
- `team_totals` opponent Under 0.5 is the best clean-sheet proxy. `btts` No is only a fallback because it does not say which team keeps the clean sheet.
- Some player markets are one-sided. Do not no-vig normalize a one-outcome player market to 100%. Use implied probability from decimal odds for one-sided rows.
- Team-market probabilities in the generated file are no-vig consensus probabilities. Player-prop rows are best-price implied probabilities unless the market has real two-sided outcomes.
- Player props can contain odd/provisional names and rotation traps. Always sanity-check against lineups before recommending a squad.
- Official FIFA Fantasy prices/player metadata are available from the app JSON, currently `https://play.fifa.com/json/fantasy/players.json`; join with `squads.json` and `rounds.json` when you need team names and kickoff context. Do not guess `/api/fantasy/players.json`; it 404s.
- Round 3 rotation matters more than raw odds. Favorites that have already qualified may rotate; teams needing a result are safer for minutes.
- FIFA Fantasy manual substitutions cancel auto-subs. Squad recommendations must include a cascade plan, not just a best XV.
- Cascade principle: start earlier players and keep later players as rescue options, while preserving valid formations. Never leave yourself unable to maintain minimum 3 DEF / 2 MID / 1 FWD.
- Captaincy should also cascade by kickoff time. Pick an early high-upside captain, then switch only if the score is below the threshold.

## Market Mapping

| Fantasy signal | Useful Odds API market |
|---|---|
| Clean sheet | `team_totals`, `alternate_team_totals`, fallback `btts` |
| Team goal environment | `totals`, `team_totals` |
| Team win strength | `h2h` |
| Qualification/booster | `to_qualify` |
| Goals | `player_goal_scorer_anytime`, `player_goals`, alternates |
| Shots on target | `player_shots_on_target`, alternates |
| Assists | `player_assists`, alternates |
| GK saves | `player_goalie_saves_alternate` |
| MID tackles | `player_tackles_alternate` |
| Card risk | `player_to_receive_card`, `player_to_receive_red_card` |

## Quota-Safe Workflow

1. Fetch `/events` first and confirm all fixtures match.
2. Probe one representative event for available markets:

```bash
curl -sS -D /tmp/odds_headers.txt -o /tmp/odds_markets.json \
  'https://api.the-odds-api.com/v4/sports/soccer_fifa_world_cup/events/EVENT_ID/markets?apiKey=KEY&regions=us'
```

3. Inspect `x-requests-remaining`, `x-requests-last`, and market keys before a full run.
4. If quota is low, run team markets only, then manually use public lineup info for player picks.

## Recommendation Checklist

- Confirm roster rules from the current rules PDF: squad size, position counts, max players per nation, transfer/captain rules.
- Check exact FIFA player positions and prices in the app JSON or a reliable current source. For Round of 16, use `round_of_16/round_of_16_player_prices_official_fifa.md` first.
- Use odds for fixture difficulty and player upside, not as a complete projection model.
- Add lineup confidence: confirmed XI beats any model. Predicted XI should be marked as risk.
- Respect the max-per-nation constraint.
- Build the bench around cascade order:
  - second GK must play after the starting GK;
  - defender subs should play after early defenders;
  - one flexible MID/FWD late sub is useful;
  - do not bench late premiums unless they are true rescue slots.
- Include captain thresholds and fallback order.
- Mention caveats explicitly: missing prices, fixture PDF mismatches, rotation, and low bookmaker count on some props.

## Files In This Workspace

- `fetch_fifa_fantasy_odds.py` - fetcher/generator; update fixtures here for the next round.
- `round_3/round_3_fifa_fantasy_odds.md` - prior generated odds report.
- `round_3/round_3_best_team.md` - prior recommendation example with cascade logic.
- `fifa_fantasy_2026_guidelines.pdf` - rules source used previously.
- `round_3/world_cup_round_3_fixtures.pdf` - prior fixtures source.
- `round_of_16/` - placeholder for the next round's fixtures, generated odds, and recommendations.
