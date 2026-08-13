#!/usr/bin/env python3
import csv
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
with (ROOT/'data'/'RRG_indicators.csv').open(encoding='utf-8-sig',newline='') as f:
    rows=list(csv.DictReader(f))
out=[]
for group,field in [('study','study_id'),('domain','domain'),('indicator_type','indicator_type'),('value_origin','value_origin')]:
    for label,count in sorted(Counter(r[field] for r in rows).items()):
        out.append({'summary_group':group,'label':label,'value':count,'unit':'records'})
for r in rows:
    if r['indicator_type']=='percentage_point_contrast':
        out.append({'summary_group':'derived_contrast','label':r['indicator_label'],'value':r['value'],'unit':'percentage_points'})
(ROOT/'outputs').mkdir(exist_ok=True)
with (ROOT/'outputs'/'reproduced_summary.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['summary_group','label','value','unit']); w.writeheader(); w.writerows(out)
print(f'Wrote {len(out)} reproducible summary rows')
