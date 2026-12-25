# Business requirements

Source for rules: NHL Official Rules 2026-27, Rule 38 (https://media.nhl.com/site/asset/public/ext/2026-27/2026-27Rules.pdf). This is an independent study. No NHL staff were interviewed.

## Problem
In the public play-by-play feed a review is a text code on a stoppage. There is no outcome field, the initiator and type are packed into one string, and 247 of 1,300 codes sit only in a secondary field. Reporting on reviews therefore needs cleaning rules first. Internal NHL systems are not public and may already solve this.

## Requirements
| ID | Requirement | Rule |
|---|---|---|
| BR-01 | A coach cannot start a review in the final minute of the 3rd period or in overtime. | 38.3, 38.6 |
| BR-02 | A League review outside that window is allowed but flagged for confirmation. | 38.3 |
| BR-03 | Challenge type is limited to the four reviewable situations. | 38.1, 38.2 |
| BR-04 | Each type is only valid with a matching on-ice call. | 38.2 |
| BR-05 | A team has at most one review per stoppage. | 38.4 |
| BR-06 | Game, team, on-ice call and ruling are required before saving. | 38.5, 38.7 |
| BR-07 | Clock time must fit the period and game type. | Rule 38 context; OT length is a game rule |
| BR-08 | A failed coach challenge gets 2 minutes; a later one by the same team in that game gets 4. | 38.8 |
| BR-09 | Saved reviews can be exported for reporting. | Project need |
| BR-10 | History can be filtered by season, type and team. | Project need |

## Questions I would take to stakeholders (not yet asked)
- Situation Room: what do you record during a review today, and where does it go next?
- Officiating: which checks would slow you down in a live stoppage?
- Hockey Operations: which review reports are built by hand?
- IT: which system owns the record, and who can correct it after the game?
- Communications: what must be ready for the published ruling?
