import importlib.util,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/'scripts'/f'{name}.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
search=load('search_code_references');audit=load('check_code_references')
class CodeReferenceTests(unittest.TestCase):
    def test_reusable_search_excludes_brand_studies(self):
        results=search.search(email_type='abandoned-cart',kind='licensed_engineering_source')
        self.assertTrue(results)
        self.assertTrue(all(c['kind']=='licensed_engineering_source' and c['license']=='MIT' for c in results))
    def test_study_search_keeps_reuse_boundary(self):
        results=search.search(kind='brand_study_only',limit=10)
        self.assertEqual(len(results),6)
        self.assertTrue(all(c['reuse'].startswith('study structure only') for c in results))
    def test_changed_source_hash_is_rejected(self):
        index=json.loads((ROOT/'code-references/index.json').read_text());index['cases'][0]['sha256']='0'*64
        with self.assertRaises(AssertionError):audit.check(index)
    def test_unmatched_query_is_not_replaced_with_generic_default(self):
        self.assertEqual(search.search(query='definitely_no_matching_structure_987'),[])
if __name__=='__main__':unittest.main()
