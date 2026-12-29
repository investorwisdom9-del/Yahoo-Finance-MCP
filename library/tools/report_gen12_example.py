import re
g3=open('/home/user/scripts/gen3.py').read()
g4=open('/home/user/scripts/gen4.py').read()
exec(g3.split("R=''")[0])                       # helpers: heat, cell, rail, num, trend, r2, g
seg=g3[g3.index("def anchor_tile"):g3.index("# 3M performance of themes bar")]
exec(seg)                                       # hbars, grouped, tbars, etc (data overridden below)
css=g4[g4.index("css='''")+7:g4.index("'''\nN=7")]
css+='''
.sc td{vertical-align:top}.st{font-size:10px;font-weight:800;padding:1px 6px;border-radius:3px;white-space:nowrap}
.st.o{background:#E5E7EB;color:#374151}.st.w{background:#FDE68A;color:#92400E}.st.g{background:#A7F3D0;color:#065F46}.st.r{background:#FECACA;color:#991B1B}
'''


import json
C=json.load(open('/home/user/y/calc.json'))
DATE='29 Dec 2026'
def f0(v): return f'{v:,.0f}'
def row(name,k,cat,dec=0,last=None):
    v=C[k]; ath=f"{v['ath']:,.0f} · {__import__('datetime').date.fromisoformat(v['athd']).strftime('%-d %b')}"
    if v['athd'][:4]!='2026': ath=f"{v['ath']:,.0f} · {__import__('datetime').date.fromisoformat(v['athd']).strftime('%-d %b %Y')}"
    L=last or (f"{v['last']:,.{dec}f}")
    return r2(name,L,ath,round(-v['gap'],1),[round(v[x],2) for x in ['r1','r5','r21','r63','r126','ytd']],cat)
R=''
R+=g('AMERICAS · 28 Dec close')
R+=row('S&amp;P 500','SPX','Week +1.6%')
R+=row('Nasdaq 100','NDX','Lags S&amp;P 5D')
R+=row('Russell 2000','RUT','Lags')
R+=row('Dow Jones','DJI','Week +1.8%')
R+=g('EUROPE · 28 Dec close (FTSE last bar 24 Dec: UK holiday)')
R+=row('STOXX 600','STOXX','Week +3.9%')
R+=row('DAX 40','DAX','Week +5.1%')
R+=row('FTSE 100','FTSE','Bar from 24 Dec')
R+=row('CAC 40','CAC','Week +3.0%')
R+=g('ASIA-PACIFIC · live 29 Dec ~04:57 UTC (partial); Nifty close 28 Dec 25,391 +0.44%')
R+=row('Nifty 50','NIFTY','FII +1,298 cr Mon')
R+=row('Nikkei 225','N225','Live 29 Dec')
R+=row('Hang Seng','HSI','Live 29 Dec')
R+=row('KOSPI','KOSPI','Live 29 Dec')
R+=row('TAIEX','TAIEX','Live 29 Dec')
tbl=f'<table class="hm"><thead><tr><th class="t">Index</th><th>Last</th><th>All-time high (close)</th><th>vs ATH</th><th>gap</th><th class="t">Trend</th><th>1D</th><th>5D</th><th>1M</th><th>3M</th><th>6M</th><th>YTD</th><th class="t">Catalyst</th></tr></thead><tbody>{R}</tbody></table>'
def t(k,fmt,sub,cls=''): return anchor_tile(*fmt,sub,cls)
tiles=''.join([anchor_tile('US 10Y',f"{C['TNX']['last']:.2f}%",f"1D +{C['TNX']['r1']:.1f}% · 5D +{C['TNX']['r5']:.1f}% · 3M {C['TNX']['r63']:.1f}% (yield, relative)"),
 anchor_tile('DXY',f"{C['DXY']['last']:.2f}",f"5D {C['DXY']['r5']:+.1f}% · 3M {C['DXY']['r63']:+.1f}% · 0.43 above 106",'hi'),
 anchor_tile('Brent',f"${C['BRENT']['last']:.2f}",f"1D {C['BRENT']['r1']:+.1f}% · 3M {C['BRENT']['r63']:+.1f}%",'lo'),
 anchor_tile('Gold',f"${C['GOLD']['last']:,.0f}",f"5D {C['GOLD']['r5']:+.1f}% · 3M {C['GOLD']['r63']:+.1f}%",'lo'),
 anchor_tile('Bitcoin',f"${C['BTC']['last']:,.0f}",f"5D {C['BTC']['r5']:+.1f}% · 3M {C['BTC']['r63']:+.1f}%",'hi'),
 anchor_tile('VIX',f"{C['VIX']['last']:.1f}",f"1D {C['VIX']['r1']:+.1f}% · 1M {C['VIX']['r21']:+.1f}%",'lo')])
lst=[('STOXX 600','STOXX'),('DAX 40','DAX'),('FTSE 100','FTSE'),('CAC 40','CAC'),('Dow','DJI'),('S&amp;P 500','SPX'),('Hang Seng','HSI'),('Nasdaq 100','NDX'),('Nikkei','N225'),('Nifty 50','NIFTY'),('KOSPI','KOSPI'),('TAIEX','TAIEX'),('Gold','GOLD'),('Brent','BRENT')]
d5=hbars(sorted([(n,round(C[k]['r5'],2)) for n,k in lst],key=lambda x:-x[1]),W=330,fmtf=lambda v:f'{v:+.1f}%',labw=84,rowh=14)
days=[('18 Dec',4126,-151),('21 Dec',-9430,7655),('22 Dec',-2534,3331),('23 Dec',14,160),('24 Dec',-1855,2211),('28 Dec',1298,-442)]
dgrp=grouped(days,W=620)
S_='<span class="st %s">%s</span>'
sc=[('1','Global regime: risk-off, fading',S_%('w','OPEN · fading'),'S&amp;P 7,419, 5.1% below record; VIX 15.4 (+4% 1D); 10Y 5.04%.'),
('2','India re-rating',S_%('w','OPEN · weaker'),'FII +1,298 cr on 28 Dec, but the 5-session sum is −12,507 cr (see #15); INDA/Nifty price still holds near 25,400.'),
('8','USD fails if DXY &lt; 106',S_%('w','OPEN · above line'),'DXY 106.43 (29 Dec live), 0.43 above the line.'),
('9','Korea/Taiwan: not yet a bottom',S_%('g','SUPPORTED'),'EWT 3M −33.5%, EWY 3M −31.9%; TAIEX 3M −19.8%.'),
('13','10Y above 5.10% ends rally',S_%('w','OPEN · near'),'10Y 5.04%, 6bp from the line; check 31 Dec.'),
('14','India leadership narrow',S_%('g','OPEN · supported'),'NSE A/D 0.59 on 28 Dec (1,360 vs 2,299) despite Nifty +0.44%.'),
('15','FII 5-session sum below −10,000 cr',S_%('r','LINE CROSSED'),'5-session sum (21–28 Dec) is −12,507 cr, past the −10,000 line that ends the re-rating call. Formal check 31 Dec; a rebound in flows could still reverse it.'),
('16','Tech squeeze stretched (XLK)',S_%('o','OPEN'),'XLK 167.34 (−0.6% 5D); lines 160 / 185.'),
('17','Europe leads (DAX)',S_%('g','OPEN · supported'),'DAX 26,455 (+5.1% 5D), 1.2% below its record; line 25,500.')]
sct='<table class="sc"><thead><tr><th class="t" style="width:4%">#</th><th class="t" style="width:26%">Call</th><th class="t" style="width:13%">Status</th><th class="t">What happened since</th></tr></thead><tbody>'+''.join(f'<tr><td class="t">{a}</td><td class="t"><b>{b}</b></td><td class="t">{c}</td><td class="t">{d}</td></tr>' for a,b,c,d in sc)+'</tbody></table>'
H=lambda n,t:f'<h2><span class="m">{n}</span> · {t}</h2>'
hard='<span class="tag t-hard">HARD FLOW</span>'
P1=H("Module 1","Quiet post-holiday tape: Europe leads, India flows turn, US drifts")+f"""<div class="kpis">
<div class="kpi"><div class="l">Global risk regime</div><div class="v lo">RISK-OFF · fading</div><div class="s">S&amp;P −0.2% 1D, +1.6% 5D, −5.1% from record; VIX 15.4</div></div>
<div class="kpi"><div class="l">Top index, 5D</div><div class="v hi">DAX +5.1%</div><div class="s">STOXX +3.9%, FTSE +3.2% (24 Dec), CAC +3.0%; Nifty −0.9%, KOSPI −1.7%, TAIEX −2.3% (live)</div></div>
<div class="kpi"><div class="l">India institutional flow</div><div class="v hi">FII +1,298 cr (28 Dec)</div><div class="s">DII −442 · NSE A/D 0.59 · Nifty 25,391 (+0.44%)</div></div>
<div class="kpi"><div class="l">Key macro anchor</div><div class="v">10Y 5.04% · DXY 106.43</div><div class="s">DXY 0.43 above the call-#8 line; 10Y 6bp below the 5.10% line</div></div></div>
<div class="g235" style="margin-top:8px"><div>{tbl}<div class="small" style="margin-top:3px">Trend rule as in earlier editions. Source: Yahoo Finance chart data, 29 Dec ~04:57 UTC; Nifty close from Mcapital. US/Europe are 28 Dec closes (FTSE last bar 24 Dec); Asia, DXY, Brent, gold and Bitcoin are live 29 Dec (partial). ATH = highest close in 10 years. Not shown (no source or no new information): TOPIX, CSI 300, emerging-market table, flow maps, news radar.</div></div>
<div><div class="tiles">{tiles}</div><div class="cap" style="margin-top:8px">5-day return</div>{d5}</div></div>"""
P2=H("India &amp; library","Flows, scorecard and data status")+f"""<div class="g11"><div><div class="cap">FII vs DII daily net, 18–28 Dec (INR crore) {hard}</div>{dgrp}<div class="small">Mcapital (exchange provisional). 28 Dec: FII bought 7,640 cr and sold 6,342 cr; DII net −442 cr. 5-session FII sum to 28 Dec: −12,507 cr (21 Dec −9,430; 22 Dec −2,534; 23 Dec +14; 24 Dec −1,855; 28 Dec +1,298).</div></div>
<div><div class="callout" style="border-left-color:#B91C1C;background:#FEF2F2;border-color:#FCA5A5"><h4 style="color:#B91C1C">Data status</h4><ul><li><b>Trackinsight not refreshed:</b> no browser connected again today; last seen "Data as of December 15".</li><li>Bigdata.com credits and the Tapetide plan are still used up; prices from Yahoo Finance, India from Mcapital and NSE.</li><li>Thin edition: no verified news and no new flow data beyond India, so no Module 2B, themes or news radar (no padding).</li></ul></div></div></div>
<div class="cap" style="margin-top:8px">Scorecard (calls with new information)</div>{sct}"""
N=2
def mast(n,sub): return f'<div class="mast"><div><div class="brand">KI CAPITAL · GLOBAL FLOWS &amp; EMERGING THEMES</div><h1>{sub}</h1></div><div class="meta"><span class="pg">Page {n} of {N}</span><br>{DATE} · v3 daily edition · 05:00 UTC · Tuesday<br>US/Europe/India 28 Dec close; Asia/futures/crypto live 29 Dec</div></div>'
def foot(n): return f'<div class="foot"><span>KI Capital Research · Not investment advice · N/A = not verified this run · Tapetide is not a SEBI-registered research analyst</span><span>Page {n} of {N}</span></div>'
def sl(n,title,inner): return f'<section class="sl" id="s{n}">{mast(n,title)}{inner}{foot(n)}</section>'
H=lambda n,t:f'<h2><span class="m">{n}</span> · {t}</h2>'
hard='<span class="tag t-hard">HARD FLOW</span>';view='<span class="tag t-view">VIEW</span>';na='<span class="tag t-na">N/A</span>'

S=[sl(1,'Post-Holiday Tape: Scoreboard &amp; Anchors',P1),sl(2,'India Flows, Scorecard &amp; Data Status',P2)]
doc=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>KI Capital Global Flows Report 29 Dec 2026</title>
<meta name="claude:search" content="Two-page 16:9 landscape institutional research deck, 29 Dec 2026 daily edition: scorecard of prior calls, continent and emerging-market scoreboards with all-time highs, trend words and abnormal-event comments, ETF and India flow charts, Trackinsight panel, emerging themes, movers and news, bank targets, range rails and a falsification box. Slides scroll vertically.">
<style>{css}</style></head><body><div class="wrap" id="wrap">
{"".join(S)}
</div>
<script>
function fit(){{var w=document.getElementById('wrap');var s=Math.min(1,(window.innerWidth-16)/1600);w.style.transform='scale('+s+')';w.style.marginLeft=Math.max(0,(window.innerWidth-1600*s)/2)+'px';w.style.height=(w.scrollHeight*s)+'px';}}
window.addEventListener('resize',fit);window.addEventListener('load',fit);fit();
window.addEventListener('beforeprint',function(){{var w=document.getElementById('wrap');w.style.transform='none';w.style.marginLeft='0';w.style.height='auto';}});
window.addEventListener('afterprint',fit);
</script></body></html>'''
open('/home/user/report11.html','w').write(doc); print(len(doc))
