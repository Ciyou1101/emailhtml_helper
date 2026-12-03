#!/usr/bin/env python3
"""Optional static renderer for the current birthday template; not an inbox test."""
import argparse
import json
import math
import re
from pathlib import Path

def main():
    import fitz
    from weasyprint import HTML
    root=Path(__file__).resolve().parents[1]
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',type=Path,default=root/'campaigns/birthday-2026-12/SeerQ-Birthday-Preview.html')
    p.add_argument('--output-dir',type=Path,default=root/'campaigns/birthday-2026-12')
    args=p.parse_args();args.output_dir.mkdir(parents=True,exist_ok=True)
    source=args.input.read_text()
    mobile=re.search(r'@media screen and \(max-width:480px\)\{(.*?)\n\}',source,re.S).group(1)
    narrow=re.search(r'@media screen and \(max-width:359px\)\{(.*?)\n\}',source,re.S).group(1)
    checks=[]
    for width,name in [(600,'preview-desktop.png'),(375,'preview-mobile.png'),(320,'preview-320.png')]:
        rules=f'@page{{size:{width}px 7000px;margin:0}} html,body{{margin:0;padding:0}}'
        if width<=480:rules+=mobile
        if width<=359:rules+=narrow
        text=source.replace('</head>','<style>'+rules+'</style></head>')
        doc=HTML(string=text,base_url=str(args.input.parent)).render(presentational_hints=True)
        wrappers=[b for b in doc.pages[0]._page_box.descendants() if getattr(b,'element_tag',None)=='table' and b.position_x==0]
        height=math.ceil(max(b.position_y+b.margin_height() for b in wrappers))+2
        text=text.replace('</head>',f'<style>@page{{size:{width}px {height}px;margin:0}}</style></head>')
        doc=HTML(string=text,base_url=str(args.input.parent)).render(presentational_hints=True)
        overflow=[b.text for b in doc.pages[0]._page_box.descendants() if b.__class__.__name__=='TextBox' and b.position_x+b.width>width+1]
        assert not overflow,(width,overflow)
        pdf=fitz.open(stream=doc.write_pdf(),filetype='pdf');assert len(pdf)==1
        extracted=re.sub(r'\s+','',pdf[0].get_text())
        for token in ['生日快樂','測算優惠券','諮詢優惠券','福豆','高級貢品','領取好禮','取消訂閱']:
            assert token in extracted,(width,token)
        pdf[0].get_pixmap(matrix=fitz.Matrix(2,2),alpha=False).save(args.output_dir/name)
        checks.append({'width':width,'height':height,'text_overflow':False})
    report={'renderer':'WeasyPrint with presentational hints and manually applied width rules','checks':checks,'actual_browser_tested':False,'actual_email_clients_tested':False,'production_urls':'placeholders'}
    (args.output_dir/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report,ensure_ascii=False))

if __name__=='__main__':
    main()
