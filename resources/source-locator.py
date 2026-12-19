# Chemical Thermodynamics · Founding team
# Skill design and implementation: @wengzige
# Contributed exercise materials: Jiahe Chen (@kiritokazuto-001)
# SPDX-License-Identifier: LicenseRef-Chemical-Thermodynamics-NC-1.0 — see ../LICENSE
"""Exact-edition locator. Python 3.9+, PyMuPDF. No network. No implicit mapping to other editions."""
import argparse, hashlib, json, re, sys
from pathlib import Path
import pymupdf as fitz
EXPECTED="05165c0c1c7f39e8ca8a6fd36524c4021cbaf820bd343e5e38411e4357b05aca"
a=argparse.ArgumentParser(description=__doc__);a.add_argument("pdf");a.add_argument("query",nargs="?");a.add_argument("--printed-page",type=int);a.add_argument("--pdf-page",type=int);a.add_argument("--limit",type=int,default=10);a.add_argument("--render",type=Path);args=a.parse_args()
try:
    p=Path(args.pdf); actual=hashlib.sha256(p.read_bytes()).hexdigest()
    if actual!=EXPECTED: raise ValueError("source hash mismatch: do not apply the known page mapping to another edition")
    d=fitz.open(p)
    if len(d)!=382: raise ValueError("unexpected page count")
    if not 1<=args.limit<=100: raise ValueError("limit must be 1..100")
    def rec(i,count=None):return {"pdf_page":i,"printed_page":i-15 if 16<=i<=381 else None,**({"matches":count} if count is not None else {})}
    if sum(x is not None for x in (args.query,args.printed_page,args.pdf_page))!=1:raise ValueError("provide exactly one of query, --printed-page, --pdf-page")
    if args.printed_page is not None:
        if not 1<=args.printed_page<=366:raise ValueError("printed page outside 1..366")
        hits=[rec(args.printed_page+15)]
    elif args.pdf_page is not None:
        if not 1<=args.pdf_page<=len(d):raise ValueError("PDF page out of range")
        hits=[rec(args.pdf_page)]
    else:
        q="".join(args.query.casefold().split())
        if not q:raise ValueError("query cannot be empty")
        hits=[]
        for i,page in enumerate(d):
            t="".join(page.get_text().casefold().split());count=t.count(q)
            if count:hits.append(rec(i+1,count))
        hits.sort(key=lambda r:(-r["matches"],r["pdf_page"]));hits=hits[:args.limit]
    if args.render:
        if len(hits)!=1:raise ValueError("render requires exactly one selected page")
        if args.render.suffix.lower()!=".png":raise ValueError("render path must end in .png")
        if args.render.exists():raise ValueError("refuse overwrite of existing image")
        d[hits[0]["pdf_page"]-1].get_pixmap(matrix=fitz.Matrix(2,2),alpha=False).save(args.render)
    print(json.dumps({"status":"source_verified","pdf_sha256":actual,"hits":hits,"note":"locations only; inspect original formula or table image before citing exact content"},ensure_ascii=False,indent=2))
except (ValueError,OSError,RuntimeError) as e:
    print(json.dumps({"status":"rejected","reason":str(e)},ensure_ascii=False));sys.exit(2)
