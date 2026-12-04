#!/usr/bin/env python3
"""Optional static print preview of an explicit local HTML file; not an inbox test."""
import argparse,json
from pathlib import Path

def main():
    from weasyprint import HTML,CSS
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',required=True,type=Path)
    p.add_argument('--output',required=True,type=Path,help='PDF output path')
    p.add_argument('--width',type=int,default=600)
    args=p.parse_args()
    if not 240<=args.width<=1200:p.error('width must be 240..1200')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    HTML(filename=str(args.input),media_type='screen').write_pdf(str(args.output),stylesheets=[CSS(string=f'@page{{size:{args.width}px 8000px;margin:0}}')],presentational_hints=True)
    report={'renderer':'WeasyPrint static print preview','width':args.width,'responsive_viewport_verified':False,'actual_browser_tested':False,'actual_email_clients_tested':False,'limitations':['CSS viewport media queries may differ from browsers','remote images depend on current access','page height is a fixed print canvas']}
    args.output.with_suffix('.render-report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report))
if __name__=='__main__':main()
