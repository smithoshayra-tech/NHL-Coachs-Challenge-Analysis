import pandas as pd
c=pd.read_csv('data/challenges.csv'); co=c[c.initiator!='League']
checks={
 'DQ-01 challenge IDs are unique':c.challenge_id.is_unique,
 'DQ-02 one row per game, second and type':not c.duplicated(['game_id','game_seconds','feed_code']).any(),
 'DQ-03 every row has a valid type':c.challenge_type.isin(['Offside','Goaltender interference','Missed stoppage','Puck over glass']).all(),
 'DQ-04 every coach challenge has a team and outcome':co.team.notna().all() and co.outcome.isin(['Successful','Unsuccessful']).all(),
 'DQ-05 failed penalty belongs to the challenging team':co[co.failed_penalty].pen_team_matches.all(),
 'DQ-06 offside outcome agrees with goal on record':(lambda o:((o.outcome=='Successful')!=o.goal_on_record).all())(co[co.challenge_type=='Offside']),
 'DQ-07 no coach challenge in final minute or overtime':not ((co.period>3)|((co.period==3)&(co.period_seconds>=1140))).any(),
}
for k,v in checks.items(): print('PASS' if v else 'FAIL',k)
raise SystemExit(0 if all(checks.values()) else 1)
