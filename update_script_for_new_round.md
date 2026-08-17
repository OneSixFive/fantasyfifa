# Update Script For A New Round

The fetcher is reusable, but `FIXTURES` in `fetch_fifa_fantasy_odds.py` is hard-coded to the prior round. Update that list before fetching new odds.

## Steps

1. Read the new fixtures source and extract every match: group/round, kickoff time, date, home team, away team.
2. Replace the `FIXTURES = [...]` block in `fetch_fifa_fantasy_odds.py`.
3. Keep the format exactly:

```python
Fixture("ROUND_OR_GROUP", "HH:MM", "YYYY-MM-DD", "Home Team", "Away Team")
```

4. Add or adjust aliases in `ALIASES` if The Odds API names a team differently from the fixture source.
5. Set `--fixture-timezone` only if the fixture source clearly uses a known timezone. Otherwise keep labels cautious and verify event matching by team/date.
6. Run a syntax check:

```bash
python3 -m py_compile fetch_fifa_fantasy_odds.py
```

7. Probe events/markets before a full odds run, especially if quota is low.
8. Run the fetcher and inspect the generated odds Markdown for:
   - every fixture matched to an Odds API event;
   - no obvious swapped teams or wrong dates;
   - quota remaining;
   - player props showing sane probabilities, not accidental 100% rows.

## Commands

Team markets only:

```bash
THE_ODDS_API_KEY=... /Users/dima/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 fetch_fifa_fantasy_odds.py --regions eu --output ROUND_FOLDER/ROUND_fifa_fantasy_odds.md
```

Team markets plus player props:

```bash
THE_ODDS_API_KEY=... /Users/dima/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 fetch_fifa_fantasy_odds.py --regions us --include-player-props --output ROUND_FOLDER/ROUND_fifa_fantasy_odds.md
```

## Do Not Forget

- The script does not currently parse fixtures from PDF automatically.
- The old `FIXTURES` block is not a template to leave in place; replace it for the new round.
- Put new round inputs/outputs in the matching round folder, for example `round_of_16/`.
- If the fixture source claims a different count than the table actually lists, trust the extracted match rows and document the mismatch.
- For future maintainability, the best refactor is to make the script accept `fixtures.csv` or `fixtures.json` instead of editing Python code.
