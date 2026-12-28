#!/usr/bin/env python3.13 -I
"""Write report .md, audit .xlsx, dashboard .html and baseline .json from findings.json. Usage: build_outputs.py DATE FINDINGS.json FULL.json [RESOLVED.txt]"""
import json,sys,collections,html,datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
D,FP,FULL=sys.argv[1:4]
N=json.load(open(sys.argv[4]))   # run notes: inc, data_status, open_items, watch, resolved, markup, subtitle, tabs
f=json.load(open(FP));F=json.load(open(FULL))
order={'Unpaid':0,'Part unpaid':1,'Paid/mixed':2,'Paid':3}
f.sort(key=lambda o:(o['sev']!='RED',order.get(o['paid'],3),o['check'],-o['amt']))
money=lambda x:f"${x:,.2f}"
red=[o for o in f if o['sev']=='RED'];yel=[o for o in f if o['sev']=='YELLOW']
unp=lambda L:[o for o in L if o['paid'] in('Unpaid','Part unpaid')]
s=lambda L:sum(o['amt'] for o in L)
DUPCHK=('4 Duplicate','3 Wrong','1 Renewal')
red_money=[o for o in red if o['check'][0] in '413' and o['check']!='3 Wrong building (account on >1 property)']
occ=[o for o in red if o['check'].startswith('5')]
INC=N['inc']
months=F['months']
RES=N['resolved']
# ---------------- xlsx
wb=Workbook();ws=wb.active;ws.title='Summary'
rows=[['Owner Statement Audit',D,'RUN STATUS: INCOMPLETE'],[],['Data not completed']]+[[x] for x in INC]+[[],['Month','Rentvine rows','Amount']]+[[m,v[0],v[1]] for m,v in months.items()]
for r in rows: ws.append(r)
ws.column_dimensions['A'].width=120
def sheet(name,L):
    w=wb.create_sheet(name);hdr=['#','Severity','Check','Owner','Property','Unit','What is wrong','Vendor','Account','Reference','Amount','Bill date','Paid','Action','Group','Open item']
    w.append(hdr)
    for c in w[1]: c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='333333')
    for o in L: w.append([o['id'],o['sev'],o['check'],o['owner'],o['prop'],o['unit'],o['what'],o['vendor'],o['acct'],o['ref'],o['amt'],o['date'],o['paid'],o['action'],o['group'],o['oi']])
    w.freeze_panes='A2';w.auto_filter.ref=w.dimensions
    for col,wd in zip('ABCDEFGHIJKLMNOP',[6,9,34,26,28,22,70,24,24,18,11,11,10,44,14,10]): w.column_dimensions[col].width=wd
sheet('RED unpaid',unp(red));sheet('RED all',red);sheet('YELLOW',yel)
w=wb.create_sheet('Electric occupied');w.append(['Property','Unit','Vendor','Ref','Amount','Date','Paid','Who pays','Tenant'])
for x in F['electric_while_occupied']: w.append([', '.join(x['prop']),', '.join(x['unit']),x['payee'],x['ref'],x['amt'],x['date'],x['paid'],x['who_pays'],x['tenant']])
w=wb.create_sheet('Matching references');w.append(['Kind','Util','Same total','A prop','A amt','A date','A paid','B prop','B amt','B date','B paid','Vendor','Ref'])
for x in F['same_ref']: a,b=x['a'],x['b'];w.append([x['kind'],x['util'],x['same_total'],', '.join(a['prop']),a['amt'],a['date'],a['paid'],', '.join(b['prop']),b['amt'],b['date'],b['paid'],a['payee'],a['ref']])
w=wb.create_sheet('Utility refs diff months (skipped)');w.append(['Vendor','Ref','Prop','A amt','A date','B amt','B date'])
for x in F['util_ref_reuse_diff_months_NOT_FLAGGED']: a,b=x['a'],x['b'];w.append([a['payee'],a['ref'],', '.join(a['prop']),a['amt'],a['date'],b['amt'],b['date']])
w=wb.create_sheet('Markups');w.append(['Month','Ref','Property','Unit','Vendor','Vendor $','Markup $','Pct'])
for x in F['markup_pct']: w.append([x['m'],x['ref'],x['prop'],x['unit'],(x['payee'] or [''])[0],x['vendor_amt'],x['markup'],x['pct']])
for name,rws in N.get('tabs',{}).items():
    w=wb.create_sheet(name)
    for r in rws: w.append(r)
    for col in 'ABCDEFGH': w.column_dimensions[col].width=28
wb.save(f'reports/{D}-audit.xlsx')
# ---------------- baseline
base=dict(date=D,status='INCOMPLETE',findings=[dict(sev=o['sev'],paid=o['paid'],prop=o['prop'],issue=o['what'][:200],ref=f"{o['ref']} {money(o['amt'])} {o['date']}",check=o['check']) for o in f],open_items=[f'OI-{i:03d}' for i in range(1,17)])
json.dump(base,open(f'reports/baseline-{D}.json','w'))
# ---------------- md
L=[]
A=L.append
A(f'# Owner Statement Audit — {D} (Monday FULL audit)\n')
A('## ⚠️ RUN STATUS: INCOMPLETE — read this first\n')
for x in INC: A(f'- {x}')
A('')
A('## Data status\n'+N['data_status']+'\n')
A('## Dollars at risk\n'+f"- RED unpaid (still fixable): {money(s(unp(red)))} across {len(unp(red))} items.\n- RED already paid — duplicates/renewal/wrong-building items (excl. occupied-utility bills): {money(s([o for o in red_money if o['paid'] not in ('Unpaid','Part unpaid')]))} across {len([o for o in red_money if o['paid'] not in ('Unpaid','Part unpaid')])} items (amount = the likely-extra copy).\n- RED paid — utility bills on occupied units (electric any who-pays; resident-pays water/sewer/gas/trash): {money(s([o for o in occ if o['paid']=='Paid']))} across {len([o for o in occ if o['paid']=='Paid'])} bills. Many may be legitimate owner costs; the rule flags every one.\n")
def line(o): 
    return f"- **{o['owner'][:30]} — {o['prop']}{', '+o['unit'] if o['unit'] and o['unit']!=o['prop'] else ''}** [{o['paid']}] {o['what']} | {o['vendor'][:28]} {o['acct'][:30]} ref {o['ref']} {money(o['amt'])} {o['date']} | Action: {o['action']}"+(f" ({o['oi']})" if o['oi'] else '')
A('## 🔴 RED — FIX TODAY (unpaid first)\n')
for o in unp(red): A(line(o))
A('\n### RED already paid (needs credit/void) — grouped; every item is in the spreadsheet (tab "RED all") and dashboard\n')
byc=collections.defaultdict(list)
for o in red:
    if o['paid'] not in('Unpaid','Part unpaid'): byc[o['check']].append(o)
for c,Lc in sorted(byc.items()):
    A(f"**{c}** — {len(Lc)} items, {money(s(Lc))}")
    if c.startswith('5'): 
        A('  - By month: '+', '.join(f"{m} {n}" for m,n in sorted(collections.Counter(o['date'][:7] for o in Lc).items())))
    else:
        for o in sorted(Lc,key=lambda o:-o['amt'])[:12]: A('  '+line(o))
A('\n## 🟡 YELLOW — PLEASE REVIEW\n')
for o in unp(yel): A(line(o))
yc=collections.defaultdict(list)
for o in yel:
    if o['paid'] not in('Unpaid','Part unpaid'): yc[o['check']].append(o)
A('\n### YELLOW paid / grouped\n')
for c,Lc in sorted(yc.items()): A(f"- **{c}** — {len(Lc)} items, {money(s(Lc))} (see spreadsheet tab YELLOW)")
A('\n**Markup program:** '+N['markup'])
A('\n## 💧 POSSIBLE LEAKS / UTILITY SPIKES\n')
for o in yel:
    if o['check']=='5 Water/sewer spike': A(f"- {o['prop']} — {o['vendor']} acct {o['ref']}: {o['what']}")
A('\n**Utility duplicates (5c):** see RED "Duplicate / reused reference" and YELLOW "Duplicate (utility)". Utility refs repeated in different months were NOT flagged ('+str(len(F['util_ref_reuse_diff_months_NOT_FLAGGED']))+' pairs in spreadsheet tab).')
A('\n## 🔁 OPEN ITEMS STILL OPEN (first seen on/before 2026-10-01 → at least 88 days)\n')
for i,t in N['open_items']: A(f'- {i}: Open — {t}')
A('\n## ✅ RESOLVED SINCE LAST REPORT\n'+RES)
A('\n## 📋 WATCH LIST CHANGES\n'+N['watch'])
A(f"\n## Counts\n- Findings (items): {len(red)} RED, {len(yel)} YELLOW. Counts are grouped ITEMS (a bill, a pair of bills or an account), not lines. Electric-while-occupied: {len(F['electric_while_occupied'])} bills ({money(sum(x['amt'] for x in F['electric_while_occupied']))}).\n- Known exceptions skipped: Summer Place Terrace HOA two-month bills, Inszone insurance, utility refs repeated across different months ({len(F['util_ref_reuse_diff_months_NOT_FLAGGED'])}), recurring monthly services (landscaping, pest, pool, HOA, taxes, inspections) excluded from the 30-day same-amount rule, Jan/Nov renewal pairs (two different terms).\n- Caught-and-voided: not countable (voided bills are not in the report).")
open(f'reports/{D}.md','w').write('\n'.join(L))
# ---------------- dashboard
data=json.dumps([{k:o[k] for k in('id','sev','check','owner','prop','unit','what','vendor','ref','amt','date','paid','action','oi')} for o in f]).replace('</','<\\/')
inc=''.join(f'<li>{html.escape(x)}</li>' for x in INC)
page=f"""<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Owner Statement Audit</title>
<style>:root{{--bg:#f7f7f5;--fg:#1d1d1b;--mut:#666;--card:#fff;--red:#b3261e;--yel:#8a6100;--bd:#ddd}}@media(prefers-color-scheme:dark){{:root:not([data-theme=light]){{--bg:#161616;--fg:#eee;--mut:#aaa;--card:#222;--red:#ff8a80;--yel:#ffd54f;--bd:#444}}}}
body{{margin:0;background:var(--bg);color:var(--fg);font:15px/1.45 system-ui,sans-serif;padding:16px;max-width:1200px;margin:auto}}h1{{font-size:22px;margin:0 0 4px}}.warn{{border:2px solid var(--red);background:var(--card);padding:10px 14px;border-radius:8px;margin:12px 0}}.warn b{{color:var(--red)}}
.tiles{{display:flex;flex-wrap:wrap;gap:10px;margin:12px 0}}.tile{{background:var(--card);border:1px solid var(--bd);border-radius:8px;padding:10px 14px;cursor:pointer;min-width:150px}}.tile b{{font-size:22px;display:block}}
.bar{{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}}input,select{{padding:6px;border:1px solid var(--bd);border-radius:6px;background:var(--card);color:var(--fg)}}table{{width:100%;border-collapse:collapse;background:var(--card)}}th,td{{border-bottom:1px solid var(--bd);padding:6px 8px;text-align:left;vertical-align:top;font-size:13px}}th{{position:sticky;top:0;background:var(--card);cursor:pointer}}.R{{color:var(--red);font-weight:600}}.Y{{color:var(--yel);font-weight:600}}.wrap{{overflow-x:auto}}small{{color:var(--mut)}}</style></head><body>
<h1>Owner Statement Audit — {D}</h1><small>{N['subtitle']}</small>
<div class=warn><b>RUN STATUS: INCOMPLETE.</b><ul>{inc}</ul></div>
<div class=tiles id=tiles></div>
<div class=bar><select id=sev><option value="">All severities</option><option>RED</option><option>YELLOW</option></select><select id=paid><option value="">Paid + unpaid</option><option value=U>Unpaid only</option><option>Paid</option></select><select id=chk><option value="">All checks</option></select><input id=q placeholder="Search property, vendor, ref, owner…" size=36><span id=cnt></span></div>
<div class=wrap><table><thead><tr><th>Sev</th><th>Check</th><th>Owner / property</th><th>What is wrong</th><th>Vendor · ref</th><th>$</th><th>Date</th><th>Paid</th><th>Action</th></tr></thead><tbody id=tb></tbody></table></div>
<script>const D={data};const $=i=>document.getElementById(i);const m=x=>'$'+x.toLocaleString(undefined,{{minimumFractionDigits:2,maximumFractionDigits:2}});
const un=o=>o.paid==='Unpaid'||o.paid==='Part unpaid';
[...new Set(D.map(o=>o.check))].sort().forEach(c=>{{const e=document.createElement('option');e.textContent=c;$('chk').appendChild(e)}});
const tiles=[['RED unpaid',D.filter(o=>o.sev==='RED'&&un(o)),()=>{{$('sev').value='RED';$('paid').value='U';$('chk').value=''}}],['RED paid',D.filter(o=>o.sev==='RED'&&!un(o)),()=>{{$('sev').value='RED';$('paid').value='Paid';$('chk').value=''}}],['YELLOW unpaid',D.filter(o=>o.sev==='YELLOW'&&un(o)),()=>{{$('sev').value='YELLOW';$('paid').value='U';$('chk').value=''}}],['YELLOW paid',D.filter(o=>o.sev==='YELLOW'&&!un(o)),()=>{{$('sev').value='YELLOW';$('paid').value='Paid';$('chk').value=''}}]];
tiles.forEach(([t,L,fn])=>{{const d=document.createElement('div');d.className='tile';d.innerHTML='<b>'+L.length+'</b>'+t+'<br><small>'+m(L.reduce((a,o)=>a+o.amt,0))+'</small>';d.onclick=()=>{{fn();r()}};$('tiles').appendChild(d)}});
function r(){{const q=$('q').value.toLowerCase(),s=$('sev').value,p=$('paid').value,c=$('chk').value;const L=D.filter(o=>(!s||o.sev===s)&&(!c||o.check===c)&&(!p||(p==='U'?un(o):!un(o)))&&(!q||JSON.stringify(o).toLowerCase().includes(q)));$('cnt').textContent=L.length+' items';
$('tb').innerHTML=L.slice(0,600).map(o=>'<tr><td class='+o.sev[0]+'>'+o.sev+'</td><td>'+o.check+'</td><td>'+esc(o.owner)+'<br><b>'+esc(o.prop)+'</b> '+esc(o.unit)+'</td><td>'+esc(o.what)+(o.oi?' <small>('+o.oi+')</small>':'')+'</td><td>'+esc(o.vendor)+'<br>'+esc(o.ref)+'</td><td>'+m(o.amt)+'</td><td>'+o.date+'</td><td>'+o.paid+'</td><td>'+esc(o.action)+'</td></tr>').join('')+(L.length>600?'<tr><td colspan=9>Showing first 600 of '+L.length+'. Narrow the filters or use the spreadsheet.</td></tr>':'')}}
function esc(s){{return String(s).replace(/[&<>]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;'}}[c]))}}
['sev','paid','chk'].forEach(i=>$(i).onchange=r);$('q').oninput=r;$('sev').value='RED';$('paid').value='U';r();</script></body></html>"""
open(f'reports/{D}-dashboard.html','w').write(page)
print(len(red),len(yel),len(unp(red)),round(s(unp(red)),2),len(page))
