"""Scrive statistiche/<data>.json con i soli totali del giorno.
Tiene solo chiavi brevi (lettere minuscole, numeri, _) con valori interi: nient'altro passa."""
import json, re, sys, datetime
d, src = sys.argv[1], sys.argv[2]
raw = json.load(open(src)) or {}
if not isinstance(raw, dict):
    raw = {}
tot = {k: int(v) for k, v in sorted(raw.items())
       if re.fullmatch(r'[a-z0-9_]{1,20}', str(k)) and isinstance(v, (int, float)) and v >= 0}
out = {
    'data': d,
    'totali': tot,
    'fonte': 'Firebase, nodo statistiche/' + d,
    'salvato': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
}
with open(f'statistiche/{d}.json', 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
    f.write('\n')
print(json.dumps(out, ensure_ascii=False))
