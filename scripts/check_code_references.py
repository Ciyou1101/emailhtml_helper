#!/usr/bin/env python3
"""Check provenance and evidence, without treating upstream samples as send-ready."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def check(index=None):
    index=index or json.loads((ROOT/'code-references/index.json').read_text())
    assert len(index['cases'])==index['licensed_source_count']
    assert len(index['brand_studies'])==index['brand_study_count']
    assert len({c['id'] for c in index['cases']+index['brand_studies']})==len(index['cases'])+len(index['brand_studies'])
    seen=set()
    for c in index['cases']+index['brand_studies']:
        path=(ROOT/c['path']).resolve();assert path.is_relative_to(ROOT) and path.is_file()
        text=path.read_text();lines=text.splitlines()
        for e in c['evidence']:assert e['anchor'] in lines[e['line']-1],c['id']+' evidence moved'
        assert c['inbox_tested'] is False
        if c['kind']=='licensed_engineering_source':
            b=path.read_bytes();assert hashlib.sha256(b).hexdigest()==c['sha256']
            assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==c['upstream_git_blob_sha'],c['id']+' differs from pinned source'
            assert c['source_commit'] in c['source_url']
            assert c['upstream_git_blob_sha'] not in seen,'Duplicate exact upstream HTML'
            seen.add(c['upstream_git_blob_sha'])
            assert c['license']=='MIT' and (ROOT/c['license_path']).is_file()
            assert (ROOT/c['preview_html']).is_file()
        else:
            assert c['reuse'].startswith('study structure only')
            assert (ROOT/c['desktop_image']).is_file()
    report={'status':'passed','licensed_html_sources':len(index['cases']),'source_projects':index['source_project_count'],'annotated_brand_studies':len(index['brand_studies']),'actual_email_clients_tested':False,'checks':['exact pinned upstream blob and SHA256','source license notices present','unique IDs and exact HTML blobs','code evidence anchors and line numbers','paired study paths and reuse boundaries']}
    return report
if __name__=='__main__':
    report=check();(ROOT/'validation/code-references.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False))
