import importlib.util
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
def load(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/'scripts'/f'{name}.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
module=load('configure_email');preflight=load('preflight')
A='<p>North Books {{recipient}}</p><img src="{{logo_url}}"><a href="{{shop_url}}">Shop</a><a href="{{shop_url}}">Shop again</a><a href="{{help_url}}">Help</a>'
B='<p>Studio Cloud</p><img src="{{asset_base_url}}/dashboard.png"><a href="{{workspace_url}}">Open workspace</a>'
class LinkConfigurationTests(unittest.TestCase):
    def test_missing_links_preserve_source(self):
        result,report=module.configure_email(A,{})
        self.assertEqual(result,A);self.assertEqual(report['status'],'awaiting_urls')
    def test_two_brands_multiple_ctas_and_query_escaping(self):
        result,report=module.configure_email(A,{'urls':{'shop_url':'https://books.example/shop?a=1&b=2','help_url':'https://books.example/help'},'image_urls':{'logo_url':'https://books.example/logo.png'},'personalization_fields':['recipient']})
        self.assertEqual(result.count('href="https://books.example/shop?a=1&amp;b=2"'),2)
        self.assertIn('{{recipient}}',result);self.assertEqual(report['status'],'ready_for_inbox_test');self.assertFalse(report['inbox_tested'])
        other,_=module.configure_email(B,{'asset_base_url':'https://cloud.example/assets/','urls':{'workspace_url':'https://cloud.example/workspace'}})
        self.assertNotIn('books.example',other);self.assertNotIn('cloud.example',result)
        self.assertIn('https://cloud.example/assets/dashboard.png',other)
    def test_arbitrary_image_file_override_wins(self):
        result,_=module.configure_email(B,{'asset_base_url':'https://cdn.example/files/','image_urls':{'dashboard.png':'https://other.example/custom.png'}})
        self.assertIn('https://other.example/custom.png',result);self.assertNotIn('files/dashboard.png',result)
    def test_unsafe_urls_typos_and_wrong_image_context(self):
        configs=[{'urls':{'shop_url':u}} for u in ['javascript:alert(1)','https://u:p@example.com','https://example.com:bad','https://exa mple.com','https://example.com\\evil','https://example.com/\n']]
        configs += [{'urls':{'shpo_url':''}},{'image_urls':{'logo_url':'http://example.com/logo'}},{'image_urls':{'shop_url':'https://example.com'}},{'asset_base_url':'https://example.com/?a=1'}]
        for config in configs:
            with self.subTest(config=config),self.assertRaises(ValueError):module.configure_email(A,config)
    def test_unfilled_content_is_not_send_ready(self):
        result,report=module.configure_email('<p>{{headline}}</p>',{})
        self.assertEqual(report['status'],'awaiting_content')
    def test_cli_requires_explicit_input(self):
        import subprocess,sys
        r=subprocess.run([sys.executable,str(ROOT/'scripts/configure_email.py'),'--config','missing.json','--output','out.html'],capture_output=True,text=True)
        self.assertNotEqual(r.returncode,0);self.assertIn('--input',r.stderr)
    def test_transactional_template_without_cta_or_gifts(self):
        spec={'validation':{'required_link_fields':[],'require_unsubscribe':False}}
        preflight.check_email('<html><body><table role="presentation"><tr><td>Order confirmed</td></tr></table></body></html>',spec,'test receipt')
    def test_required_cta_cannot_hide_in_comments(self):
        with self.assertRaises(AssertionError):
            preflight.check_email('<!--[if mso]><a href="{{go_url}}">Open</a><![endif]-->',{'validation':{'required_link_fields':['go_url']}},'test CTA')
if __name__=='__main__':unittest.main()
