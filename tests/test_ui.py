import pathlib, pandas as pd
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[1]; c=pd.read_csv(root/'data/challenges.csv'); ok=True
def check(n,v):
    global ok; ok&=bool(v); print('PASS' if v else 'FAIL',n)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1100,'height':850}); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
    g.goto((root/'dashboard/index.html').as_uri())
    for k,v in [('game','Demo game'),('team','NYR'),('period','3'),('time','19:30')]: g.fill(f'#f [name={k}]',v)
    g.select_option('#f [name=onIce]','Goal'); g.select_option('#f [name=ruling]','Stands'); g.click('button.primary')
    check('TC-17 form blocks a late coach challenge and saves nothing', 'BR-01' in g.inner_text('#msg') and g.locator('#log tr').count()==1)
    g.fill('#f [name=time]','12:00'); g.click('button.primary')
    with g.expect_download() as d: g.click('#csv')
    check('TC-18 export contains the saved review', 'NYR' in pathlib.Path(d.value.path()).read_text())
    g.screenshot(path=str(root/'images/07_prototype_log.png'))
    g.click('#t2'); t=g.inner_text('#tiles').split()
    check('TC-19 history tiles match the dataset', t[0]==str(len(c)) and str((c.initiator!="League").sum()) in t and str(int(c.failed_penalty.sum())) in t)
    g.select_option('#flt [name=type]','Offside')
    check('TC-20 type filter matches the dataset', g.inner_text('#tiles').split()[0]==str((c.challenge_type=='Offside').sum()))
    g.select_option('#flt [name=type]','All'); g.screenshot(path=str(root/'images/08_prototype_history.png'))
    check('TC-21 no page errors', not errs); b.close()
raise SystemExit(0 if ok else 1)
