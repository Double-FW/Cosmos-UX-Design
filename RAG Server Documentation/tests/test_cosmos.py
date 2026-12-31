"""Validate current package retrieval, not deleted pre-migration paths."""
import json
import sys
import unittest
from pathlib import Path
P=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(P),str(P.parent/'scripts')]
import build_reference as b
import chunk_sources as c
import eval_retrieval as e
import cosmos_packages as cp

class Cosmos(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inv=json.loads((P/'Source_Inventory.json').read_text())
        cls.manifest=json.loads((P/'chunk_manifest.json').read_text())
        cls.chunks=e.load_chunks(P/'chunk_manifest.json')
        cls.by_id={x['chunk_id']:x for x in cls.chunks}
        cls.owners={x['canonical_record_id']:x for x in cls.chunks if x['canonical_record_id']}
        cls.routes=json.loads((P/'task_routing.json').read_text())
    def test_public_pattern_register_current_routes(self):
        import re
        from urllib.parse import unquote
        directory=P.parent/'Public_Pattern_Register'
        prefix='https://github.com/Double-FW/Cosmos-UX-Design/blob/main/'
        urls=[]
        for name in ('Public_Pattern_Register.md','Public_Pattern_Register.json'):
            for path in re.findall(re.escape(prefix)+r'([^"\s)]+\.md)', (directory/name).read_text()):
                target=P.parent/unquote(path)
                self.assertTrue(target.is_file(),path)
                urls.append(path)
        self.assertTrue(urls)
        self.assertIn('# Cosmos public pattern register',(directory/'README.md').read_text())
    def test_current_package_contracts(self):
        catalogue=json.loads((P.parent/'index/catalogue.json').read_text())['packages']
        expected=set()
        for entry in catalogue:
            result=cp.get_package(entry['name'])
            self.assertEqual(len(result['documents']),2)
            self.assertEqual(set(result['sections']),{'purpose','behaviour','implementation','build_prompt','scenarios','verification','markup','layout','retrieval_pack'})
            self.assertTrue(result['guide_verification']['text'])
            path=result['sections']['scenarios']['source_path']
            tags=[x['canonical_record_id'] for x in self.chunks if x['source_path']==path and x['canonical_record_id']]
            self.assertEqual(len(tags),len(set(tags)))
            if result['scenario_ids']:self.assertEqual(tags,result['scenario_ids'])
            else:
                self.assertTrue(tags)
                self.assertTrue(all(any(t in s for s in result['sections']['scenarios']['text']) for t in tags))
            expected.update(tags)
        route=cp.get_journey('interrupted-checkout')
        self.assertEqual(len(route['documents']),len(route['sources']))
        expected.update(x['canonical_record_id'] for x in self.chunks if x['source_path']=='qa/journeys/interrupted-checkout.md' and x['canonical_record_id'])
        self.assertEqual(set(self.owners),expected)
        self.assertEqual(self.manifest['scenario_count'],len(expected))
        self.assertEqual(self.manifest['package_count'],len(catalogue))
    def test_scenario_context_and_unique_ownership(self):
        owners=[x for x in self.chunks if x['canonical_record_id']]
        self.assertEqual(len(owners),len(self.owners))
        missing=[]
        for x in owners:
            ctx=x['scenario_context']
            self.assertEqual(x['owned_record_ids'],[x['canonical_record_id']])
            self.assertIn(ctx['package_manifest'],self.inv['dependency_blobs'])
            self.assertEqual(ctx['status'],'planned_not_run')
            self.assertEqual(self.by_id[ctx['feature_context_chunk_id']]['feature_context'],x['gherkin_feature'])
            self.assertTrue(ctx['verification_section_chunk_ids'])
            for i in ctx['verification_section_chunk_ids']:
                self.assertEqual(self.by_id[i]['source_path'],x['source_path'])
            for i in ctx['binding_verification_chunk_ids']:
                self.assertIn(x['canonical_record_id'],self.by_id[i]['record_ids'])
                self.assertIn(i,ctx['verification_section_chunk_ids'])
            if ctx['guide_path']:
                self.assertTrue(ctx['guide_verification_chunk_ids'])
                for i in ctx['guide_verification_chunk_ids']:self.assertEqual(self.by_id[i]['source_path'],ctx['guide_path'])
            if not ctx['binding_verification_chunk_ids']:
                self.assertEqual(ctx['verification_binding_status'],'missing_explicit_binding')
                missing.append(x['canonical_record_id'])
            else:self.assertEqual(ctx['verification_binding_status'],'linked')
        self.assertEqual(sorted(missing),self.manifest['scenarios_missing_explicit_verification_binding'])
        self.assertEqual(missing, [], 'Every owned scenario must have explicit verification binding')
    def test_calibration_routes(self):
        cases=json.loads((P.parent/'calibration/retrieval-cases.json').read_text())['cases']
        for case in cases:
            for ident in case['expected_scenarios']:
                self.assertIn(ident,self.owners)
                self.assertTrue(self.owners[ident]['scenario_context']['binding_verification_chunk_ids'])
    def test_package_routes_and_linked_dependency_provenance(self):
        routes={r.get('package_manifest') for r in self.routes}
        catalogue=json.loads((P.parent/'index/catalogue.json').read_text())['packages']
        self.assertTrue({x['manifest'] for x in catalogue} <= routes)
        self.assertIn('journeys/interrupted-checkout/route.json',routes)
        ids={s['path']:s['id'] for s in self.inv['sources']}
        for route in self.routes:
            for x in route['linked_sources']:
                if x['role']=='linked-guidance':self.assertEqual(ids[x['path']],x['source_id'])
                else:self.assertEqual(self.inv['dependency_blobs'][x['path']],x['dependency_blob'])
    def test_outline_preserves_example_table(self):
        x=self.owners['DRAG-AND-DROP-02']
        for word in ('Scenario Outline:', 'Examples:', '| Enter |', '| Space |'):
            self.assertIn(word,x['text'])
    def test_unlabelled_gherkin_fails_closed(self):
        lines=['```gherkin','Feature: X','Scenario: missing identifier here','Then X','```']
        with self.assertRaises(ValueError):c.scenario_units(lines,dict(start=0,end=5,path=['X'],level=2))
    def test_no_duplicate_dependency_passages(self):
        self.assertFalse(set(self.inv['dependency_blobs']) & {x['source_path'] for x in self.chunks})
    def test_table_headers(self):
        self.assertTrue(any(x.get('table_header') for x in self.chunks))
        for x in self.chunks:
            if x.get('table_header'):self.assertTrue(x['table_header'].startswith('|'))
