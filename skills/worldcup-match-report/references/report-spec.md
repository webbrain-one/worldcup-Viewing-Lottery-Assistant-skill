# World Cup Match Report Specification

## Data Collection Checklist

Search and record sources for:

- Fixture: competition, group or round, kickoff time in Beijing time and local time, venue, host city.
- Tournament context: group composition, advancement format, stakes of the match.
- Teams: FIFA ranking, World Cup history, recent form, coach and staff, style, notable stories.
- Head-to-head: official or reputable records, with date and competition.
- Full squad: every listed player for both teams, plus staff where available.
- Player profile fields: jersey number, Chinese name, English name, optional common alias, position, age, height, weight, club, RMB market value, status, photo URL, and short role note.
- Player photos: prefer official team/federation/club, TheSportsDB cutout, Transfermarkt portrait, ESPN, or reputable news. Use real current photos for all players; avoid flag placeholders unless no source can be found after a documented search.
- Odds: moneyline/win-draw-loss, handicap, totals, correct-score references if available. Note opening/current movement when available.
- Officiating: assigned referee, assignment confidence, referee recent style when reliably sourced, and tournament-to-date matches, fouls, yellow cards, red cards, and penalties through an explicit cutoff.
- Environment: stadium, surface, roof/open-air status, altitude when meaningful, local kickoff time, temperature, apparent temperature, humidity, wind, precipitation probability, travel, time-zone adjustment, and rest days.
- China Sports Lottery: fixed-bonus availability, deadline, handicap number, and play availability. If blocked or unavailable, explain that it was not verified.

## Source Priority

1. Official competition, federation, team, club, stadium, or lottery pages.
2. ESPN, FIFA, Transfermarkt, TheSportsDB, RotoWire, Opta-powered outlets, major sports media.
3. Reputable news outlets for injuries, coach comments, late squad changes, and off-field context.
4. Lower-confidence sources only as leads. Do not cite them for final facts unless corroborated.

## Data Normalization

- Convert all monetary values to RMB and label approximate values with `约`.
- Use Chinese official or common club names, such as 皇家马德里, 巴塞罗那, 巴黎圣日耳曼, 曼彻斯特联, 利物浦, 阿森纳.
- Use Chinese names for all people. Put English names in parentheses after the Chinese name where useful.
- Include common Chinese aliases only when widely used. If none, omit the field entirely.
- Keep dates explicit, for example `北京时间 2026 年 6 月 14 日 06:00`.
- For missing or uncertain fields, prefer `未核验` notes over guessing.

## PDF Structure

Follow this order:

1. `header.hero`: match title, metadata, team strip.
2. `.notice`: update date, exchange rate, lottery verification.
3. One-page conclusion: four concise metric cards plus verification tags.
4. Concentrated lottery decision: score thesis, no more than three selections, allocation, payout thresholds, cancellation conditions, and whole-budget-loss warning.
5. Referee and environment impact: evidence, directional score adjustment, confidence, and what would invalidate it.
6. Event background and team overview.
7. Predicted starters and tactics: one vertical combined pitch plus tactical implications.
8. Full parallel rosters: head coach and all players grouped by position.
9. Odds and probabilities: probability cards, odds table, plain-language rules, and line movement.
10. Risk section, sources, and footer.

## Parallel Roster Rules

- Match `assets/reference-mobile-roster-01.png` and `assets/reference-mobile-roster-02.png` conceptually.
- Use two equal-width pale team panels with a narrow center gutter.
- Show team flag or badge and team name at the top of each panel.
- Group entries by `主教练`, `前锋`, `中场`, `后卫`, and `守门员`.
- Each person row must show a real current avatar, bold Chinese name, and muted secondary text.
- Player rows must show `年龄 · 人民币身价` plus compact extended text for shirt number, position, height, weight, and Chinese club name. Do not move required details into a separate dense table.
- Keep the row compact enough to compare both teams at the same vertical position.
- Give the Chinese name, age/value line, and extended-details line distinct vertical spacing. Use a minimum player-row height and explicit line-height/row-gap so adjacent lines never touch or overlap; add roster pages instead of compressing text when space is insufficient.
- For PDF, do not use tabs, horizontal scrolling, hover states, modals, or hidden player details.

## Combined Pitch Rules

- Match `assets/reference-mobile-roster-03.png` conceptually.
- Use one tall green pitch with both teams facing each other from opposite halves.
- Show shirt or circular markers, jersey number, and short Chinese name.
- Place venue and forecast summary in a corner without covering players.
- Show formation labels and status legend.
- Place substitute rosters immediately after the pitch.

## Visual Rules

- Use stadium-green, deep navy, gold accent, and red risk accent. Avoid one-note purple, beige, or generic gradients.
- Keep cards to 8px radius except player-card modal, where a stronger collectible-card feel is acceptable.
- Use full-width sections with constrained inner content. Avoid nested cards.
- Mobile checks must cover: team strip alignment, parallel roster readability, budget plan cards, and no body horizontal overflow.

## Score-Impact Model

Build the score thesis in this order:

1. Establish a market baseline from de-vigged win/draw/loss, handicap, totals, and line movement.
2. Compare the match with the tournament-to-date scoring and officiating baseline.
3. Evaluate assigned-referee style only when reliably sourced.
4. Evaluate weather, venue, pitch, roof, local kickoff, travel, rest, and likely tempo.
5. Apply directional adjustments to favorite scoring, underdog scoring, total-goal range, and tail risk.
6. State the resulting central score path and one alternative path. Do not present false precision.

## Concentrated Betting Plan

Default budget: `100 元`, `每注 2 元`, total `50 注`.

Default concentrated format:

- Use no more than three selections and no more than two play types.
- Allocate approximately `55%-75%` to the strongest high-payout path.
- Allocate the remainder to one or two adjacent score or handicap paths.
- Prefer correct score and handicap when they express the score thesis better than low-return win/draw/loss.
- Do not include a selection merely to hedge or cover every scenario.
- If verified prices do not meet the stated threshold, recommend `不购买`.

Always include a pre-purchase check table:

- If China Sports Lottery shows a different handicap, explain which bets to keep or adjust.
- If official starters differ materially, explain which score bets to reduce.
- If fixed bonuses are too low or unsupported, recommend not forcing the bet.
- If weather, referee assignment, or tournament officiating pattern changes materially, explain how the score thesis changes.

## Verification Checklist

Before final:

- All required report sections exist.
- The concentrated lottery decision appears within the first three pages.
- Referee and environment factors explicitly modify or confirm the score thesis.
- No more than three betting selections are recommended unless the user explicitly asks for diversification.
- Every recommended selection includes a price threshold and cancellation condition.
- All player rows have real photos.
- Player names, age/value lines, and extended-details lines remain visually separated at rendered PDF size, with no text overlap.
- Roster is shown as two parallel position-grouped columns.
- Predicted starters are shown on one vertical combined pitch.
- No empty alias fields are visible.
- No nationality column is shown unless the user asks for it.
- All money values are RMB.
- Predictions are marked as inference.
- Sources open or are reputable enough to cite.
- PDF pages render without clipping, unreadable text, blank areas, or broken images.
- Temporary preview servers and test artifacts are cleaned up.
