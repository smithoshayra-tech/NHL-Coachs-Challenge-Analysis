"""Build a one-row-per-challenge table from public NHL play-by-play.
Source: SportsDataverse fastRhockey-nhl-data (CC BY 4.0). Usage: python src/pipeline.py <folder of play_by_play_YYYY.parquet>"""
import sys, pandas as pd

SEASONS = range(2022, 2028)          # file year 2022 = 2021-22 season
COLS = ['game_id','game_date','season_type','event_idx','event_type','secondary_type','period','period_seconds',
        'game_seconds','home_score','away_score','home_abbr','away_abbr','event_team_abbr','reason','secondaryReason']
TYPES = {'off-side':'Offside','goal-interference':'Goaltender interference',
         'missed-stoppage':'Missed stoppage','puck-over-glass':'Puck over glass'}
SIDES = {'hm':'Home coach','vis':'Visiting coach','league':'League'}
log = []
def note(season, step, n): log.append({'season':season,'step':step,'rows':int(n)})

def code_of(row):
    """The challenge code can sit in either reason field."""
    for v in (row.reason, row.secondaryReason):
        if isinstance(v, str) and v.startswith('chlg'): return v

def build(folder):
    out = []
    for y in SEASONS:
        label = f'{y-1}-{str(y)[2:]}'
        d = pd.read_parquet(f'{folder}/play_by_play_{y}.parquet', columns=COLS).sort_values(['game_id','event_idx'])
        note(label,'1. events loaded',len(d)); note(label,'2. games loaded',d.game_id.nunique())
        stops = d[d.event_type=='STOP'].copy()
        stops['code'] = [code_of(r) for r in stops.itertuples()]
        ch = stops[stops.code.notna()].copy()
        note(label,'3. stoppages carrying a challenge code',len(ch))
        note(label,'4. of which code was only in secondaryReason',(~ch.reason.fillna('').str.startswith('chlg')).sum())
        n = len(ch); ch = ch.drop_duplicates(['game_id','game_seconds','code']); note(label,'5. duplicate challenge rows removed',n-len(ch))
        pens = d[d.secondary_type.astype(str).str.contains('unsuccessful-challenge')]
        goals = d[d.event_type=='GOAL']
        pkey = {(g,s):t for g,s,t in zip(pens.game_id,pens.game_seconds,pens.event_team_abbr)}
        gkey = set(zip(goals.game_id,goals.game_seconds))
        matched = 0
        for r in ch.itertuples():
            _, side, kind = r.code.split('-',2)
            team = {'hm':r.home_abbr,'vis':r.away_abbr}.get(side,'League')
            failed = (r.game_id,r.game_seconds) in pkey
            goal_on_record = (r.game_id,r.game_seconds) in gkey
            row = dict(season=label, game_id=r.game_id, game_date=str(r.game_date)[:10],
                stage='Playoffs' if r.season_type=='P' else 'Regular season', period=int(r.period),
                period_seconds=int(r.period_seconds), game_seconds=int(r.game_seconds), home=r.home_abbr, away=r.away_abbr,
                initiator=SIDES[side], team=team, challenge_type=TYPES[kind], feed_code=r.code, code_only_in_secondary=not str(r.reason).startswith('chlg'),
                goal_on_record=goal_on_record, failed_penalty=failed)
            if side=='league':
                row['outcome'] = 'Not coded: goal on record' if goal_on_record else 'Not coded: no goal on record'
                row['pen_team_matches'] = None
            else:
                row['outcome'] = 'Unsuccessful' if failed else 'Successful'
                row['pen_team_matches'] = (pkey[(r.game_id,r.game_seconds)]==team) if failed else None
                matched += failed
            # opponent goals while the delay-of-game penalty was running
            row['goal_against_on_penalty'] = None; row['penalty_minutes'] = None
            if failed and side!='league':
                double = pens[(pens.game_id==r.game_id)&(pens.game_seconds==r.game_seconds)].secondary_type.astype(str).str.contains('double').any()
                row['penalty_minutes'] = 4 if double else 2
                w = goals[(goals.game_id==r.game_id)&(goals.game_seconds>r.game_seconds)&(goals.game_seconds<=r.game_seconds+(240 if double else 120))]
                row['goal_against_on_penalty'] = bool((w.event_team_abbr!=team).any())
            out.append(row)
        note(label,'6. challenges kept',len(ch))
        note(label,'7. failed-challenge penalties in feed',len(pens))
        note(label,'8. penalties matched to a coach challenge',matched)
    c = pd.DataFrame(out).sort_values(['game_date','game_id','game_seconds']).reset_index(drop=True)
    c.insert(0,'challenge_id',[f'CC-{i:05d}' for i in range(1,len(c)+1)])
    return c, pd.DataFrame(log)

if __name__=='__main__':
    c, l = build(sys.argv[1])
    c.to_csv('data/challenges.csv',index=False); l.to_csv('data/cleaning_log.csv',index=False)
    print(len(c)); print(l.pivot(index='step',columns='season',values='rows').to_string())
