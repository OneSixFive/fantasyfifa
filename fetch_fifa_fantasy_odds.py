#!/usr/bin/env python3
"""Fetch FIFA Fantasy-relevant odds from The Odds API and write Markdown."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from statistics import mean
from typing import Any

try:
    from zoneinfo import ZoneInfo
except ModuleNotFoundError:  # macOS system Python can be older than 3.9.
    ZoneInfo = None  # type: ignore[assignment]


API_BASE = "https://api.the-odds-api.com/v4"
SPORT = "soccer_fifa_world_cup"
ROUND_NAME = "Semi-finals"
FIXTURE_SOURCE = "semi_finals/world_cup_2026_semi_finals_fixtures.md"

TEAM_MARKETS = [
    "h2h",
    "to_qualify",
    "totals",
    "btts",
    "team_totals",
    "alternate_team_totals",
]

PLAYER_PROP_MARKETS = [
    "player_goal_scorer_anytime",
    "player_shots_on_target",
    "player_assists",
    "player_goalie_saves_alternate",
    "player_tackles_alternate",
    "player_to_receive_card",
    "player_to_receive_red_card",
]

MARKET_NOTES = [
    ("Clean sheets", "GK/DEF +4, MID +1; GK/DEF lose points for goals conceded", "`team_totals` / `alternate_team_totals` opponent Under 0.5; `btts` No as weaker proxy"),
    ("Team attacking strength", "Goal and assist upside for attackers", "`team_totals`, `totals`, `h2h`"),
    ("Match win/progression strength", "Useful for captaincy and team stacking", "`h2h`"),
    ("Qualification", "Qualification Booster gives +2 to starters who progress", "`to_qualify`"),
    ("Goals", "GK +10, DEF +6, MID +5, FWD +4", "`player_goal_scorer_anytime` where available"),
    ("Shots on target", "MID/FWD +1 per shot on target", "`player_shots_on_target` where available"),
    ("Assists", "All positions +3", "`player_assists` where available"),
    ("Goalkeeper saves", "GK +1 every 3 saves", "`player_goalie_saves_alternate` where available"),
    ("Tackles", "MID +1 every 3 tackles", "`player_tackles_alternate` where available"),
    ("Cards", "Yellow -1, red -3", "`player_to_receive_card`, `player_to_receive_red_card` where available"),
]


@dataclass(frozen=True)
class Fixture:
    group: str
    local_time: str
    date: str
    home: str
    away: str

    def kickoff(self, tz_name: str) -> datetime:
        hour, minute = [int(part) for part in self.local_time.split(":")]
        year, month, day = [int(part) for part in self.date.split("-")]
        return datetime(year, month, day, hour, minute, tzinfo=tzinfo_for(tz_name))


FIXTURES = [
    Fixture("SF-101", "21:00", "2026-07-14", "France", "Spain"),
    Fixture("SF-102", "21:00", "2026-07-15", "England", "Argentina"),
]


def tzinfo_for(tz_name: str):
    if ZoneInfo is not None:
        return ZoneInfo(tz_name)
    if tz_name in {"Europe/Stockholm", "Europe/Amsterdam"}:
        return timezone(timedelta(hours=2), "CEST")
    if tz_name.upper() == "UTC":
        return timezone.utc
    raise RuntimeError(f"Python zoneinfo is unavailable; use --fixture-timezone UTC or Europe/Stockholm, not {tz_name!r}")


ALIASES = {
    "bosnia and herzegovina": "bosnia herzegovina",
    "bosnia herzegovina": "bosnia herzegovina",
    "cote d ivoire": "ivory coast",
    "cote divoire": "ivory coast",
    "ivory coast": "ivory coast",
    "curacao": "curacao",
    "czech republic": "czechia",
    "czechia": "czechia",
    "democratic republic of congo": "dr congo",
    "congo dr": "dr congo",
    "dr congo": "dr congo",
    "united states": "usa",
    "united states of america": "usa",
    "usa": "usa",
}


def canonical_team(name: str) -> str:
    text = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii")
    text = text.lower().replace("&", " and ")
    text = re.sub(r"[^a-z0-9]+", " ", text).strip()
    text = re.sub(r"\s+", " ", text)
    return ALIASES.get(text, text)


def request_json(path: str, params: dict[str, str]) -> tuple[Any, dict[str, str]]:
    url = f"{API_BASE}{path}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "fantasy-fifa-odds/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            headers = {k.lower(): v for k, v in resp.headers.items()}
            return json.loads(resp.read().decode("utf-8")), headers
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} from The Odds API for {path}: {body}") from exc


def event_window(tz_name: str) -> tuple[str, str]:
    kickoffs = [fixture.kickoff(tz_name).astimezone(timezone.utc) for fixture in FIXTURES]
    start = min(kickoffs) - timedelta(hours=8)
    end = max(kickoffs) + timedelta(hours=8)
    return start.isoformat().replace("+00:00", "Z"), end.isoformat().replace("+00:00", "Z")


def find_event(fixture: Fixture, events: list[dict[str, Any]], tz_name: str) -> dict[str, Any] | None:
    target_teams = {canonical_team(fixture.home), canonical_team(fixture.away)}
    target_time = fixture.kickoff(tz_name).astimezone(timezone.utc)
    best: tuple[float, dict[str, Any]] | None = None
    for event in events:
        event_teams = {canonical_team(event.get("home_team", "")), canonical_team(event.get("away_team", ""))}
        if event_teams != target_teams:
            continue
        event_time = datetime.fromisoformat(event["commence_time"].replace("Z", "+00:00"))
        delta_hours = abs((event_time - target_time).total_seconds()) / 3600
        if delta_hours <= 12 and (best is None or delta_hours < best[0]):
            best = (delta_hours, event)
    return best[1] if best else None


def implied_probability(price: float) -> float:
    if price <= 1:
        return 0.0
    return 1.0 / price


def outcome_group(market_key: str, outcome: dict[str, Any]) -> tuple[Any, ...]:
    point = outcome.get("point")
    desc = outcome.get("description")
    if market_key in {"h2h", "h2h_3_way", "btts"}:
        return (market_key,)
    if market_key in {"totals", "alternate_totals"}:
        return (market_key, point)
    if market_key in {"team_totals", "alternate_team_totals"}:
        return (market_key, desc, point)
    return (market_key, desc, point)


def flatten_markets(event_odds: dict[str, Any]) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    group_sums: dict[tuple[Any, ...], float] = defaultdict(float)
    group_names: dict[tuple[Any, ...], set[str]] = defaultdict(set)
    for bookmaker in event_odds.get("bookmakers", []):
        for market in bookmaker.get("markets", []):
            market_key = market.get("key")
            for outcome in market.get("outcomes", []):
                try:
                    price = float(outcome["price"])
                except (KeyError, TypeError, ValueError):
                    continue
                record = {
                    "bookmaker": bookmaker.get("title", bookmaker.get("key", "")),
                    "market": market_key,
                    "last_update": market.get("last_update", ""),
                    "name": outcome.get("name", ""),
                    "description": outcome.get("description", ""),
                    "point": outcome.get("point"),
                    "price": price,
                    "raw_prob": implied_probability(price),
                }
                group_key = (record["bookmaker"],) + outcome_group(market_key, outcome)
                record["_group_key"] = group_key
                group_sums[group_key] += record["raw_prob"]
                group_names[group_key].add(str(record["name"]).lower())
                records.append(record)
    for record in records:
        denom = group_sums.get(record["_group_key"], 0.0)
        names = group_names.get(record["_group_key"], set())
        if denom and len(names) > 1:
            record["norm_prob"] = record["raw_prob"] / denom
        else:
            record["norm_prob"] = record["raw_prob"]
    return records


def aggregate(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[Any, ...], list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        key = (record["market"], record["description"], record["name"], record["point"])
        grouped[key].append(record)

    rows = []
    for (market, desc, name, point), items in grouped.items():
        rows.append({
            "market": market,
            "description": desc,
            "name": name,
            "point": point,
            "books": len({item["bookmaker"] for item in items}),
            "avg_prob": mean(item["norm_prob"] for item in items),
            "best_price": max(item["price"] for item in items),
        })
    return sorted(rows, key=lambda row: (row["market"], -row["avg_prob"], row["description"], str(row["point"])))


def fmt_pct(value: float | None) -> str:
    return "-" if value is None else f"{value * 100:.1f}%"


def fmt_price(value: float | None) -> str:
    return "-" if value is None else f"{value:.2f}"


def find_agg(rows: list[dict[str, Any]], market: str, name: str | None = None, point: float | None = None, description: str | None = None) -> dict[str, Any] | None:
    candidates = [row for row in rows if row["market"] == market]
    if name is not None:
        candidates = [row for row in candidates if canonical_team(str(row["name"])) == canonical_team(name) or str(row["name"]).lower() == name.lower()]
    if point is not None:
        candidates = [row for row in candidates if row["point"] is not None and abs(float(row["point"]) - point) < 0.001]
    if description is not None:
        candidates = [row for row in candidates if canonical_team(str(row["description"])) == canonical_team(description)]
    if not candidates:
        return None
    return max(candidates, key=lambda row: row["books"])


def row_summary(row: dict[str, Any] | None) -> str:
    if not row:
        return "-"
    point = "" if row["point"] is None else f" {row['point']}"
    return f"{fmt_pct(row['avg_prob'])} ({fmt_price(row['best_price'])}, {row['books']} books{point})"


def top_player_rows(rows: list[dict[str, Any]], market: str, limit: int = 8) -> list[dict[str, Any]]:
    wanted = []
    for row in rows:
        if row["market"] != market:
            continue
        if row["name"].lower() not in {"yes", "over"}:
            continue
        wanted.append(row)
    return sorted(wanted, key=lambda row: (-row["avg_prob"], row["description"]))[:limit]


def write_markdown(
    path: str,
    *,
    api_status: str,
    tz_name: str,
    regions: str,
    markets: list[str],
    matched: dict[Fixture, dict[str, Any] | None],
    odds_by_fixture: dict[Fixture, dict[str, Any]],
    quota_notes: list[str],
) -> None:
    now = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    lines: list[str] = [
        f"# FIFA Fantasy {ROUND_NAME} Odds Tracker",
        "",
        f"Generated: {now}",
        "",
        "## Scope",
        "",
        f"- Fixtures: `{FIXTURE_SOURCE}` ({len(FIXTURES)} matches listed)",
        "- Fantasy rules: `fifa_fantasy_2026_guidelines.pdf`",
        f"- Odds source: The Odds API sport key `{SPORT}`",
        f"- Regions requested: `{regions}`",
        f"- Fixture timezone assumption for event matching: `{tz_name}`",
        f"- API status: {api_status}",
    ]
    lines += [
        "",
        "## Relevant Markets",
        "",
        "| Fantasy signal | Rule impact | Odds API market |",
        "|---|---:|---|",
    ]
    for signal, impact, market in MARKET_NOTES:
        lines.append(f"| {signal} | {impact} | {market} |")
    lines += [
        "",
        "Notes:",
        "",
        "- The Odds API does not expose an official fantasy-points market for FIFA Fantasy. This file maps betting markets to scoring signals from the rules PDF.",
        "- Clean-sheet odds are best approximated by opponent team total Under 0.5 when `team_totals` or `alternate_team_totals` is available. `btts` No is weaker because it only says both teams will not score, not which team keeps the clean sheet.",
        "- Soccer player props in The Odds API documentation are listed for EPL, Ligue 1, Bundesliga, Serie A, La Liga, and MLS with limited US bookmaker coverage, so World Cup player props may be sparse or absent.",
        "",
        "## Fixtures And Event Matching",
        "",
        "| Group | PDF kickoff | Fixture | Odds API event |",
        "|---|---:|---|---|",
    ]
    for fixture in FIXTURES:
        event = matched.get(fixture)
        kickoff = f"{fixture.date} {fixture.local_time}"
        if event:
            event_text = f"`{event['id']}` - {event.get('away_team')} at {event.get('home_team')} ({event.get('commence_time')})"
        else:
            event_text = "not matched"
        lines.append(f"| {fixture.group} | {kickoff} | {fixture.home} vs {fixture.away} | {event_text} |")

    if odds_by_fixture:
        favorite_rows = []
        qualification_rows = []
        clean_sheet_rows = []
        goal_env_rows = []
        for fixture, event_odds in odds_by_fixture.items():
            rows = aggregate(flatten_markets(event_odds))
            for team in [fixture.home, fixture.away]:
                h2h = find_agg(rows, "h2h", name=team)
                if h2h:
                    favorite_rows.append((team, f"{fixture.home} vs {fixture.away}", h2h))
                qualification = find_agg(rows, "to_qualify", name=team)
                if qualification:
                    qualification_rows.append((team, f"{fixture.home} vs {fixture.away}", qualification))
            over25 = find_agg(rows, "totals", name="Over", point=2.5)
            if over25:
                goal_env_rows.append((f"{fixture.home} vs {fixture.away}", over25))
            home_cs = find_agg(rows, "team_totals", name="Under", point=0.5, description=fixture.away) or find_agg(rows, "alternate_team_totals", name="Under", point=0.5, description=fixture.away)
            away_cs = find_agg(rows, "team_totals", name="Under", point=0.5, description=fixture.home) or find_agg(rows, "alternate_team_totals", name="Under", point=0.5, description=fixture.home)
            if home_cs:
                clean_sheet_rows.append((fixture.home, f"{fixture.home} vs {fixture.away}", home_cs))
            if away_cs:
                clean_sheet_rows.append((fixture.away, f"{fixture.home} vs {fixture.away}", away_cs))

        lines += [
            "",
            "## Quick Fantasy Angles",
            "",
            "Strongest match-result favorites:",
            "",
            "| Team | Fixture | Consensus probability | Best decimal | Books |",
            "|---|---|---:|---:|---:|",
        ]
        for team, fixture_text, row in sorted(favorite_rows, key=lambda item: item[2]["avg_prob"], reverse=True)[:10]:
            lines.append(f"| {team} | {fixture_text} | {fmt_pct(row['avg_prob'])} | {fmt_price(row['best_price'])} | {row['books']} |")
        lines += [
            "",
            "Best qualification probabilities:",
            "",
            "| Team | Fixture | Consensus probability | Best decimal | Books |",
            "|---|---|---:|---:|---:|",
        ]
        for team, fixture_text, row in sorted(qualification_rows, key=lambda item: item[2]["avg_prob"], reverse=True)[:10]:
            lines.append(f"| {team} | {fixture_text} | {fmt_pct(row['avg_prob'])} | {fmt_price(row['best_price'])} | {row['books']} |")
        lines += [
            "",
            "Best direct clean-sheet proxies from opponent Under 0.5 team totals:",
            "",
            "| Team | Fixture | Consensus probability | Best decimal | Books |",
            "|---|---|---:|---:|---:|",
        ]
        for team, fixture_text, row in sorted(clean_sheet_rows, key=lambda item: item[2]["avg_prob"], reverse=True)[:10]:
            lines.append(f"| {team} | {fixture_text} | {fmt_pct(row['avg_prob'])} | {fmt_price(row['best_price'])} | {row['books']} |")
        lines += [
            "",
            "Highest goal environments by Over 2.5:",
            "",
            "| Fixture | Consensus probability | Best decimal | Books |",
            "|---|---:|---:|---:|",
        ]
        for fixture_text, row in sorted(goal_env_rows, key=lambda item: item[1]["avg_prob"], reverse=True)[:10]:
            lines.append(f"| {fixture_text} | {fmt_pct(row['avg_prob'])} | {fmt_price(row['best_price'])} | {row['books']} |")

    lines += [
        "",
        "## Odds Summary",
        "",
    ]

    if not odds_by_fixture:
        lines += [
            "No live odds were fetched in this run.",
            "",
            "To fetch odds, set `THE_ODDS_API_KEY` and rerun:",
            "",
            "```bash",
            "THE_ODDS_API_KEY=your_key python3 fetch_fifa_fantasy_odds.py",
            "```",
            "",
            "For player props, use US-region books and opt in explicitly:",
            "",
            "```bash",
            "THE_ODDS_API_KEY=your_key python3 fetch_fifa_fantasy_odds.py --regions us --include-player-props",
            "```",
            "",
        ]
    else:
        for fixture in FIXTURES:
            event_odds = odds_by_fixture.get(fixture)
            if not event_odds:
                continue
            rows = aggregate(flatten_markets(event_odds))
            lines += [
                f"### {fixture.home} vs {fixture.away}",
                "",
                f"- Event: `{event_odds.get('id')}`",
                f"- API teams: {event_odds.get('away_team')} at {event_odds.get('home_team')}",
                f"- Commence time: {event_odds.get('commence_time')}",
                "",
                "| Signal | Home | Draw / shared | Away |",
                "|---|---:|---:|---:|",
            ]
            home_h2h = find_agg(rows, "h2h", name=fixture.home)
            away_h2h = find_agg(rows, "h2h", name=fixture.away)
            draw = next((row for row in rows if row["market"] == "h2h" and row["name"].lower() == "draw"), None)
            lines.append(f"| Match result | {row_summary(home_h2h)} | {row_summary(draw)} | {row_summary(away_h2h)} |")
            over25 = find_agg(rows, "totals", name="Over", point=2.5)
            under25 = find_agg(rows, "totals", name="Under", point=2.5)
            btts_yes = find_agg(rows, "btts", name="Yes")
            btts_no = find_agg(rows, "btts", name="No")
            lines.append(f"| Total goals 2.5 | {row_summary(over25)} | - | {row_summary(under25)} |")
            lines.append(f"| Both teams score | {row_summary(btts_yes)} | - | {row_summary(btts_no)} |")
            home_qualify = find_agg(rows, "to_qualify", name=fixture.home)
            away_qualify = find_agg(rows, "to_qualify", name=fixture.away)
            lines.append(f"| Qualification | {row_summary(home_qualify)} | - | {row_summary(away_qualify)} |")

            home_cs = find_agg(rows, "team_totals", name="Under", point=0.5, description=fixture.away) or find_agg(rows, "alternate_team_totals", name="Under", point=0.5, description=fixture.away)
            away_cs = find_agg(rows, "team_totals", name="Under", point=0.5, description=fixture.home) or find_agg(rows, "alternate_team_totals", name="Under", point=0.5, description=fixture.home)
            lines.append(f"| Clean-sheet proxy | {row_summary(home_cs)} | BTTS No: {row_summary(btts_no)} | {row_summary(away_cs)} |")
            lines.append("")

            player_sections = [
                ("Anytime goal scorers", "player_goal_scorer_anytime"),
                ("Shots on target", "player_shots_on_target"),
                ("Assists", "player_assists"),
                ("Goalkeeper saves", "player_goalie_saves_alternate"),
                ("Tackles", "player_tackles_alternate"),
                ("Card risk", "player_to_receive_card"),
                ("Red-card risk", "player_to_receive_red_card"),
            ]
            for title, market in player_sections:
                top_rows = top_player_rows(rows, market)
                if not top_rows:
                    continue
                lines += [
                    f"Top {title.lower()}:",
                    "",
                    "| Player | Outcome | Line | Probability | Best decimal | Books |",
                    "|---|---:|---:|---:|---:|---:|",
                ]
                for row in top_rows:
                    point = "-" if row["point"] is None else row["point"]
                    lines.append(f"| {row['description']} | {row['name']} | {point} | {fmt_pct(row['avg_prob'])} | {fmt_price(row['best_price'])} | {row['books']} |")
                lines.append("")

    lines += [
        "## API Details",
        "",
        f"- Markets requested: `{','.join(markets)}`",
        "- The `/events` endpoint is used first to map PDF fixtures to Odds API event IDs.",
        "- The `/events/{eventId}/odds` endpoint is then used for the requested markets.",
        "- Displayed team-market probabilities are consensus no-vig probabilities within each bookmaker market group, averaged across bookmakers. One-sided player-prop rows use implied probability from the best listed decimal price. Best decimal odds are the maximum listed price across returned bookmakers.",
    ]
    if quota_notes:
        lines += ["", "Quota headers observed:", ""]
        for note in quota_notes:
            lines.append(f"- {note}")
    lines += [
        "",
        "References:",
        "",
        "- The Odds API docs: https://the-odds-api.com/liveapi/guides/v4/",
        "- The Odds API betting markets: https://the-odds-api.com/sports-odds-data/betting-markets.html",
        "- The Odds API sport keys: https://the-odds-api.com/sports-odds-data/sports-apis.html",
        "",
    ]
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="semi_finals/semi_finals_fifa_fantasy_odds.md")
    parser.add_argument("--regions", default=os.environ.get("ODDS_API_REGIONS", "eu"))
    parser.add_argument("--fixture-timezone", default=os.environ.get("FIXTURE_TIMEZONE", "Europe/Amsterdam"))
    parser.add_argument("--api-key", default=os.environ.get("THE_ODDS_API_KEY") or os.environ.get("ODDS_API_KEY"))
    parser.add_argument("--include-player-props", action="store_true")
    parser.add_argument("--max-events", type=int, default=0, help="Limit event odds calls for testing. 0 means no limit.")
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    markets = TEAM_MARKETS + (PLAYER_PROP_MARKETS if args.include_player_props else [])
    matched: dict[Fixture, dict[str, Any] | None] = {fixture: None for fixture in FIXTURES}
    odds_by_fixture: dict[Fixture, dict[str, Any]] = {}
    quota_notes: list[str] = []

    if not args.api_key:
        write_markdown(
            args.output,
            api_status="not fetched - `THE_ODDS_API_KEY` or `ODDS_API_KEY` is not set",
            tz_name=args.fixture_timezone,
            regions=args.regions,
            markets=markets,
            matched=matched,
            odds_by_fixture=odds_by_fixture,
            quota_notes=quota_notes,
        )
        print(f"Wrote {args.output}; no API key was available.")
        return 0

    start, end = event_window(args.fixture_timezone)
    events, headers = request_json(f"/sports/{SPORT}/events", {
        "apiKey": args.api_key,
        "dateFormat": "iso",
        "commenceTimeFrom": start,
        "commenceTimeTo": end,
    })
    if headers.get("x-requests-last"):
        quota_notes.append(f"events call cost {headers.get('x-requests-last')} credits; remaining {headers.get('x-requests-remaining', '?')}")

    for fixture in FIXTURES:
        matched[fixture] = find_event(fixture, events, args.fixture_timezone)

    fetched = 0
    for fixture, event in matched.items():
        if not event:
            continue
        if args.max_events and fetched >= args.max_events:
            break
        event_odds, headers = request_json(f"/sports/{SPORT}/events/{event['id']}/odds", {
            "apiKey": args.api_key,
            "regions": args.regions,
            "markets": ",".join(markets),
            "dateFormat": "iso",
            "oddsFormat": "decimal",
        })
        odds_by_fixture[fixture] = event_odds
        fetched += 1
        if headers.get("x-requests-last"):
            quota_notes.append(
                f"{fixture.home} vs {fixture.away}: cost {headers.get('x-requests-last')} credits; remaining {headers.get('x-requests-remaining', '?')}"
            )

    write_markdown(
        args.output,
        api_status=f"fetched {len(odds_by_fixture)} matched events from The Odds API",
        tz_name=args.fixture_timezone,
        regions=args.regions,
        markets=markets,
        matched=matched,
        odds_by_fixture=odds_by_fixture,
        quota_notes=quota_notes,
    )
    print(f"Wrote {args.output}; fetched odds for {len(odds_by_fixture)} fixtures.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
