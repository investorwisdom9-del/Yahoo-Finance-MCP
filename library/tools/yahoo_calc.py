import json,datetime
raw=json.load(open('/home/user/y/raw.json'))
def dt(t): return datetime.datetime.utcfromtimestamp(t).strftime('%Y-%m-%d')
R={}
for k,v in raw.items():
    p=v['p']; last=p[-1][1]
    def ret(n): 
        return (last/p[-1-n][1]-1)*100 if len(p)>n else None
    yb=[x for t,x in p if dt(t)<'2026-01-01']
    ytd_base=yb[-1] if yb else p[0][1]
    if not yb: print('short history',k,dt(p[0][0]))
    ath=max(p,key=lambda z:z[1])
    R[k]=dict(last=last,date=dt(p[-1][0]),r1=ret(1),r5=ret(5),r21=ret(21),r63=ret(63),r126=ret(126),ytd=(last/ytd_base-1)*100,r252=ret(252),ath=ath[1],athd=dt(ath[0]),gap=(last/ath[1]-1)*100)
json.dump(R,open('/home/user/y/calc.json','w'))
for k in ['SPX','NDX','KOSPI','TAIEX','NIFTY','N225','HSI','CSI300','DXY','TNX','VIX','BRENT','GOLD','USDINR','EWY','XLK']:
    r=R[k];print(k,r['date'],round(r['last'],2),*(round(r[x],2) if r[x] is not None else None for x in ['r1','r5','r21','r63','ytd','gap']),r['athd'])
