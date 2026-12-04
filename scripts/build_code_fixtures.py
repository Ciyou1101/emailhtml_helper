#!/usr/bin/env python3
"""Create inert local layout specimens from pinned code references, not campaign previews."""
from pathlib import Path
import re,base64,json
ROOT=Path(__file__).resolve().parents[1]
def svg(width=600,height=300):
 s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}"><rect width="100%" height="100%" fill="#d9e0df"/><path d="M0 {height} L{width} 0" stroke="#b9c8c6" stroke-width="2"/></svg>'
 return 'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
def fixture(text):
 text=re.sub(r'<script\b[\s\S]*?</script>','',text,flags=re.I)
 text=re.sub(r'<link\b[^>]*>','',text,flags=re.I)
 text=re.sub(r'@import[^;]*;','',text,flags=re.I)
 text=re.sub(r'\s+on\w+\s*=\s*("[^"]*"|\x27[^\x27]*\x27)','',text,flags=re.I)
 def image(m):
  tag=m.group(0);w=re.search(r'\bwidth=["\x27](\d+)',tag);h=re.search(r'\bheight=["\x27](\d+)',tag)
  width=int(w.group(1)) if w else 600;height=int(h.group(1)) if h else max(40,width//2)
  width=max(1,min(width,1200));height=max(1,min(height,1200))
  return re.sub(r'\bsrc\s*=\s*("[^"]*"|\x27[^\x27]*\x27)',lambda _: 'src="'+svg(width,height)+'"',tag,flags=re.I)
 text=re.sub(r'<img\b[^>]*>',image,text,flags=re.I)
 text=re.sub(r'url\(\s*["\x27]?https?://[^)]*\)',lambda _: 'url("'+svg()+'")',text,flags=re.I)
 text=re.sub(r'\bhref\s*=\s*("[^"]*"|\x27[^\x27]*\x27)','href="#fixture"',text,flags=re.I)
 # Deliberately render one fixture row; no claim of template-engine validation.
 text=re.sub(r'\{\{\{?\s*[#/!^][^}]*\}\}\}?','',text)
 text=re.sub(r'\{\{\{?\s*else\s*\}\}\}?','',text)
 values={'name':'Alex','product_name':'Example','product_url':'#fixture','action_url':'#fixture','amount':'24.00','total':'24.00','receipt_id':'DEMO-001','date':'2026-12-04','trial_end_date':'2026-12-12','description':'Example item','quantity':'1','company_name':'Example','support_email':'help@example.invalid'}
 text=re.sub(r'\{\{\{?\s*([\w. -]+)\s*\}\}\}?',lambda m:values.get(m.group(1).strip(),'Example'),text)
 text=re.sub(r'<head([^>]*)>',r'<head\1><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; img-src data:; style-src \'unsafe-inline\'; font-src \'none\'; base-uri \'none\'; form-action \'none\'">',text,count=1,flags=re.I)
 return text

def main():
    index=json.loads((ROOT/'code-references/index.json').read_text())
    for c in index['cases']:
        src=(ROOT/c['path']).resolve();out=(ROOT/c['preview_html']).resolve()
        assert src.is_relative_to(ROOT) and out.is_relative_to(ROOT)
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(fixture(src.read_text()))
    print('Created '+str(len(index['cases']))+' local fixtures; source files unchanged; browser not tested')
if __name__=='__main__':main()
