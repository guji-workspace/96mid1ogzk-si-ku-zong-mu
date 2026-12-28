import json, os, sys, csv
W, VOL, A_ROOT, B_ROOT, OUT = sys.argv[1:6]
TARGETS = sys.argv[6].split(',')  # cell ids (base-side ids)
def J(root, step, page):
    p = os.path.join(root, step, f'p{page:04d}.json')
    return json.load(open(p)) if os.path.exists(p) else {}
def find(data, cid, key_list_path):
    pass
def walk_chars(obj):
    if isinstance(obj, dict):
        if 'id' in obj and ('char' in obj or 'align_char' in obj or 'candidates' in obj or 'ranked' in obj):
            yield obj
        for v in obj.values():
            yield from walk_chars(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from walk_chars(v)
rows = []
for tgt in TARGETS:
    cid, _, bid = tgt.partition('=')
    bid = bid or cid
    page = int(cid.split(':')[1])
    for side, root in (('A_v057', A_ROOT), ('B_v059', B_ROOT)):
        sa = J(root, 'seed_admit', page); gm = J(root, 'glyph_match', page)
        al = J(root, 'align_ref', page); cd = J(root, 'context_decide', page)
        sid = cid if side == 'A_v057' else bid
        def pick(data):
            for r in walk_chars(data):
                if r.get('id') == sid: return r
            return {}
        s = pick(sa); g = pick(gm); a = pick(al); c = pick(cd)
        ev = s.get('evidence') or {}
        grp = ev.get('group')
        rows.append(dict(
            cell=cid, side=side, id_used=sid, char=s.get('char'), admit=s.get('admit'), channel=s.get('channel'),
            provenance=s.get('provenance'), group=(grp.get('id') if isinstance(grp, dict) else grp),
            group_mode=(grp.get('mode') if isinstance(grp, dict) else None),
            verdict=g.get('verdict') or ev.get('verdict'), cov=g.get('cov', ev.get('cov')),
            glyph_top3='; '.join(f'{ch}:{sc}' for ch, sc in (g.get('candidates') or [])[:3]),
            matched_id=g.get('matched_id'), wmax=g.get('wmax'),
            align_char=a.get('align_char'), align_op=a.get('align_op'), anchored=None,
            ctx_char=c.get('char'), ctx_margin=c.get('margin'), ctx_ranked=json.dumps(c.get('ranked'), ensure_ascii=False),
            ctx_source=c.get('source'), ctx_used=c.get('used_context'), ctx_margin_seed=ev.get('ctx_margin'),
            doubts_triggered=';'.join(s.get('doubts') or []),
            evidence_keys=';'.join(sorted(ev.keys())),
            ev_occluded=json.dumps(ev.get('occluded'), ensure_ascii=False) if ev.get('occluded') else '',
            ev_lane=json.dumps(ev.get('lane'), ensure_ascii=False) if ev.get('lane') else '',
            ev_guard=json.dumps(ev.get('guard'), ensure_ascii=False) if ev.get('guard') else '',
        ))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter='\t'); w.writeheader(); w.writerows(rows)
print('rows', len(rows), 'to', OUT)
