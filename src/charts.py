import pandas as pd, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
INK,MUTED,GRID,BLUE,ORANGE,SURF='#0b0b0b','#52514e','#e1e0d9','#2a78d6','#eb6834','#fcfcfb'
plt.rcParams.update({'font.family':'DejaVu Sans','figure.facecolor':SURF,'axes.facecolor':SURF,'text.color':INK,
    'axes.edgecolor':GRID,'xtick.color':MUTED,'ytick.color':MUTED,'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':170})
c=pd.read_csv('data/challenges.csv'); co=c[c.initiator!='League']
def frame(title,sub,size=(10,5)):
    fig,ax=plt.subplots(figsize=size); fig.subplots_adjust(top=.78,left=.22,right=.95,bottom=.12)
    fig.text(.03,.94,title,fontsize=15,fontweight='bold'); fig.text(.03,.875,sub,fontsize=10,color=MUTED); return fig,ax
def save(fig,n): fig.savefig(f'images/{n}.png'); plt.close(fig)
SPAN=f"2021-22 through {c.game_date.max()}, regular season and playoffs"

g=co.groupby('challenge_type').outcome.agg(n='size',w=lambda s:(s=='Successful').sum()); g['r']=g.w/g.n; g=g.sort_values('r')
fig,ax=frame('Offside challenges usually win. Interference is close to a coin flip.',f'Share of coach challenges that succeeded. {SPAN}.')
ax.barh(g.index,g.r*100,color=BLUE,height=.55)
for i,(r,n,w) in enumerate(zip(g.r,g.n,g.w)): ax.text(r*100+1,i,f'{r:.0%}  ({w} of {n})',va='center',fontsize=10)
ax.set_xlim(0,115); ax.set_xticks([0,25,50,75,100]); ax.xaxis.set_major_formatter(lambda v,p:f'{v:.0f}%'); ax.grid(axis='x',color=GRID); ax.set_axisbelow(True); ax.spines['left'].set_visible(False); ax.tick_params(length=0)
save(fig,'01_success_by_type')

s=co.groupby('season').outcome.agg(n='size',w=lambda s:(s=='Successful').sum()); s['r']=s.w/s.n
fig,ax=frame('About two in three coach challenges succeed, every season',f'{s.index[-1]} is partial, through {c.game_date.max()}.'); fig.subplots_adjust(left=.08)
ax.bar(s.index,s.r*100,color=BLUE,width=.55)
for i,(r,n) in enumerate(zip(s.r,s.n)): ax.text(i,r*100+1.5,f'{r:.0%}\nn={n}',ha='center',fontsize=10)
ax.set_ylim(0,100); ax.yaxis.set_major_formatter(lambda v,p:f'{v:.0f}%'); ax.grid(axis='y',color=GRID); ax.set_axisbelow(True); ax.tick_params(length=0)
save(fig,'02_success_by_season')

f=co[co.failed_penalty]; h=f.groupby('challenge_type').goal_against_on_penalty.agg(n='size',w=lambda x:int(x.astype(bool).sum())); h=h[h.n>=20]; h['r']=h.w/h.n; h=h.sort_values('r')
fig,ax=frame(f'A failed challenge was followed by a goal against {int(f.goal_against_on_penalty.astype(bool).sum())} times in {len(f)}','Opponent scored while the delay-of-game penalty was running. Types with 20+ failures.',(10,4.2))
ax.barh(h.index,h.r*100,color=ORANGE,height=.55)
for i,(r,n,w) in enumerate(zip(h.r,h.n,h.w)): ax.text(r*100+.4,i,f'{r:.0%}  ({w} of {n})',va='center',fontsize=10)
ax.set_xlim(0,30); ax.xaxis.set_major_formatter(lambda v,p:f'{v:.0f}%'); ax.grid(axis='x',color=GRID); ax.set_axisbelow(True); ax.spines['left'].set_visible(False); ax.tick_params(length=0)
save(fig,'03_cost_of_failure')

q=c.groupby(['season','code_only_in_secondary']).size().unstack(fill_value=0)
fig,ax=frame(f'{int(q[True].sum())} of {len(c):,} challenges hide in a second field',"A report that reads only the main 'reason' field of the public feed would miss them.",(10,5.2)); fig.subplots_adjust(left=.08,bottom=.2)
ax.bar(q.index,q[False],color=BLUE,width=.55,label="In main 'reason' field",edgecolor=SURF,linewidth=1.5)
ax.bar(q.index,q[True],bottom=q[False],color=ORANGE,width=.55,label="Only in 'secondaryReason'",edgecolor=SURF,linewidth=1.5)
for i,(a,b) in enumerate(zip(q[False],q[True])): ax.text(i,a+b+3,f'{b} hidden ({b/(a+b):.0%})',ha='center',fontsize=9.5)
ax.legend(frameon=False,loc='upper center',bbox_to_anchor=(.5,-.09),ncol=2); ax.set_ylim(0,310); ax.grid(axis='y',color=GRID); ax.set_axisbelow(True); ax.tick_params(length=0)
save(fig,'04_data_quality')

def flow(name,title,sub,lanes,nodes,edges):
    fig,ax=plt.subplots(figsize=(14,6.4)); fig.subplots_adjust(0,0,1,.86); ax.set_xlim(0,14); ax.set_ylim(0,len(lanes)*1.5); ax.axis('off')
    fig.text(.02,.945,title,fontsize=15,fontweight='bold'); fig.text(.02,.9,sub,fontsize=10,color=MUTED)
    Y={l:(len(lanes)-1-i)*1.5+.75 for i,l in enumerate(lanes)}
    for l,y in Y.items():
        ax.axhline(y+.75,color=GRID,lw=1); ax.text(.15,y,l,va='center',fontsize=10,fontweight='bold')
    P={}
    for k,(lane,x,text,new) in nodes.items():
        P[k]=(x,Y[lane])
        ax.add_patch(FancyBboxPatch((x-.78,Y[lane]-.42),1.56,.84,boxstyle='round,pad=0.02,rounding_size=0.1',fc='#fdeee7' if new else '#e8f1fb',ec=ORANGE if new else BLUE,lw=1.4,zorder=3))
        ax.text(x,Y[lane],text,ha='center',va='center',fontsize=8.6,zorder=4)
    for a,b,lab in edges:
        (x1,y1),(x2,y2)=P[a],P[b]
        if y1==y2: s,e=(x1+.8,y1),(x2-.8,y2)
        else: s,e=(x1,y1+(.44 if y2>y1 else -.44)),(x2,y2+(-.44 if y2>y1 else .44))
        ax.annotate('',xy=e,xytext=s,arrowprops=dict(arrowstyle='-|>',color=MUTED,lw=1.1),zorder=2)
        if lab: ax.text((s[0]+e[0])/2+.07,(s[1]+e[1])/2+.1,lab,fontsize=8.5,color=MUTED)
    save(fig,name)
L=['Coach','Referee','Situation Room','Record']
flow('05_process_as_is',"Current review process, as described in Rule 38",'Drawn from the 2026-27 rulebook. Internal NHL steps and tools are not public.',L,{
 'a':('Referee',2.2,'Goal / no goal or\npuck-over-glass\ncall made',False),'b':('Coach',4.0,'Challenge?\nTell referee before\ndeadline (38.4)',False),
 'c':('Referee',5.8,'Take reason and\nclock time (38.4)',False),'d':('Situation Room',7.6,'Review with on-ice\nofficials (38.5)',False),
 'e':('Referee',9.4,'Announce: confirm\nor overturn (38.7)',False),'f':('Referee',11.2,'If failed: 2 or 4\nminute penalty (38.8)',False),'g':('Record',13.0,'Stoppage code in\nplay-by-play; outcome\nnot a field',False)},
 [('a','b',''),('b','c',''),('c','d',''),('d','e',''),('e','f',''),('f','g','')])
flow('06_process_to_be','Proposed: capture the review as one structured record','Orange steps are suggestions from this project, not NHL plans. Final-minute and overtime reviews start in the Situation Room (38.3).',L,{
 'a':('Referee',2.2,'Goal / no goal or\npuck-over-glass\ncall made',False),'b':('Coach',4.0,'Challenge?\nTell referee\n(38.4)',False),
 'c':('Record',5.8,'Open record; check\nwindow and team\n(38.3, 38.4)',True),'d':('Situation Room',7.6,'Review (38.5)',False),
 'e':('Record',9.4,'Require ruling and\non-ice call before\nsaving',True),'f':('Referee',11.2,'Announce ruling;\nsystem suggests\npenalty (38.7-8)',True),'g':('Record',13.0,'One row per review,\nready to report',True)},
 [('a','b',''),('b','c',''),('c','d',''),('d','e',''),('e','f',''),('f','g','')])
