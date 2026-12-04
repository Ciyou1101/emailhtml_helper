#!/usr/bin/env python3
"""Inspect local code-layout fixtures in Chromium; never send or load external assets."""
import argparse,json
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--chromium',help='Optional Chromium executable; otherwise use Playwright installation')
    p.add_argument('--screenshots',default='C03,C05,C11,C16,C19,C20')
    args=p.parse_args();chosen=set(args.screenshots.split(','))
    folder=ROOT/'code-references';index=json.loads((folder/'index.json').read_text());reports=[]
    (folder/'screenshots').mkdir(exist_ok=True)
    with sync_playwright() as pw:
        options={'headless':True,'args':['--no-sandbox']}
        if args.chromium:options['executable_path']=args.chromium
        browser=pw.chromium.launch(**options)
        context=browser.new_context(device_scale_factor=1)
        context.route('**/*',lambda route:route.continue_() if route.request.url.startswith(('file:','data:')) else route.abort())
        page=context.new_page()
        for case in index['cases']:
            checks=[]
            for width in [600,375,320]:
                page.set_viewport_size({'width':width,'height':800})
                page.goto((ROOT/case['preview_html']).as_uri(),wait_until='load')
                measurement=page.evaluate('''() => ({viewport:innerWidth,scroll_width:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight,images:document.images.length,failed_images:[...document.images].filter(x=>!x.complete||!x.naturalWidth).length,links:document.querySelectorAll('a').length})''')
                measurement['horizontal_overflow']=measurement['scroll_width']>width+1
                if case['id'] in chosen and width in [600,375]:
                    path=f"code-references/screenshots/{case['id']}-{width}.jpg";page.screenshot(path=str(ROOT/path),type='jpeg',quality=72,full_page=True);measurement['screenshot']=path
                checks.append(measurement)
            report={'id':case['id'],'checks':checks};reports.append(report)
            case['browser_report']='code-references/browser-report.json'
            case['status']='source_verified_browser_fixture_checked'
            print(case['id'],[(x['viewport'],x['horizontal_overflow']) for x in checks],flush=True)
        browser.close()
    report={'date':'2026-12-04','renderer':'headless Chromium; native viewport media queries','scope':'22 local source-layout fixtures at 600/375/320 CSS px','fixture_transformations':['external images replaced by neutral inline SVGs','external fonts/styles blocked','links inert','template directives removed; one example row and synthetic values; not platform engine validation'],'actual_email_clients_tested':False,'brand_visual_fidelity_tested':False,'reports':reports}
    (folder/'browser-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    (folder/'index.json').write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
