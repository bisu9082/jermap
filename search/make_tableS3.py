"""Supplementary Table S3: pooled non-decision records ineligible on full-text reading.
Reason categories assigned from the coders' unanimous exclusion notes."""
import csv, json
codes = [r for r in csv.DictReader(open('pooled_nondecision_codes.csv', encoding='utf-8-sig')) if r['ELIG'] == 'exclude']
J = {r['no']: r for r in csv.DictReader(open('jer_fulltext_d0_list.csv', encoding='utf-8-sig'))}
N = {r['no']: r for r in csv.DictReader(open('fulltext_candidates.csv', encoding='utf-8-sig'))}
S = {'S%02d' % int(r['no']): r for r in csv.DictReader(open('sensitivity_fulltext_list.csv', encoding='utf-8-sig'))}
CAT = {'scope': ('P005', 'P016', 'P029', 'P050', 'P076'),   # quantity or medium outside the review scope
       'model': ('P046', 'P047'),                            # model-only map, no measurements
       'peer': ('P038', 'P066')}                             # not a peer-reviewed research article
LAB = {'scope': 'Quantity or medium out of scope', 'model': 'Model-only map, no measurements',
       'peer': 'Not a peer-reviewed research article', 'nomap': 'No map of its own'}
NOTE = {'P005': 'radon dissolved in groundwater', 'P016': 'radon dissolved in groundwater',
        'P029': 'reactor-building interior dose', 'P050': 'map of retention ratio', 'P076': 'Pu/Am from fires',
        'P046': 'dispersion model', 'P047': 'atmospheric transport model'}
FIX = {'P059': ('Radon ()', 'Radon (222Rn)')}  # isotope markup lost in Crossref title
rows = []
for r in codes:
    i = r['id']; m = J.get(i) or S.get(i) or N.get(i)
    t = m['title'].strip()
    if r['rid'] in FIX: t = t.replace(*FIX[r['rid']])
    cat = next((k for k, v in CAT.items() if r['rid'] in v), 'nomap')
    rows.append(dict(rid=r['rid'], community=r['community'], year=m['year'], title=t,
                     doi=m['doi'], reason=LAB[cat], detail=NOTE.get(r['rid'], '')))
ORD = [LAB[k] for k in ('nomap', 'scope', 'model', 'peer')]
rows.sort(key=lambda x: (x['community'] != 'R', ORD.index(x['reason']), x['year']))
with open('tableS3_pooled_ineligible.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
from collections import Counter
print(len(rows), Counter(r['reason'] for r in rows), Counter(r['community'] for r in rows))
