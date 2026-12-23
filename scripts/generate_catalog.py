#!/usr/bin/env python3
"""Generate the public and offline indexes from the curated catalog; no network."""
import csv
import hashlib
import json
import re
from pathlib import Path
from collections import defaultdict
from urllib.parse import urlsplit
from generate_docs import group, render, TITLES

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / 'data/resources.csv'
SKILL = ROOT / 'skills/best-practices'
FIELDS = ['ID','Title','Language','Domain','Category','Subcategory','Authority','URL','Keywords','Summary','Source','Difficulty','Version','Last Verified','License']
VERSION = '2.0.0'

def generate():
    rows = list(csv.DictReader(CATALOG.open(encoding='utf-8')))
    urls = set()
    for r in rows:
        u=urlsplit(r['url'])
        if u.scheme not in ('http','https') or not u.hostname or u.username or r['url'] in urls:
            raise ValueError('Invalid or duplicate URL: '+r['url'])
        urls.add(r['url'])
    resources=[]
    for r in rows:
        resources.append(dict(zip(FIELDS,[
            hashlib.sha256(r['url'].encode()).hexdigest()[:16],r['title'],r['language_or_topic'],r['category'],r['category'],r['language_or_topic'],r['authority'],r['url'],
            ' '.join((r['title'],r['language_or_topic'],r['related_topics'],r['org'])), '',r['org'],r['difficulty'],r['version'],r['last_verified'],r['license']
        ])))
    def save(path, rows, fields):
        with path.open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); w.writeheader(); w.writerows(rows)
    d=SKILL/'data'
    d.mkdir(exist_ok=True)
    save(d/'resources.csv',resources,FIELDS)
    langs=defaultdict(list); cats=defaultdict(list)
    for r in resources:
        langs[r['Language']].append(r);cats[r['Category']].append(r)
    language_rows=[{'Language':k,'Domain':v[0]['Domain'],'Resource Count':len(v),'Top Resources':' | '.join(x['Title'] for x in v[:5]),'Top URLs':' | '.join(x['URL'] for x in v[:5]),'Keywords':k} for k,v in sorted(langs.items())]
    category_rows=[{'Category':k,'Languages':', '.join(sorted({x['Language'] for x in v})),'Resource Count':len(v),'Top Resources':' | '.join(x['Title'] for x in v[:5])} for k,v in sorted(cats.items())]
    save(d/'languages.csv',language_rows,list(language_rows[0]))
    save(d/'categories.csv',category_rows,list(category_rows[0]))
    manifest={'version':VERSION,'count':len(rows),'catalog_sha256':hashlib.sha256(CATALOG.read_bytes()).hexdigest()}
    (d/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
    (ROOT/'data/catalog.json').write_text(json.dumps({'manifest':manifest,'resources':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    for category, sections in group(rows).items():
        (ROOT/f'docs/{category}.md').write_text(render(category,sections),encoding='utf-8',newline='\n')
    listing=['<!-- catalog:start -->',f'**{len(rows)} unique resources across {len(langs)} topics.**','']
    for category, sections in group(rows).items():
        legacy_anchors={"backend":"-backend-development","frontend":"-frontend-development","database":"️-database--data","mobile":"-mobile-development","devops":"️-devops--infrastructure","ai-ml":"-ai--data-science","tools":"️-development-tools--practices"}
        listing.append(f'<a id="{legacy_anchors.get(category,category)}"></a>')
        listing.extend([f"### {TITLES.get(category,category)} ({sum(len(v) for v in sections.values())})",f"[Browse all resources](docs/{category}.md)",''])
        for topic, entries in sections.items():
            listing.extend([f"- **{topic}**: "+' · '.join(f"[{r['title']}]({r['url']})" for r in entries),''])
    listing.append('<!-- catalog:end -->')
    p=ROOT/'README.md'; s=p.read_text(encoding='utf-8')
    if '<!-- catalog:start -->' not in s: raise ValueError('README missing catalog markers')
    s=re.sub(r'<!-- catalog:start -->.*?<!-- catalog:end -->',lambda _: '\n'.join(listing),s,flags=re.S)
    p.write_text(s,encoding='utf-8',newline='\n')
    # Legacy Kiro tracked copy stays compatible and is generated, not edited separately.
    import shutil
    legacy=ROOT/'.kiro/steering/best-practices'
    for name in ['core.py','search.py','generate_csv.py']:
        shutil.copyfile(SKILL/'scripts'/name,legacy/'scripts'/name)
    shutil.copytree(SKILL/"references", legacy/"references", dirs_exist_ok=True)
    for p in d.iterdir():
        if p.is_file(): shutil.copyfile(p,legacy/'data'/p.name)
    (legacy/'SKILL.md').write_text((SKILL/'SKILL.md').read_text(encoding='utf-8').replace('skills/best-practices/scripts','.kiro/steering/best-practices/scripts'),encoding='utf-8',newline='\n')
    print(f'Generated {len(rows)} URLs, {len(langs)} topics; catalog {VERSION}.')

if __name__=='__main__':
    generate()
