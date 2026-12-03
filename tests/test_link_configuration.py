import importlib.util
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('configure_email',ROOT/'scripts/configure_email.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
SOURCE=(ROOT/'campaigns/birthday-2026-12/SeerQ-Birthday-Email.html').read_text()

class LinkConfigurationTests(unittest.TestCase):
    def test_missing_urls_remain_explicitly_unconfigured(self):
        result,report=module.configure_email(SOURCE,{})
        self.assertEqual(result,SOURCE)
        self.assertEqual(report['status'],'awaiting_urls')
        self.assertIn('{{birthday_gift_url}}',report['remaining_configuration_placeholders'])

    def test_both_buttons_updated_and_user_variable_preserved(self):
        url='https://example.com/birthday?batch=12&source=email'
        result,report=module.configure_email(SOURCE,{'birthday_gift_url':url})
        self.assertEqual(result.count('href="https://example.com/birthday?batch=12&amp;source=email"'),2)
        self.assertIn('{{user_name}}',result)
        self.assertIn('{{unsubscribe_url}}',result)
        self.assertNotIn('javascript:',result)

    def test_individual_image_urls_do_not_require_shared_directory(self):
        images={key:'https://images.example.com/'+key+'.png' for key in module.IMAGE_FILES}
        result,report=module.configure_email(SOURCE,{'image_urls':images,'birthday_gift_url':'https://example.com/gift','unsubscribe_url':'https://example.com/unsubscribe'})
        self.assertNotIn('{{asset_base_url}}',result)
        self.assertEqual(report['status'],'ready_for_inbox_test')
        self.assertFalse(report['inbox_tested'])

    def test_individual_image_override_wins_over_directory(self):
        result,_=module.configure_email(SOURCE,{'asset_base_url':'https://cdn.example.com/email/','image_urls':{'masters':'https://images.example.com/custom.jpg'}})
        self.assertIn('https://images.example.com/custom.jpg',result)
        self.assertIn('https://cdn.example.com/email/reading-coupon.png',result)
        self.assertNotIn('https://cdn.example.com/email//',result)

    def test_unsafe_or_mistyped_urls_fail_before_replacement(self):
        for config in [{'birthday_gift_url':'javascript:alert(1)'},{'birthday_gift_url':'https://user:pass@example.com/'},{'asset_base_url':'https://cdn.example.com/?x=1'},{'image_urls':{'wrong_key':'https://example.com/x.png'}},{'birthday_gift_ur1':'https://example.com/'}]:
            with self.subTest(config=config),self.assertRaises(ValueError):
                module.configure_email(SOURCE,config)

if __name__=='__main__':
    unittest.main()
