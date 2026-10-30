import json, csv, os, sys, glob
import cv2
from open_guji_cv.core.anchor import crop_patch

W, VOL, A_ROOT, B_ROOT, OUT = sys.argv[1:6]
RAW = os.path.join(W, 'data_full', 'zongmu', VOL)
os.makedirs(os.path.join(OUT, 'crops'), exist_ok=True)

def load(root, step, page):
    p = os.path.join(root, step, f'p{page:04d}.json')
    return json.load(open(p)) if os.path.exists(p) else None

def iou(a, b):
    ax0, ay0, ax1, ay1 = a; bx0, by0, bx1, by1 = b
    ix = max(0, min(ax1, bx1) - max(ax0, bx0)); iy = max(0, min(ay1, by1) - max(ay0, by0))
    inter = ix * iy
    u = (ax1-ax0)*(ay1-ay0) + (bx1-bx0)*(by1-by0) - inter
    return inter / u if u > 0 else 0.0

def chars(root, page):
    cs = (load(root, 'cell_shrink', page) or {}).get('char_index', {})
    geo = {c['id']: c for c in cs.get('columns', [{}])[0:0]}
    out = {}
    for col in cs.get('columns', []):
        for c in col.get('chars', []):
            if c.get('cell_type') == 'char':
                out[c['id']] = c
    sa = load(root, 'seed_admit', page) or {}
    rec = []
    for col in sa.get('seed_admit', {}).get('columns', []):
        for x in col.get('chars', []):
            g = out.get(x['id'], {})
            ev = x.get('evidence') or {}
            rec.append(dict(id=x['id'], page=page, col=col['col'], slot=x['slot'], char=x.get('char'),
                            admit=bool(x.get('admit')), channel=x.get('channel') or '',
                            grp=ev.get('group') or x.get('group') or '', cov=ev.get('cov'),
                            ctx_margin=ev.get('ctx_margin', ''), prov=x.get('provenance') or '',
                            bbox=g.get('bbox_page')))
    return rec

rows, flows, flip_list = [], {}, []
pages = sorted({int(os.path.basename(p)[1:5]) for p in glob.glob(os.path.join(B_ROOT, 'seed_admit', 'p*.json'))})
for page in pages:
    A = [r for r in chars(A_ROOT, page) if r['bbox']]
    B = [r for r in chars(B_ROOT, page) if r['bbox']]
    used = set(); pairs = []
    for a in A:
        best, bi = 0, None
        for j, b in enumerate(B):
            if j in used: continue
            v = iou(a['bbox'], b['bbox'])
            if v > best: best, bi = v, j
        if bi is not None and best >= 0.5:
            used.add(bi); pairs.append((a, B[bi], best))
        else:
            pairs.append((a, None, 0.0))
    for j, b in enumerate(B):
        if j not in used: pairs.append((None, b, 0.0))
    for a, b, v in pairs:
        ref = a or b
        flip = bool(a and b and a['admit'] and b['admit'] and a['char'] != b['char'])
        nb = b or a
        g = nb['grp']
        gid, gmode = (g.get('id', ''), g.get('mode', '')) if isinstance(g, dict) else (g or '', '')
        row = dict(id=(a or {}).get('id', ''), id_b=(b or {}).get('id', ''), page=page, col=nb['col'], slot=nb['slot'],
                   iou=round(v, 3),
                   admit_a=(a or {}).get('admit', ''), char_a=(a or {}).get('char', '') or '',
                   admit_b=(b or {}).get('admit', ''), char_b=(b or {}).get('char', '') or '',
                   flip='是' if flip else '否',
                   new_channel=(b or {}).get('channel', '') or '', new_provenance=(b or {}).get('prov', '') or '',
                   group=gid, group_mode=gmode, cov=nb['cov'], ctx_margin=nb['ctx_margin'])
        rows.append(row)
        for side, r in (('A', a), ('B', b)):
            if r:
                k = r['channel'] or '(none)'
                f = flows.setdefault(k, {'A放行': 0, 'A送审或弃权': 0, 'B放行': 0, 'B送审或弃权': 0})
                f[f'{side}放行' if r['admit'] else f'{side}送审或弃权'] += 1
        if flip:
            flip_list.append((row, a, b, (a or b)['id'].split(':')[-1]))

with open(os.path.join(OUT, 'cells.tsv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter='\t'); w.writeheader(); w.writerows(rows)
with open(os.path.join(OUT, 'group_flow.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['channel', 'A放行', 'A送审或弃权', 'B放行', 'B送审或弃权'])
    for k, v in sorted(flows.items()):
        w.writerow([k, v['A放行'], v['A送审或弃权'], v['B放行'], v['B送审或弃权']])

import numpy as np
for row, a, b, sub in flip_list:
    img = cv2.imread(os.path.join(RAW, f"{row['page']}.png"), cv2.IMREAD_GRAYSCALE)
    tag = f"p{row['page']:04d}_c{row['col']:02d}_{sub}"
    for side, r in (('a', a), ('b', b)):
        patch = crop_patch(img, r['bbox']) if img is not None else None
        if patch is not None:
            cv2.imwrite(os.path.join(OUT, 'crops', f'{tag}_{side}.png'), patch)
print('pages', len(pages), 'rows', len(rows), 'flips', len(flip_list), 'crops', len(os.listdir(os.path.join(OUT,'crops'))))
