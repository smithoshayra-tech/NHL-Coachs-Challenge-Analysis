import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
# id, requirement, rule, design element, tests
R=[('BR-01','A coach cannot start a review in the final minute of the 3rd period or in overtime.','38.3, 38.6','lateWindow() block','TC-01, TC-02, TC-03, TC-17'),
('BR-02','A League review outside that window is allowed but flagged for confirmation.','38.3','Warning message','TC-04'),
('BR-03','Challenge type is limited to the four reviewable situations.','38.1, 38.2','Type drop-down and check','TC-05'),
('BR-04','Each type is only valid with a matching on-ice call.','38.2','On-ice call check','TC-06, TC-07, TC-08'),
('BR-05','A team has at most one review per stoppage.','38.4','Duplicate check','TC-09'),
('BR-06','Game, team, on-ice call and ruling are required before saving.','38.5, 38.7','Required-field check','TC-10'),
('BR-07','Clock time must fit the period and game type.','Rule 38 context; OT length is a game rule','Time range check','TC-11, TC-12'),
('BR-08','A failed coach challenge gets 2 minutes; a later one by the same team in that game gets 4.','38.8','penaltyFor()','TC-13, TC-14, TC-15, TC-16'),
('BR-09','Saved reviews can be exported for reporting.','Project need','CSV export','TC-18'),
('BR-10','History can be filtered by season, type and team.','Project need','History view','TC-19, TC-20, TC-21')]
md=["# Business requirements","","Source for rules: NHL Official Rules 2026-27, Rule 38 (https://media.nhl.com/site/asset/public/ext/2026-27/2026-27Rules.pdf). This is an independent study. No NHL staff were interviewed.","",
"## Problem","In the public play-by-play feed a review is a text code on a stoppage. There is no outcome field, the initiator and type are packed into one string, and 247 of 1,300 codes sit only in a secondary field. Reporting on reviews therefore needs cleaning rules first. Internal NHL systems are not public and may already solve this.","",
"## Requirements","| ID | Requirement | Rule |","|---|---|---|"]+[f"| {a} | {b} | {c} |" for a,b,c,_,_ in R]+["",
"## Questions I would take to stakeholders (not yet asked)","- Situation Room: what do you record during a review today, and where does it go next?","- Officiating: which checks would slow you down in a live stoppage?","- Hockey Operations: which review reports are built by hand?","- IT: which system owns the record, and who can correct it after the game?","- Communications: what must be ready for the published ruling?"]
open('docs/requirements.md','w').write('\n'.join(md)+'\n')
open('docs/data_dictionary.md','w').write("""# Data dictionary: data/challenges.csv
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
""")
open('docs/findings.md','w').write("""# Findings, limits and data quality

## Findings (coach challenges, 2021-22 through 2026-12-22)
- 1,202 coach challenges; 68% succeeded. League-started reviews: 98 (outcome not coded).
- Offside 89% of 569. Puck over glass 86% of 14 (small sample). Goaltender interference 49% of 533. Missed stoppage 47% of 86.
- 385 failed. The opponent scored during the penalty window after 70 of them.
- These are associations in public data. They do not say whether any one challenge was a good decision.

## Data quality
- Outcome is not a field; it is derived from the presence of a delay-of-game penalty.
- 247 codes appear only in secondaryReason.
- One record to query: CC-00076 (2021-12-31, EDM at NJD), marked successful for a missed stoppage although a goal remains on record.
- Three League reviews start 1 to 7 seconds before the final minute (games 2022020569, 2024020306, 2025020428).

## Checks against published rulings
A spot check of 8 sampled challenges is incomplete: 2 matched NHL.com pages, 2 matched on teams, type and result but the page date was not confirmed, and 4 were not matched. The derived outcome has not been verified row by row.

## Limits
- Public play-by-play only. No internal NHL data, process or interviews.
- Goaltender interference outcomes cannot be cross-checked with goals, because a challenge of a no-goal call reverses the pattern.
- The penalty rule replay (TC-16) shows the rule agrees with recorded penalties; only one repeat failure exists in the data.
""")
wb=openpyxl.Workbook(); ws=wb.active; ws.title='Traceability'
H=['Req ID','Requirement','Rulebook','Design element','Test cases','Status']; ws.append(H)
for i,r in enumerate(R,2):
    ws.append(list(r)); ws.cell(i,6,f'=IF(COUNTIFS(Tests!$B:$B,A{i},Tests!$D:$D,"FAIL")>0,"Fail",IF(COUNTIFS(Tests!$B:$B,A{i},Tests!$D:$D,"PASS")>0,"Pass","Not tested"))')
t=wb.create_sheet('Tests'); t.append(['Test','Req ID','Type','Result (from tests/results_*.txt)'])
import re
out=open('tests/results_rules.txt').read()+open('tests/results_ui.txt').read()
for a,*_,tests in R:
    for tc in tests.split(', '):
        ok=re.search(rf'(✔|PASS) {tc} ',out); t.append([tc,a,'Unit' if int(tc[3:])<16 else ('Data replay' if tc=='TC-16' else 'Browser'),'PASS' if ok else 'FAIL'])
n=len(R)+3; ws.cell(n,1,'Requirements passing'); ws.cell(n,2,f'=COUNTIF(F2:F{len(R)+1},"Pass")&" of "&COUNTA(A2:A{len(R)+1})')
for s,w in ((ws,[10,70,26,26,30,12]),(t,[10,10,14,34])):
    for i,x in enumerate(w): s.column_dimensions['ABCDEF'[i]].width=x
    for row in s.iter_rows():
        for c in row: c.font=Font(name='Arial',bold=c.row==1,color='FFFFFF' if c.row==1 else '000000'); c.alignment=Alignment(wrap_text=True,vertical='top')
    for c in s[1]: c.fill=PatternFill('solid',fgColor='1F4E79')
    s.freeze_panes='A2'
wb.save('docs/traceability_matrix.xlsx')
