# Agents

Before doing odds, fixtures, or team recommendations, read:

- `update_script_for_new_round.md` for changing the hard-coded fixture list.
- `odds_api_runbook.md` for Odds API, quota, probability, lineup, and cascade gotchas.

Key points: update `FIXTURES` in `fetch_fifa_fantasy_odds.py`, probe Odds API markets before spending quota, use bundled Python, verify fixture counts, use official FIFA JSON for prices when available, and always include lineup/rotation plus cascade logic for FIFA Fantasy squads.

Keep round-specific inputs and outputs in dedicated folders such as `round_3/` and `round_of_16/`; keep reusable scripts, runbooks, and general rules at the root.
