#!/usr/bin/env python3
"""Fill only supplied link/image URLs; leave missing values as explicit placeholders."""
import argparse
import html
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_EMAIL = ROOT / 'campaigns/birthday-2026-12/SeerQ-Birthday-Email.html'
IMAGE_FILES = {
    'logo':'seerq-logo.png', 'masters':'masters.jpg',
    'reading_coupon':'reading-coupon.png', 'consult_coupon':'consult-coupon.png',
    'lucky_beans':'lucky-beans.png', 'offering_gift':'offering-gift.png',
}

def checked_url(value, key, https_only=False):
    if not isinstance(value,str):
        raise ValueError(f'{key} must be a URL string')
    if not value:
        return ''
    if value != value.strip() or any(ord(c)<32 or ord(c)==127 for c in value):
        raise ValueError(f'{key} contains whitespace/control characters')
    parsed = urlsplit(value)
    schemes = ['https'] if https_only else ['https','http']
    if parsed.scheme.lower() not in schemes or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError(f'{key} must be an absolute {"HTTPS" if https_only else "HTTP(S)"} URL without credentials')
    return value

def configure_email(source, config):
    if not isinstance(config,dict):
        raise ValueError('Link configuration must be a JSON object')
    unknown = set(config) - {'birthday_gift_url','unsubscribe_url','asset_base_url','image_urls','status'}
    if unknown:
        raise ValueError('Unknown configuration keys: '+', '.join(sorted(unknown)))
    images = config.get('image_urls',{})
    if not isinstance(images,dict) or set(images)-set(IMAGE_FILES):
        raise ValueError('image_urls contains unknown image keys or is not an object')
    replacements = {}
    for key, filename in IMAGE_FILES.items():
        url = checked_url(images.get(key,''), 'image_urls.'+key, https_only=True)
        if url:
            replacements['{{asset_base_url}}/'+filename] = url
    for key in ['birthday_gift_url','unsubscribe_url','asset_base_url']:
        value = checked_url(config.get(key,''), key, https_only=(key=='asset_base_url'))
        if value:
            if key=='asset_base_url':
                parsed=urlsplit(value)
                if parsed.query or parsed.fragment:
                    raise ValueError('asset_base_url must be a directory URL without query/fragment')
                value=value.rstrip('/')
            replacements['{{'+key+'}}'] = value
    result=source
    for token, value in replacements.items():
        result=result.replace(token,html.escape(value,quote=True))
    remaining=sorted(set(re.findall(r'\{\{[a-z_]+\}\}',result)) - {'{{user_name}}'})
    return result, {'replaced_fields':sorted(replacements), 'remaining_configuration_placeholders':remaining,'status':'awaiting_urls' if remaining else 'ready_for_inbox_test','url_availability_checked':False,'inbox_tested':False}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config',required=True,type=Path)
    p.add_argument('--input',default=DEFAULT_EMAIL,type=Path)
    p.add_argument('--output',required=True,type=Path)
    p.add_argument('--overwrite',action='store_true')
    args=p.parse_args()
    source=args.input.read_text(encoding='utf-8')
    result,report=configure_email(source,json.loads(args.config.read_text(encoding='utf-8')))
    if args.output.resolve()==args.input.resolve():
        p.error('Use a separate output path so the source template stays reviewable')
    if args.output.exists() and not args.overwrite:
        p.error('Output exists; choose a new path or explicitly use --overwrite')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(result,encoding='utf-8')
    args.output.with_suffix('.links-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'output':str(args.output),**report},ensure_ascii=False))

if __name__=='__main__':
    main()
