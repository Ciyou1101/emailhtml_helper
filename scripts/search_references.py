#!/usr/bin/env python3
"""Return a small, ranked shortlist instead of loading the entire reference pack."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def search(query='', category='', limit=3, industry='', email_type=''):
    cases = json.loads((ROOT / 'references/index.json').read_text())['cases']
    terms = query.casefold().split()
    ranked = []
    for case in cases:
        if industry and industry.casefold() not in case.get('industry','').casefold():
            continue
        if email_type and email_type.casefold() != case.get('email_type','').casefold():
            continue
        if category and category.casefold() not in case['category'].casefold():
            continue
        haystack = ' '.join(str(case.get(k,'')) for k in ['id','brand','title','category','industry','email_type','visual_style','learn','section_flow']).casefold()
        score = sum(1 for term in terms if term in haystack)
        if terms and not score:
            continue
        ranked.append((score, case))
    ranked.sort(key=lambda x: (-x[0], x[1]['id']))
    fields = ['id','brand','category','industry','email_type','visual_style','learn','boundary','source_url','desktop_image','mobile_image','study_html','reference_status','preference_status','technical_status']
    return [{k: case.get(k) for k in fields} for _,case in ranked[:limit]]

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--query', default='')
    parser.add_argument('--category', default='')
    parser.add_argument('--limit', type=int, default=3)
    parser.add_argument('--industry', default='')
    parser.add_argument('--email-type', default='')
    args = parser.parse_args()
    if not 1 <= args.limit <= 10:
        parser.error('--limit must be between 1 and 10')
    print(json.dumps(search(args.query,args.category,args.limit,args.industry,args.email_type),ensure_ascii=False,indent=2))
