import pandas as pd, json
c=pd.read_csv('data/challenges.csv')
cols=['challenge_id','season','game_date','away','home','period','period_seconds','initiator','team','challenge_type','outcome','penalty_minutes']
data=json.dumps(json.loads(c[cols].to_json(orient='values'))).replace('<','\\u003c')
t=open('dashboard/template.html').read()
open('dashboard/index.html','w').write(t.replace('/*RULES*/',open('dashboard/rules.js').read()).replace('/*DATA*/[]',data))
