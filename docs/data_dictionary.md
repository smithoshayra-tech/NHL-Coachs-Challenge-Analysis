# Data dictionary: data/challenges.csv
One row per video review challenge stoppage.

| Column | Meaning |
|---|---|
| challenge_id | Row ID created by the pipeline |
| season, stage, game_id, game_date | Game identifiers |
| home, away | Team codes |
| period, period_seconds, game_seconds | When play stopped (seconds elapsed) |
| initiator | Home coach, Visiting coach or League, decoded from the feed code |
| team | Challenging team; blank for League |
| challenge_type | Offside, Goaltender interference, Missed stoppage, Puck over glass |
| feed_code | Original code from the feed |
| code_only_in_secondary | True if the code appears only in secondaryReason |
| goal_on_record | A goal is recorded at the same game second |
| failed_penalty | An unsuccessful-challenge penalty is recorded at the same second |
| outcome | Derived. Coach: Unsuccessful if failed_penalty, otherwise Successful. League: not coded |
| pen_team_matches | The penalty was given to the challenging team |
| goal_against_on_penalty | Opponent scored during the penalty window |
| penalty_minutes | 2 or 4 for failed challenges |
