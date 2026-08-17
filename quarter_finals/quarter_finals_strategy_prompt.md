# Prompt: Quarter-Finals Remaining-Tournament Strategy

I am playing FIFA World Cup Fantasy.

Current time: **9 July 2026, 17:35 Stockholm/CEST time**.

The **Quarter-finals start today**. Your task is to determine the best expected-value strategy for the remaining stretch of the World Cup, starting from my current squad state.

## Local Files To Use

- Current squad: `quarter_finals/starting_point_fantasy_squad_quarter_finals.md`
- Fixtures: `quarter_finals/world_cup_2026_quarter_finals_fixtures.md`
- Odds report: `quarter_finals/quarter_finals_fifa_fantasy_odds.md`
- Official price reference: `quarter_finals/quarter_finals_player_prices_official_fifa.md`
- Current lineup/status snapshot: `quarter_finals/quarter_finals_current_status_2026-07-09_1735_CEST.md`
- Rules PDF: `fifa_fantasy_2026_guidelines.pdf`
- Agent/runbook notes: `AGENTS.md`, `odds_api_runbook.md`

## Confirmed Inputs And Constraints

- Boosters available: **Maximum Captain**, **12th Man**.
- Boosters unavailable: **Wildcard**, **Qualification Booster**, **Clean Sheet Shield**.
- At most one booster can be active in a round.
- Recommend activating a booster for Quarter-finals only if it is optimal versus saving it for Semi-finals/Final; if no booster should be activated, explicitly say so.
- Default risk profile: **protect rank**.
- Also provide one separate **chasing rank** alternative.
- Free transfers before Quarter-finals: **4**.
- Future free transfers: **5 before Semi-finals, 6 before Final**.
- Extra transfers cost **-3 points each**.
- I am willing to take hits when the expected value after the -3 penalty is positive and the move improves the remaining-tournament path.
- Knockout budget is **$105m** unless the FIFA app/current source proves otherwise.
- Current squad official cost is **$104.8m**, leaving **$0.2m** in the bank.
- Vinicius Junior and Matt Freese are officially marked **eliminated** in the FIFA player feed.
- Ismael Saibari is still marked `playing` in the FIFA player feed, but current injury/lineup sources say he is **out for France vs Morocco**; treat him as unavailable unless the official lineup unexpectedly contradicts this.
- Bradley Barcola is a disputed France starter: some current sources predict Desire Doue instead. Use the official France XI before lock if available.
- Current starting squad may include eliminated/dead/unavailable assets; treat those as urgent transfer candidates.

## Web-Verified Rule Notes From Earlier Rounds

- **Maximum Captain:** automatically doubles the highest-scoring player in the starting XI for the round.
- **12th Man:** adds one extra scoring player who is not already in the squad; budget and country limits do not apply; the player cannot be captained, transferred, or substituted.
- **Transfer allocation:** 4 free transfers before Quarter-finals, 5 before Semi-finals, 6 before Final.
- **Extra transfers:** -3 points each.

## Web Verification Required

Before finalizing, use current web sources where needed to verify:

- first read the timestamped local status snapshot above;
- official starting XIs, especially France vs Morocco before the opening lock;
- injuries, suspensions, and rotation risk;
- exact player prices for transfer candidates not in the official local price sheet;
- latest FIFA Fantasy booster definitions if any conflict appears;
- transfer/free-transfer rules if any conflict appears.

Use confirmed lineups when available. Where confirmed lineups are not yet available, mark lineup confidence and provide a 60-minutes-before-kickoff checklist.

## Rules To Apply

Build under official FIFA Fantasy rules, including:

- player prices;
- squad size: 2 GK, 5 DEF, 5 MID, 3 FWD;
- valid formations;
- captain and vice-captain legality;
- manual substitutions;
- automatic substitutions being disabled after manual changes;
- transfer rules, free transfers, rollovers, and points hits;
- booster/chip rules;
- country limits;
- match lock rules;
- maximum players from one national team.

## Betting Markets Requirement

Base recommendations on relevant betting-market odds. Use the local odds report first, especially:

- `h2h` for match strength;
- `to_qualify` for future-path and survival value;
- `team_totals` / `alternate_team_totals` for clean-sheet proxy;
- `totals` and `team_totals` for goal environment;
- player goals, shots on target, assists, saves, tackles, and card-risk props where available.

Do not simply pick the best players for the next fixture. Treat this as a multi-period optimization problem with state carried forward through Semi-finals and Final.

## Optimization Objective

Maximize total expected points over the remaining tournament, net of transfer hits, while respecting the selected risk profile.

For the **protect-rank squad**, prefer:

- high minutes security;
- strong qualification probability;
- lower structural fragility;
- fewer unnecessary hits;
- players with multiple routes to points;
- avoid overexposure to one 50/50 match;
- maintain a clean transfer path into Semi-finals.

For the **chasing-rank alternative**, allow:

- more differentials;
- calculated negative correlation if upside justifies it;
- one or more positive-EV hits;
- higher ceiling booster timing;
- more aggressive 12th Man or Maximum Captain timing.

## Quarter-Final Cascade Context

Kickoff order:

1. France vs Morocco - Jul 9, 22:00 CEST
2. Spain vs Belgium - Jul 10, 21:00 CEST
3. Norway vs England - Jul 11, 23:00 CEST
4. Argentina vs Switzerland - Jul 12, 03:00 CEST

Structural implications:

- France/Morocco players are first-window assets. Start them if selected; they cannot be useful late bench insurance.
- Argentina/Switzerland players are final-window assets. They are the best manual-substitution and captaincy-insurance pieces.
- Bench players should generally play later than the starters they are intended to replace.
- Preserve valid formations during every intended manual substitution.

## Deliverables

Provide:

1. Recommended transfer moves from my current squad, including hits and net expected-value rationale.
2. Optimal 15-man squad for the protect-rank build.
3. Optimal starting XI.
4. Bench order.
5. Captain.
6. Vice-captain.
7. Booster recommendation for Quarter-finals, including whether to activate exactly one available booster or save both boosters, plus projected booster plan for Semi-finals/Final.
8. Manual substitution plan throughout Quarter-finals.
9. Captaincy switch sequence throughout Quarter-finals.
10. Expected transfer path for Semi-finals and Final.
11. Contingency plan if key teams are eliminated.
12. One concise chasing-rank alternative squad/transfer plan.

## Structural Sanity Check

Before finalizing, explicitly verify:

### Goalkeepers

- Are the two goalkeepers scheduled at useful different kickoff times?
- Are they avoiding being selected from the same match unless there is a compelling reason?
- Does the later goalkeeper actually work as manual-substitution insurance?

### Defenders

- Are defender kickoff times arranged to maximize manual-substitution flexibility?
- Are defenders selected from teams with strong clean-sheet and/or qualification odds?
- Is early France defensive exposure balanced against the loss of late bench flexibility?

### Midfielders And Forwards

- Are high-upside players with later kickoffs positioned to be effective manual-substitution options?
- Are early players good enough to justify starting, or should they be avoided because they cannot be used as insurance?
- Does the bench order avoid players blocking one another?

### Bench

- Is the proposed bench legal?
- Does the bench order actually work under FIFA Fantasy substitution rules?
- Can every intended substitution be executed while preserving a valid formation?

### Captaincy

- Are both captain and vice-captain legal?
- Is the vice-captain actually useful under the rules, given that manual changes cancel automatic vice-captain fallback?
- Does the captaincy switch ladder follow kickoff order?
- If using Maximum Captain, is the starting XI built to maximize the booster rather than leaving high-ceiling players on the bench?

### 12th Man

- If using 12th Man, is the chosen player not already in the squad?
- Is the player from a high-upside/high-progression team?
- Is this better than saving 12th Man for Semi-finals or Final?
- Does the selected 12th Man avoid wasting a scarce normal squad slot or country-limit slot?

### Formation

- Is this genuinely the best formation based on both expected points and manual-substitution flexibility?
- Explain why the formation is preferred over 3-4-3, 3-5-2, 4-3-3, etc.

### Correlation

- Am I unnecessarily starting attackers against my own goalkeeper or defenders?
- If yes, is the expected value high enough to justify the negative correlation?

### Exposure

- Am I over-invested in one country, one weak team, one poor fixture, or one match environment?
- Does exposure remain structurally sound for Semi-finals and Final?

### Country Limits

- Does the squad satisfy all country-cap restrictions now?
- Does it remain manageable if favorites advance?

### Transfer Path

- Does the squad have an efficient Semi-final/Final transfer path without avoidable hits?
- Which players are intended as holds across multiple rounds?
- Which players are one-round punts?

### Rotation And Lineups

- Are any players at meaningful risk of being benched/rested?
- What is the contingency if a selected player is absent from the confirmed XI?
- Specifically address Saibari, Barcola/Doue, France fullbacks, Belgium attackers, England fullbacks, and Argentina defensive selection.

### Budget

- Show total squad cost and money in the bank.
- If money is intentionally left in the bank, explain why.

## Penalize Structural Weaknesses

Reduce the rating of any squad that creates avoidable structural problems, including:

- goalkeeper pairs from the same match;
- poor kickoff sequencing for manual substitutions;
- illegal or ineffective vice-captain choices;
- unusable bench order;
- excessive exposure to heavy underdogs;
- unnecessary negative correlation;
- overuse of short-term picks that damage the Semi-final/Final path;
- taking hits without positive expected value after the -3 penalty;
- no contingency for unconfirmed lineups;
- using 12th Man on a player already in the squad;
- using Maximum Captain while benching too much ceiling.

## Final Output Format

Use concise tables where useful. Lead with the actionable recommendation, then explain assumptions and structural checks.

End with:

- confidence level;
- top three assumptions that could change the answer;
- exact lineup checks to perform before each kickoff window.

## Source URLs For The Optimizer

- FIFA Fantasy help: https://play.fifa.com/fantasy/help
- Official FIFA player feed used by the app: https://play.fifa.com/json/fantasy/players.json
- Official FIFA rounds feed used by the app: https://play.fifa.com/json/fantasy/rounds.json
- RotoWire World Cup lineups: https://www.rotowire.com/soccer/lineups.php?league=WOC
- The Odds API docs: https://the-odds-api.com/liveapi/guides/v4/
