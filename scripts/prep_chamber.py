"""Booking_export.csv -> chamber.json: scheduled and pending bookings only, no emails."""
import csv, json, re, sys
M = {'wifi_chamber_candela': 'candela', 'wifi_chamber_althea': 'althea', 'longevity_chamber_a': 'longA',
     'longevity_chamber_b': 'longB', 'adapter_machine': 'adapter'}
V = {'T3 Technology': 'T3', 'ZYXEL': 'Zyxel', 'ZTE': 'ZTE'}
ST = {'scheduled': 'S', 'pending_approval': 'P', 'cancelled': 'C', 'rejected': 'R'}
def product(t):
    x = t.lower()
    for k, v in [('air 7', 'Air 7'), ('air 6', 'Air 6'), ('pe3102', 'PE3102-00'), ('f6605p', 'F6605P'), ('t7281', 'T7281'),
                 ('t723', 'T723'), ('t626pro', 'T626ProV2'), ('t625pro', 'T625Pro')]:
        if k in x: return v
    return t.strip()
rows = []
for r in csv.DictReader(open(sys.argv[1], encoding='utf-8-sig')):
    if r['rejection_reason'].strip() == 'T3 น่าเบื่อ':  # test entry
        continue
    if r['status'] not in ('scheduled', 'pending_approval'):  # cancelled / rejected are not shown
        continue
    rows.append({'m': M[r['machine_type']], 'v': V.get(r['vendor_company'], r['vendor_company']), 'j': product(r['job_title']),
                 'jt': r['job_title'].strip(), 'jn': r['job_number'], 's': r['start_time'], 'e': r['end_time'], 'st': ST[r['status']],
                 'rr': r['rejection_reason'].strip()})
json.dump(rows, open(sys.argv[2], 'w'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter
print(len(rows), Counter(x['j'] for x in rows), Counter(x['st'] for x in rows))
