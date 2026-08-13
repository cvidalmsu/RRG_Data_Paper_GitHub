#!/usr/bin/env python3
import csv, math, re, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'
errors=[]

def load(name):
    with (DATA/name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))

rows=load('RRG_indicators.csv')
summary=load('RRG_cross_case_summary.csv')
dictionary=load('RRG_data_dictionary.csv')

expected_types={'percentage','correlation','test_statistic','percentage_point_contrast','qualitative_theme'}
expected_origins={'source_reported','author_derived','coded_qualitative_theme'}
ids=[int(r['row_id']) for r in rows]
if ids != list(range(1,35)): errors.append('row_id must be the contiguous sequence 1..34')
if len(summary)!=5: errors.append('cross-case summary must contain five rows')
if len(dictionary)!=33: errors.append('data dictionary must contain 33 definitions')

for r in rows:
    n=r['row_id']
    if r['indicator_type'] not in expected_types: errors.append(f'row {n}: invalid indicator_type')
    if r['value_origin'] not in expected_origins: errors.append(f'row {n}: invalid value_origin')
    qualitative=r['indicator_type']=='qualitative_theme'
    if qualitative == bool(r['value'].strip()): errors.append(f'row {n}: numeric/qualitative missingness mismatch')
    if not r['source_url'].startswith('https://'): errors.append(f'row {n}: source_url must use HTTPS')
    if r['source_doi'] and not re.fullmatch(r'10\.\d{4,9}/\S+',r['source_doi']): errors.append(f'row {n}: malformed DOI')
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}',r['data_access_date']): errors.append(f'row {n}: malformed data_access_date')
    for key in ('verification_status','source_locator'):
        if not r[key].strip(): errors.append(f'row {n}: blank {key}')

values={r['indicator_label']:float(r['value']) for r in rows if r['value'].strip()}
derived={
 'recognition_minus_specific_knowledge':values['constitutional_recognition']-values['knows_specific_articles'],
 'recognition_minus_workshop':values['constitutional_recognition']-values['workshop_participation'],
 'attendance_minus_organization':values['attends_festive_events']-values['organizes_collaborates'],
 'heritage_minus_recognition':values['heritage_protection']-values['authorities_recognize_as_right'],
}
for label,expected in derived.items():
    if not math.isclose(values[label],expected,abs_tol=1e-9): errors.append(f'{label}: expected {expected}, found {values[label]}')

if errors:
    print('VALIDATION FAILED')
    print('\n'.join(f'- {e}' for e in errors))
    sys.exit(1)
print(f'VALIDATION PASSED: {len(rows)} indicators, {len(summary)} source summaries, {len(dictionary)} dictionary rows')
