import json,urllib.request,datetime,sys
from concurrent.futures import ThreadPoolExecutor
S={'SPX':'^GSPC','NDX':'^NDX','RUT':'^RUT','DJI':'^DJI','BVSP':'^BVSP','STOXX':'^STOXX','DAX':'^GDAXI','FTSE':'^FTSE','CAC':'^FCHI','NIFTY':'^NSEI','N225':'^N225','HSI':'^HSI','CSI300':'000300.SS','KOSPI':'^KS11','TAIEX':'^TWII','TOPIX':'^TOPX','VIX':'^VIX','TNX':'^TNX','FVX':'^FVX','TYX':'^TYX','DXY':'DX-Y.NYB','EURUSD':'EURUSD=X','USDJPY':'JPY=X','USDINR':'INR=X','BRENT':'BZ=F','WTI':'CL=F','GOLD':'GC=F','SILVER':'SI=F','COPPER':'HG=F','NATGAS':'NG=F','BTC':'BTC-USD'}
for t in 'INDA MCHI EWH EWJ EWY EWT EWS EWM THD EIDO EPHE EWA ENZL EZA TUR KSA QAT EPOL EIS EWZ EWW ECH ARGT EEM VWO XLK XLP XLV XLE XLF XLC USMV IWD IWF MTUM HYG LQD PFF CWB BKLN EMB TLT SHY IGOV SPY QQQ SMH'.split(): S[t]=t
def get(k):
    sym=S[k]
    for rng in ['10y']:
        u=f'https://query1.finance.yahoo.com/v8/finance/chart/{sym}?range={rng}&interval=1d'
        for a in range(3):
            try:
                r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
                d=json.load(urllib.request.urlopen(r,timeout=25))['chart']['result'][0]
                ts=d['timestamp'];c=d['indicators']['quote'][0]['close']
                p=[(t,x) for t,x in zip(ts,c) if x is not None]
                return k,p,d['meta'].get('regularMarketTime')
            except Exception as e: err=str(e)
    return k,None,err
out={}
with ThreadPoolExecutor(6) as ex:
    for k,p,m in ex.map(get,list(S)):
        if p is None: print('FAIL',k,m); continue
        out[k]={'p':p,'mt':m}
json.dump(out,open('/home/user/y/raw.json','w'))
print(len(out),'ok')
