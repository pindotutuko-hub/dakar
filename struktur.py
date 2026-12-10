# Cetak struktur data (nama field, tipe, jumlah) tanpa isi nilai
import json, sys
def walk(x, path='', depth=0, seen=None):
    seen = seen if seen is not None else set()
    if depth > 6: return
    if isinstance(x, dict):
        key = (path, 'dict', tuple(sorted(x.keys()))[:40])
        if key in seen: return
        seen.add(key)
        print(f'{path or "."}: dict {len(x)} keys -> {sorted(x.keys())[:25]}')
        for k, v in list(x.items())[:3] if len(x) > 25 else x.items():
            walk(v, f'{path}.{k}', depth+1, seen)
    elif isinstance(x, list):
        print(f'{path}: list[{len(x)}]')
        if x: walk(x[0], path + '[0]', depth+1, seen)
    else:
        t = type(x).__name__
        if path.count('.') < 8 and (path, t) not in seen:
            seen.add((path, t)); print(f'{path}: {t}' + (f' len={len(x)}' if isinstance(x, str) else ''))
for f in sys.argv[1:]:
    print('=====', f); walk(json.load(open(f))['data'])
