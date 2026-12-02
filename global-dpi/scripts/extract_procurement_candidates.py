#!/usr/bin/env python3
"""Candidate extraction from a locally downloaded procurement CSV; never treats candidates as awards."""
import argparse, csv, hashlib, json, re, unicodedata
from pathlib import Path
PATTERNS = {
 "identity": r"digital identit|digital id\b|national id\b|civil registration|civil registry|biometric|\babis\b|\bafis\b|credential|\bekyc\b|authenticat|etat civil|identificacion|registro civil|identificacao",
 "payments": r"instant payment|payment switch|interbank settlement|iso 20022|pagos instantaneos|pagamentos instantaneos|paiements? instantanes?",
 "data_exchange": r"interoperab|data exchange|service bus|api gateway|intercambio de datos|echange de donnees|once.only"
}
def normalized(s):
 return "".join(c for c in unicodedata.normalize("NFKD", s.lower()) if not unicodedata.combining(c))
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument("input",type=Path); ap.add_argument("output",type=Path)
 ap.add_argument("--description-column",required=True)
 ap.add_argument("--source-url",required=True)
 ap.add_argument("--snapshot",required=True)
 args=ap.parse_args()
 digest=hashlib.sha256()
 with args.input.open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): digest.update(b)
 total=selected=0
 with args.input.open(encoding="utf-8-sig",newline="") as src,args.output.open("w",encoding="utf-8",newline="") as dst:
  r=csv.DictReader(src)
  if args.description_column not in (r.fieldnames or []): raise SystemExit("Description column missing; inspect source schema")
  added=["dpi_candidate_pillars","dpi_review_status","dpi_source_row","dpi_source_url","dpi_snapshot"]
  if set(added)&set(r.fieldnames): raise SystemExit("Reserved column collision")
  w=csv.DictWriter(dst,fieldnames=r.fieldnames+added);w.writeheader()
  for i,row in enumerate(r,2):
   total+=1
   value=normalized(row.get(args.description_column) or "")
   hits=[k for k,p in PATTERNS.items() if re.search(p,value)]
   if hits:
    selected+=1; w.writerow(dict(row,dpi_candidate_pillars=";".join(hits),dpi_review_status="unreviewed",dpi_source_row=i,dpi_source_url=args.source_url,dpi_snapshot=args.snapshot))
 args.output.with_suffix(".manifest.json").write_text(json.dumps({"input_sha256":digest.hexdigest(),"rows_scanned":total,"candidate_rows":selected,"snapshot":args.snapshot,"source_url":args.source_url,"status":"unreviewed candidates; not a market dataset"},indent=2)+"\n")
if __name__=="__main__":main()
