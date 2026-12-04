#!/usr/bin/env python3
"""Shortlist code sources and paired studies, with reuse boundaries visible."""
import argparse,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def search(query='',email_type='',kind='',limit=3):
    index=json.loads((ROOT/'code-references/index.json').read_text());ranked=[]
    for c in index['cases']+index['brand_studies']:
        if kind and c['kind']!=kind:continue
        if email_type and email_type not in c['email_types']:continue
        hay=json.dumps({k:c.get(k) for k in ['id','title','layout','layout_family','email_types','adaptation_notes','learn','evidence']},ensure_ascii=False).casefold()
        words=query.casefold().split();score=sum(w in hay for w in words)
        if words and not score:continue
        ranked.append((score,c))
    ranked.sort(key=lambda x:(-x[0],x[1]['id']))
    keys=['id','title','kind','layout','layout_family','email_types','path','source_url','license','license_path','desktop_image','mobile_image','preview_html','evidence','adaptation_notes','learn','limitations','reuse','status','browser_report']
    return [{k:c[k] for k in keys if k in c} for _,c in ranked[:limit]]
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--query',default='');p.add_argument('--email-type',default='');p.add_argument('--kind',choices=['licensed_engineering_source','brand_study_only'],default='');p.add_argument('--limit',type=int,default=3);a=p.parse_args()
    if not 1<=a.limit<=10:p.error('limit must be 1..10')
    print(json.dumps(search(a.query,a.email_type,a.kind,a.limit),ensure_ascii=False,indent=2))
