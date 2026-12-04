#!/usr/bin/env python3
"""Configure explicitly selected email URLs without inheriting any brand or campaign."""
import argparse
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

TOKEN = re.compile(r'\{\{\s*([A-Za-z_][A-Za-z0-9_.-]*)\s*\}\}')

class URLAttributes(HTMLParser):
    def __init__(self):
        super().__init__(); self.values=[]
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ('href','src','background') and value:
                self.values.append((key,value))

def checked_url(value, key, https_only=False):
    if not isinstance(value,str):
        raise ValueError(f'{key} must be a URL string')
    if not value:
        return ''
    if any(c.isspace() or ord(c)<32 or ord(c)==127 for c in value) or '\\' in value:
        raise ValueError(f'{key} contains whitespace/control characters or backslashes')
    try:
        parsed=urlsplit(value)
        port=parsed.port  # Reject malformed ports even when a hostname exists.
        valid=parsed.scheme.lower() in (['https'] if https_only else ['https','http']) and parsed.hostname and not parsed.username and not parsed.password
    except ValueError as exc:
        raise ValueError(f'{key} is malformed') from exc
    if not valid:
        raise ValueError(f'{key} must be an absolute {"HTTPS" if https_only else "HTTP(S)"} URL without credentials')
    return value

def configure_email(source, config):
    if not isinstance(config,dict):
        raise ValueError('Link configuration must be a JSON object')
    unknown=set(config)-{'urls','image_urls','asset_base_url','status','personalization_fields'}
    if unknown:
        raise ValueError('Unknown configuration keys: '+', '.join(sorted(unknown)))
    parser=URLAttributes();parser.feed(source)
    attributes=parser.values
    urls=config.get('urls',{});images=config.get('image_urls',{})
    if not isinstance(urls,dict) or not isinstance(images,dict):
        raise ValueError('urls and image_urls must be objects')
    personal=config.get('personalization_fields',[])
    if not isinstance(personal,list) or any(not isinstance(x,str) for x in personal):
        raise ValueError('personalization_fields must be an array of variable names')
    replacements={}
    tokens={m.group(1):m.group(0) for m in TOKEN.finditer(source)}
    for mapping,is_image in [(urls,False),(images,True)]:
        for key,value in mapping.items():
            if not isinstance(key,str):raise ValueError('Mapping keys must be strings')
            token=tokens.get(key)
            # Support explicit per-file overrides of a shared asset directory.
            if is_image and not token and '{{asset_base_url}}/'+key in source:
                token='{{asset_base_url}}/'+key
            applicable=[kind for kind,v in attributes if token and token in v]
            if not applicable:raise ValueError('Unknown URL/image field: '+key)
            if is_image and not any(k in ('src','background') for k in applicable):
                raise ValueError('image_urls key is not an image field: '+key)
            image_context=is_image or any(k in ('src','background') for k in applicable)
            value=checked_url(value,key,https_only=image_context)
            if value:
                if token in replacements and replacements[token]!=value:raise ValueError('Conflicting mapping: '+key)
                replacements[token]=value
    base=checked_url(config.get('asset_base_url',''),'asset_base_url',https_only=True)
    if base:
        parsed=urlsplit(base)
        if parsed.query or parsed.fragment:raise ValueError('asset_base_url must be a directory without query/fragment')
        if '{{asset_base_url}}' not in source:raise ValueError('No asset_base_url placeholder in source')
        replacements['{{asset_base_url}}']=base.rstrip('/')
    result=source
    # Longer filename overrides win over the shared directory replacement.
    for token in sorted(replacements,key=len,reverse=True):
        result=result.replace(token,html.escape(replacements[token],quote=True))
    parser=URLAttributes();parser.feed(result)
    remaining=sorted({m.group(0) for _,v in parser.values for m in TOKEN.finditer(v) if m.group(1) not in personal})
    remaining_content=sorted({m.group(0) for m in TOKEN.finditer(result) if m.group(1) not in personal}-set(remaining))
    status='awaiting_urls' if remaining else 'awaiting_content' if remaining_content else 'ready_for_inbox_test'
    return result,{'replaced_fields':sorted(replacements),'remaining_configuration_placeholders':remaining,'remaining_content_placeholders':remaining_content,'status':status,'url_availability_checked':False,'inbox_tested':False}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',required=True,type=Path)
    p.add_argument('--config',required=True,type=Path)
    p.add_argument('--output',required=True,type=Path)
    p.add_argument('--overwrite',action='store_true')
    args=p.parse_args()
    result,report=configure_email(args.input.read_text(),json.loads(args.config.read_text()))
    if args.output.resolve()==args.input.resolve():p.error('Choose a separate output path')
    if args.output.exists() and not args.overwrite:p.error('Output exists; choose a new path or use --overwrite')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(result)
    args.output.with_suffix('.links-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'output':str(args.output),**report},ensure_ascii=False))

if __name__=='__main__':main()
