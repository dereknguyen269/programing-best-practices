import csv
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec

ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/'skills/best-practices'

def run(*args, **kwargs):
    # Use the same UTF-8 stream encoding on Windows, macOS and Linux.
    env={**os.environ,'PYTHONIOENCODING':'utf-8'}
    return subprocess.run([sys.executable,*map(str,args)],capture_output=True,encoding='utf-8',env=env,**kwargs)

def module(path,name):
    spec=spec_from_file_location(name,path)
    m=module_from_spec(spec);spec.loader.exec_module(m);return m

class CatalogTests(unittest.TestCase):
    def test_indexes_have_same_unique_urls(self):
        with (ROOT/'data/resources.csv').open(encoding='utf-8') as f: urls=[r['url'] for r in csv.DictReader(f)]
        for folder in (SKILL,ROOT/'.kiro/steering/best-practices'):
            with (folder/'data/resources.csv').open(encoding='utf-8') as f:
                indexed=[r['URL'] for r in csv.DictReader(f)]
            self.assertEqual(urls,indexed)
        web=json.loads((ROOT/'data/catalog.json').read_text(encoding='utf-8'))
        self.assertEqual(urls,[r['url'] for r in web['resources']])
        self.assertEqual(len(urls),len(set(urls)))
        self.assertEqual(web['manifest']['count'],len(urls))
    def test_rebuild_deterministic(self):
        paths=[ROOT/'README.md',ROOT/'data/catalog.json',SKILL/'data/resources.csv',SKILL/'data/manifest.json',*ROOT.glob('docs/*.md')]
        before={p:p.read_bytes() for p in paths}
        r=run(ROOT/'scripts/generate_catalog.py');self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(before,{p:p.read_bytes() for p in paths})
    def search(self,q,*flags):
        r=run(SKILL/'scripts/search.py',q,'--json',*flags); self.assertEqual(r.returncode,0,r.stderr);return json.loads(r.stdout)
    def test_python(self):
        rows=self.search('python style guide')['results']
        self.assertTrue(rows);self.assertTrue(all(r['Language']=='Python' for r in rows));self.assertTrue(any('PEP 8' in r['Title'] for r in rows))
    def test_rust(self):
        rows=self.search('rust async')['results']
        self.assertTrue(rows);self.assertIn('Async',rows[0]['Title']);self.assertEqual(len(rows),1)
    def test_api_security(self):
        rows=self.search('api security','--recommend')['resources']['results']
        self.assertIn('OWASP',rows[0]['Title']);self.assertTrue(all(r['Language']=='API Security' for r in rows))
    def test_explicit_language(self):
        rows=self.search('style guide','--lang','Python')['results'];self.assertTrue(rows);self.assertTrue(all(r['Language']=='Python' for r in rows))
    def test_nonexistent(self):
        self.assertEqual(self.search('zxqvnonexistent')['count'],0)
    def test_plugin(self):
        market=json.loads((ROOT/'.claude-plugin/marketplace.json').read_text(encoding='utf-8'));plugin=json.loads((ROOT/'.claude-plugin/plugin.json').read_text(encoding='utf-8'))
        self.assertEqual(plugin['name'],market['plugins'][0]['name'])
        self.assertIn(plugin['name']+'@'+market['name'],(ROOT/'README.md').read_text(encoding='utf-8'))
        self.assertIn('name: best-practices',(SKILL/'SKILL.md').read_text(encoding='utf-8'))
        self.assertNotIn('commands',market['plugins'][0])

class InstallTests(unittest.TestCase):
    def test_all_editors_offline_and_no_overwrite(self):
        m=module(ROOT/'scripts/install-skill.py','installer')
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            r=run(ROOT/'scripts/install-skill.py',root,'--mode','all',cwd=temp)
            self.assertEqual(r.returncode,0,r.stderr)
            for rel in m.DEST_MAP.values():
                dest=root/rel;self.assertTrue((dest/'SKILL.md').is_file())
                r=run(dest/'scripts/search.py','python style guide','--json',cwd=temp)
                self.assertEqual(r.returncode,0,r.stderr)
                self.assertTrue(json.loads(r.stdout)['results'])
            saved=root/m.DEST_MAP['claude']/'mine.txt';saved.write_text('keep',encoding='utf-8')
            r=run(ROOT/'scripts/install-skill.py',root,'--mode','all')
            self.assertNotEqual(r.returncode,0);self.assertEqual(saved.read_text(encoding='utf-8'),'keep')
            self.assertEqual(run(ROOT/'scripts/install-skill.py',root,'--mode','all','--force').returncode,0)
    def test_local_cache_and_traversal(self):
        m=module(ROOT/'scripts/install-skill.py','installer_content')
        with tempfile.TemporaryDirectory() as temp:
            base=Path(temp);source=base/'source';source.mkdir();cache=source/'content';cache.mkdir()
            (cache/'x.md').write_text('# Python\nfixture token',encoding='utf-8')
            (cache/'index.json').write_text(json.dumps({'x':{'title':'Python','file':'content/x.md','category':'Python'}}),encoding='utf-8')
            target=base/'target';target.mkdir()
            m.REPO_ROOT=source;m.install(target,list(m.DEST_MAP),include_content=True)
            for rel in m.DEST_MAP.values():
                r=run(target/rel/'scripts/search.py','fixture','--content','--json',cwd=base)
                self.assertEqual(r.returncode,0,r.stderr);self.assertEqual(json.loads(r.stdout)['count'],1)
            (cache/'index.json').write_text(json.dumps({'x':{'file':'../outside'}}),encoding='utf-8')
            with self.assertRaises(ValueError): m.install(target,['claude'],force=True,include_content=True)
            self.assertTrue((target/m.DEST_MAP['claude']/'SKILL.md').is_file())
    @unittest.skipIf(os.name=='nt','symlink requires Windows privilege')
    def test_symlink(self):
        m=module(ROOT/'scripts/install-skill.py','installer_symlink')
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);(root/'.claude').symlink_to('/tmp',target_is_directory=True)
            with self.assertRaises(ValueError): m.install(root,['claude'],force=True)

class LinkTests(unittest.TestCase):
    def test_classification(self):
        m=module(ROOT/'scripts/validate_links.py','links')
        for status, expected in [(200,'ok'),(403,'blocked'),(404,'broken'),(410,'broken'),(429,'throttled'),(503,'unverified'),(0,'unverified')]:
            self.assertEqual(m.classify('https://example.org',status,set(),None),expected)
