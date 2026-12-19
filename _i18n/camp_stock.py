#!/usr/bin/env python3
"""合宿限定シャツの在庫ファイル data/camp-stock.json を作る。
使い方: python3 _i18n/camp_stock.py <Stripe GetPaymentLinks の結果JSONファイル>
metadata.item と metadata.color がある支払いリンクだけを対象にする。
left = restrictions.completed_sessions.limit - count（リンクが無効なら0）"""
import json, sys, datetime
src = json.load(open(sys.argv[1], encoding='utf-8'))
items = {}
for d in src.get('data', []):
    md = d.get('metadata') or {}
    if not (md.get('item') and md.get('color')):
        continue
    cs = (d.get('restrictions') or {}).get('completed_sessions') or {}
    lim, cnt = cs.get('limit'), cs.get('count', 0)
    if lim is None:
        continue
    left = max(0, lim - cnt) if d.get('active') else 0
    items[d['url']] = {'color': md['color'], 'size': md.get('size'), 'left': left, 'limit': lim, 'sold': cnt}
jst = datetime.timezone(datetime.timedelta(hours=9))
out = {'updated': datetime.datetime.now(jst).strftime('%Y-%m-%dT%H:%M:%S+09:00'), 'items': dict(sorted(items.items()))}
new = json.dumps(out, ensure_ascii=False, indent=1)
path = 'data/camp-stock.json'
try:
    old = json.load(open(path, encoding='utf-8'))
except Exception:
    old = None
if old and old.get('items') == out['items']:
    print('unchanged', len(items)); sys.exit(0)
open(path, 'w', encoding='utf-8').write(new + '\n')
print('updated', len(items), sum(v['left'] for v in items.values()))
