import json, sys, os
from open_guji_cv.shadow.gate import ShadowGate
from open_guji_cv.shadow.model import load_model
from open_guji_cv.shadow.signals import load_context, CellEvidence
W, DB, A_ROOT, B_ROOT = sys.argv[1:5]
CELLS = [('vol14:98:7:17', 98), ('vol14:215:9:17', 215), ('vol14:117:9:21', 117)]
def J(root, step, page):
    p = os.path.join(root, step, f'p{page:04d}.json')
    return json.load(open(p))[step] if os.path.exists(p) else {}
def walk(o, acc):
    if isinstance(o, dict):
        if 'id' in o and ('char' in o or 'candidates' in o or 'align_char' in o):
            acc.setdefault(o['id'], {}).update(o)
        for v in o.values(): walk(v, acc)
    elif isinstance(o, list):
        for v in o: walk(v, acc)
    return acc
ctx = load_context(DB)
gate = ShadowGate(load_model(), ctx, 0.8)
for cid, page in CELLS:
    for side, root in (('A_v057', A_ROOT), ('B_v059', B_ROOT)):
        gm = walk(J(root, 'glyph_match', page), {}); rc = walk(J(root, 'rare_candidates', page), {})
        al = walk(J(root, 'align_ref', page), {}); sa = walk(J(root, 'seed_admit', page), {})
        g = gm.get(cid, {}); r = rc.get(cid, {}); a = al.get(cid, {}); s = sa.get(cid, {})
        ev = CellEvidence(id=cid, lib=[(c, v) for c, v in (g.get('candidates') or [])],
                          rare=[(x['char'], x['score']) for x in (r.get('candidates') or [])],
                          ref=a.get('align_char'), cur=s.get('char'))
        v = gate.judge(ev)
        print(cid, side, 'cur', s.get('char'), 'lib', ev.lib[:3], 'ref', ev.ref, '->', 'veto' if v.veto else 'no-veto', v.reason, v.pick, None if v.conf is None else round(v.conf, 4), 'cur_conf', None if v.cur_conf is None else round(v.cur_conf, 4))
