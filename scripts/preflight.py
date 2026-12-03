#!/usr/bin/env python3
"""Evidence-limited repository and email checks. No network or sending."""
import hashlib
import json
import re
from pathlib import Path
from html.parser import HTMLParser

ROOT=Path(__file__).resolve().parents[1]
class Tags(HTMLParser):
    def __init__(self):
        super().__init__();self.tags=[]
    def handle_starttag(self,tag,attrs):
        self.tags.append((tag,dict(attrs)))

def existing(path):
    if not path:
        return
    p=(ROOT/path).resolve()
    assert p.is_relative_to(ROOT) and p.is_file(), 'Missing/invalid repository path: '+str(path)

def main():
    refs=json.loads((ROOT/'references/index.json').read_text())
    cases=refs['cases']
    assert len(cases)==refs['case_count']
    assert len({c['id'] for c in cases})==len(cases)
    assert len({c['source_url'].rstrip('/') for c in cases})==len(cases), 'Duplicate canonical source'
    for c in cases:
        for key in ['desktop_image','mobile_image','study_html','metadata']:
            existing(c.get(key))
        assert c.get('reference_status') and c.get('preference_status') and c.get('technical_status')
    templates=json.loads((ROOT/'templates/index.json').read_text())
    assert len(templates['templates'])==templates['production_template_count']
    email_paths=[t['path'] for t in templates['templates']]+['campaigns/birthday-2026-12/SeerQ-Birthday-Email.html']
    for path in email_paths:
        existing(path)
        content=(ROOT/path).read_text()
        assert len(content.encode())<100*1024, 'HTML too large: '+path
        assert 'data:image' not in content, 'Embedded images belong in browser previews only'
        assert not re.search(r'display\s*:\s*(flex|grid)',content)
        assert not re.search(r'<\s*(script|form)\b',content,re.I)
        parsed=Tags();parsed.feed(content)
        for tag,attrs in parsed.tags:
            if tag=='table':assert attrs.get('role')=='presentation'
            if tag=='img':
                assert all(k in attrs for k in ['alt','width','height']), path
                assert attrs['src'].startswith('{{asset_base_url}}/'), path
                existing('brand/email/'+attrs['src'].rsplit('/',1)[-1])
        # Regression: the only usable HTML CTA must not disappear with conditional blocks.
        normal=re.sub(r'<!--\[if\b.*?<!\[endif\]-->', '',content,flags=re.S|re.I)
        normal=re.sub(r'<!--.*?-->', '',normal,flags=re.S)
        tags=Tags();tags.feed(normal)
        actions=[a for tag,a in tags.tags if tag=='a' and a.get('href')=='{{birthday_gift_url}}']
        assert len(actions)==2, 'Normal CTA missing outside conditional comments: '+path
        assert '{{unsubscribe_url}}' in normal
        no_images=re.sub(r'<img\b[^>]*>', '',normal,flags=re.I)
        for fact in ['測算優惠券','諮詢優惠券','8.8','福豆','12','高級貢品','領取好禮']:
            assert fact in no_images, path+' / '+fact
    assert (ROOT/'brand/email/masters.jpg').stat().st_size<100*1024
    report={'status':'passed','reference_cases':len(cases),'research_html':sum(bool(c['study_html']) for c in cases),'desktop_references':sum(bool(c['desktop_image']) for c in cases),'mobile_references':sum(bool(c['mobile_image']) for c in cases),'production_template_count':len(templates['templates']),'component_count':len(list((ROOT/'components').glob('*.html'))),'checks':['index paths and canonical duplicates','status separation','visible HTML CTA outside conditional blocks','HTML size and image references','offer text remains without images'],'not_tested':['actual email clients','live production URL availability','conversion performance']}
    (ROOT/'validation').mkdir(exist_ok=True)
    (ROOT/'validation/repository.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report,ensure_ascii=False))

if __name__=='__main__':
    main()
