#!/usr/bin/env python3
"""Metadata-driven static checks; no brand defaults, network access, or sending."""
import json
import re
from pathlib import Path
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parents[1]
class Tags(HTMLParser):
    def __init__(self):super().__init__();self.tags=[]
    def handle_starttag(self,tag,attrs):self.tags.append((tag,dict(attrs)))
def existing(path):
    if not path:return
    p=(ROOT/path).resolve()
    assert p.is_relative_to(ROOT) and p.is_file(),'Missing/invalid repository path: '+str(path)
def check_email(content,spec,path):
    assert len(content.encode())<100*1024,'HTML too large: '+path
    assert 'data:image' not in content,'Embedded images belong in previews only'
    assert not re.search(r'display\s*:\s*(flex|grid)',content)
    assert not re.search(r'<\s*(script|form)\b',content,re.I)
    parsed=Tags();parsed.feed(content)
    for tag,a in parsed.tags:
        if tag=='table':assert a.get('role')=='presentation',path
        if tag=='img':
            assert all(k in a for k in ['src','alt','width','height']),path
            assert a['src'].startswith(('{{','https://')),path
            if spec.get('image_directory'):
                existing(spec['image_directory']+'/'+a['src'].rsplit('/',1)[-1])
    normal=re.sub(r'<!--.*?-->','',content,flags=re.S)
    parsed=Tags();parsed.feed(normal)
    rules=spec.get('validation',{})
    for field in rules.get('required_link_fields',[]):
        assert any(t=='a' and a.get('href')=='{{'+field+'}}' for t,a in parsed.tags),'Missing visible link: '+path+' / '+field
    for field in rules.get('required_image_fields',[]):
        assert any(t=='img' and a.get('src')=='{{'+field+'}}' for t,a in parsed.tags),'Missing image: '+field
    if rules.get('require_unsubscribe'):assert '{{unsubscribe_url}}' in normal,path
    if rules.get('minimum_primary_cta_count'):
        token='{{'+rules['primary_cta_field']+'}}'
        assert sum(t=='a' and a.get('href')==token for t,a in parsed.tags)>=rules['minimum_primary_cta_count'],path
    no_images=re.sub(r'<img\b[^>]*>','',normal,flags=re.I)
    for fact in rules.get('required_text',[]):assert fact in no_images,path+' / '+fact

def main():
    from check_code_references import check
    code_report=check()
    refs=json.loads((ROOT/'references/index.json').read_text());cases=refs['cases']
    assert len(cases)==refs['case_count']
    assert len({c['id'] for c in cases})==len(cases)
    assert len({c['source_url'].rstrip('/') for c in cases})==len(cases),'Duplicate canonical source'
    for c in cases:
        for key in ['desktop_image','mobile_image','study_html','metadata']:existing(c.get(key))
        assert c.get('reference_status') and c.get('preference_status') and c.get('technical_status')
    templates=json.loads((ROOT/'templates/index.json').read_text())
    assert len(templates['templates'])==templates['engineering_template_count']
    examples=json.loads((ROOT/'examples/index.json').read_text())['examples']
    for spec in templates['templates']+examples:
        existing(spec['path']);check_email((ROOT/spec['path']).read_text(),spec,spec['path'])
    report={'status':'passed','licensed_code_sources':code_report['licensed_html_sources'],'annotated_brand_code_studies':code_report['annotated_brand_studies'],'reference_cases':len(cases),'research_html':sum(bool(c['study_html']) for c in cases),'desktop_references':sum(bool(c['desktop_image']) for c in cases),'mobile_references':sum(bool(c['mobile_image']) for c in cases),'engineering_template_count':len(templates['templates']),'isolated_historical_examples':len(examples),'component_count':len(list((ROOT/'components').glob('*.html'))),'checks':['reference paths and canonical duplicates','separate reference/preference/technical status','per-template required visible links and images','HTML size and static structure','historical facts checked only for declared historical example'],'not_tested':['native browser viewport checks (runtime unavailable)','actual email clients','live production URL availability','conversion performance']}
    (ROOT/'validation/repository.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False))
if __name__=='__main__':main()
