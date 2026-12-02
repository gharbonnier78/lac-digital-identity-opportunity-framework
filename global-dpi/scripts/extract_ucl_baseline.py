import csv,json,sys,hashlib
from pathlib import Path
from collections import Counter
if len(sys.argv)!=4: raise SystemExit("usage: python extract_ucl_baseline.py identity.json payment.json exchange.json")
out={}
for i,arg in enumerate(sys.argv[1:]):
 p=Path(arg); raw=p.read_bytes()
 print(p,hashlib.sha256(raw).hexdigest(),file=sys.stderr)
 for r in json.loads(raw):
  iso=r.get("iso3")
  if not iso or iso=="NA": continue
  v=out.setdefault(iso,[0,0,0])
  if str(r.get("count_for_dpi"))=="1":v[i]=1
w=csv.writer(sys.stdout)
w.writerow(["iso3","identity_qualifies","payments_qualify","data_exchange_qualifies","qualifying_pillar_count","archetype_bits","source_snapshot"])
for iso,v in sorted(out.items()):w.writerow([iso,*v,sum(v),"".join(map(str,v)),"2026-11-06"])
print(Counter(sum(v) for v in out.values()),file=sys.stderr)
