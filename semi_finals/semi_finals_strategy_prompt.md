# Prompt: Semi-Finals Remaining-Tournament Strategy

I am playing FIFA World Cup Fantasy.

Current time: **14 July 2026, 14:15 CEST / Zagreb time**.

The **Semi-finals start today**. Your task is to determine the best expected-value strategy for the remaining stretch of the World Cup, starting from my current squad state.

## Local Files To Use

- Current squad: `semi_finals/starting_point_fantasy_squad_semi_finals.md`
- Fixtures: `semi_finals/world_cup_2026_semi_finals_fixtures.md`
- Odds report: `semi_finals/semi_finals_fifa_fantasy_odds.md`
- Official price reference: `semi_finals/semi_finals_player_prices_official_fifa.md`
- Current lineup/status snapshot: `semi_finals/semi_finals_current_status_2026-07-14_1415_CEST.md`
- Rules PDF: `fifa_fantasy_2026_guidelines.pdf`
- Agent/runbook notes: `AGENTS.md`, `odds_api_runbook.md`

## Confirmed Inputs And Constraints

- Booster available: **Maximum Captain** only.
- Boosters unavailable: **Wildcard**, **Qualification Booster**, **Clean Sheet Shield**, **12th Man**.
- At most one booster can be active in a round.
- Recommend activating **Maximum Captain** for Semi-finals only if it is optimal versus saving it for the Final; if no booster should be activated, explicitly say so.
- Default risk profile: **protect rank**.
- Also provide one separate **chasing rank** alternative.
- Free transfers before Semi-finals: **5**.
- Future free transfers: **6 before Final**.
- Extra transfers cost **-3 points each**.
- I am willing to take hits when the expected value after the -3 penalty is positive and the move improves the Final path.
- Knockout budget is **$105m** unless the FIFA app/current source proves otherwise.
- Current squad official cost is **$104.4m**, leaving **$0.6m** in the bank.
- Mazraoui is officially marked **eliminated** in the FIFA player feed.
- Medina is playing in the official feed but is **not** in the current RotoWire predicted Argentina XI; treat him as a lineup-risk defender.
- Current starting squad may include eliminated/dead/bench-risk assets; treat those as urgent transfer candidates only when the move improves Semi-final and Final expected value.

## Web-Verified Rule Notes From Earlier Rounds

- **Maximum Captain:** automatically doubles the highest-scoring player in the starting XI for the round.
- **Transfer allocation:** 5 free transfers before Semi-finals, 6 before Final.
- **Extra transfers:** -3 points each.

## Web Verification Required

Before finalizing, use current web sources where needed to verify:

- first read the timestamped local status snapshot above;
- official starting XIs, especially France vs Spain before the opening lock;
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
- `to_qualify` for Final-path and survival value;
- `team_totals` / `alternate_team_totals` for clean-sheet proxy;
- `totals` and `team_totals` for goal environment;
- player goals, shots on target, assists, saves, tackles, and card-risk props where available.

Do not simply pick the best players for the next fixture. Treat this as a two-period optimization problem with state carried forward into the Final.

## Optimization Objective

Maximize total expected points over Semi-finals and Final, net of transfer hits, while respecting the selected risk profile.

For the **protect-rank squad**, prefer:

- high minutes security;
- strong qualification probability;
- lower structural fragility;
- fewer unnecessary hits;
- players with multiple routes to points;
- avoid overexposure to one side of a near-50/50 match;
- maintain a clean Final transfer path.

For the **chasing-rank alternative**, allow:

- more differentials;
- calculated negative correlation if upside justifies it;
- one or more positive-EV hits;
- higher ceiling Maximum Captain timing.

## Semi-Final Cascade Context

Kickoff order:

1. France vs Spain - Jul 14, 21:00 CEST
2. England vs Argentina - Jul 15, 21:00 CEST

Structural implications:

- France/Spain players are first-window assets. Start them if selected; they cannot be useful late bench insurance.
- England/Argentina players are final-window assets for this round. They are the best manual-substitution and captaincy-insurance pieces.
- Bench players should generally play later than the starters they are intended to replace.
- Preserve valid formations during every intended manual substitution.
- With only two matches, Maximum Captain may be more attractive if the starting XI can include all high-ceiling premiums.

## Deliverables

Provide:

1. Recommended transfer moves from my current squad, including hits and net expected-value rationale.
2. Optimal 15-man squad for the protect-rank build.
3. Optimal starting XI.
4. Bench order.
5. Captain.
6. Vice-captain.
7. Booster recommendation for Semi-finals: activate Maximum Captain or save for Final.
8. Manual substitution plan throughout Semi-finals.
9. Captaincy switch sequence if Maximum Captain is not activated.
10. Expected transfer path for the Final.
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
- Is early France/Spain defensive exposure balanced against the loss of late bench flexibility?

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

### Formation

- Is this genuinely the best formation based on both expected points and manual-substitution flexibility?
- Explain why the formation is preferred over 3-4-3, 3-5-2, 4-3-3, etc.

### Correlation

- Am I unnecessarily starting attackers against my own goalkeeper or defenders?
- If yes, is the expected value high enough to justify the negative correlation?

### Exposure

- Am I over-invested in one country, one weak team, one poor fixture, or one match environment?
- Does exposure remain structurally sound for the Final?

### Country Limits

- Does the squad satisfy all country-cap restrictions now?
- Does it remain manageable if favorites advance?

### Transfer Path

- Does the squad have an efficient Final transfer path without avoidable hits?
- Which players are intended as holds into the Final?
- Which players are one-round punts?

### Rotation And Lineups

- Are any players at meaningful risk of being benched/rested?
- What is the contingency if a selected player is absent from the confirmed XI?
- Specifically address Doue/Barcola, Tchouameni, Spain attacking midfield, Rice, Argentina formation, and Medina.

### Budget

- Show total squad cost and money in the bank.
- If money is intentionally left in the bank, explain why.

## Penalize Structural Weaknesses

Reduce the rating of any squad that creates avoidable structural problems, including:

- goalkeeper pairs from the same match;
- poor kickoff sequencing for manual substitutions;
- illegal or ineffective vice-captain choices;
- unusable bench order;
- excessive exposure to eliminated or bench-risk players;
- unnecessary negative correlation;
- overuse of short-term picks that damage the Final path;
- taking hits without positive expected value after the -3 penalty;
- no contingency for unconfirmed lineups;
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
