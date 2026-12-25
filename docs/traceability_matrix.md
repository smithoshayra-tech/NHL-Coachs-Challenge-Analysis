# Traceability matrix

Each requirement, its source, where it is built and the tests that check it. [Download the Excel version](traceability_matrix.xlsx).

| Req ID | Requirement | Rulebook | Design element | Test cases | Status |
|---|---|---|---|---|---|
| BR-01 | A coach cannot start a review in the final minute of the 3rd period or in overtime. | 38.3, 38.6 | lateWindow() block | TC-01, TC-02, TC-03, TC-17 | Pass |
| BR-02 | A League review outside that window is allowed but flagged for confirmation. | 38.3 | Warning message | TC-04 | Pass |
| BR-03 | Challenge type is limited to the four reviewable situations. | 38.1, 38.2 | Type drop-down and check | TC-05 | Pass |
| BR-04 | Each type is only valid with a matching on-ice call. | 38.2 | On-ice call check | TC-06, TC-07, TC-08 | Pass |
| BR-05 | A team has at most one review per stoppage. | 38.4 | Duplicate check | TC-09 | Pass |
| BR-06 | Game, team, on-ice call and ruling are required before saving. | 38.5, 38.7 | Required-field check | TC-10 | Pass |
| BR-07 | Clock time must fit the period and game type. | Rule 38 context; OT length is a game rule | Time range check | TC-11, TC-12 | Pass |
| BR-08 | A failed coach challenge gets 2 minutes; a later one by the same team in that game gets 4. | 38.8 | penaltyFor() | TC-13, TC-14, TC-15, TC-16 | Pass |
| BR-09 | Saved reviews can be exported for reporting. | Project need | CSV export | TC-18 | Pass |
| BR-10 | History can be filtered by season, type and team. | Project need | History view | TC-19, TC-20, TC-21 | Pass |
