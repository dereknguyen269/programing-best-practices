#!/usr/bin/env python3
"""Install a self-contained skill into a project; no network by default."""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_SRC = REPO_ROOT / 'skills/best-practices'
DEST_MAP = {
    'claude': '.claude/skills/best-practices',
    'codex': '.agents/skills/best-practices',
    'cursor': '.cursor/skills/best-practices',
    'kiro': '.kiro/skills/best-practices',
}

def safe_path(root, relative):
    rel = Path(relative)
    if rel.is_absolute() or '..' in rel.parts:
        raise ValueError(f'Unsafe path: {relative}')
    p = root
    for name in rel.parts:
        p = p / name
        if p.is_symlink():
            raise ValueError(f'Symlink path not supported: {p}')
    return p

def copy_content(stage, root):
    source = root / 'content'
    index = source / 'index.json'
    if not index.is_file():
        raise ValueError('No crawled content; run the crawler first or omit --include-content.')
    entries = json.loads(index.read_text(encoding='utf-8'))
    if not entries:
        raise ValueError("Cache contains no indexed content; omit --include-content.")
    out = stage / 'content'
    out.mkdir()
    cleaned={}
    for key, row in entries.items():
        path=safe_path(root,row['file'])
        if not path.is_relative_to(source) or not path.is_file():
            raise ValueError(f'Invalid cached content path: {path}')
        if path.stat().st_size > 4*1024*1024:
            raise ValueError(f'Cached content exceeds 4 MiB: {path}')
        dest=safe_path(out,path.relative_to(source))
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(path,dest)
        cleaned[key]={**row,'file':str(dest.relative_to(stage))}
    (out/'index.json').write_text(json.dumps(cleaned,indent=2),encoding='utf-8')

def install(target, modes, force=False, include_content=False):
    planned=[]
    for mode in modes:
        dest=safe_path(target,DEST_MAP[mode])
        if dest.exists() and not force:
            raise ValueError(f'{dest} already exists. Review it first; use --force to replace.')
        if dest.exists() and not dest.is_dir():
            raise ValueError(f'{dest} is not a directory')
        planned.append(dest)
    for dest in planned:
        dest.parent.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(prefix='.best-practices-',dir=dest.parent) as temp:
            stage=Path(temp)/'new'
            shutil.copytree(SKILL_SRC,stage,ignore=shutil.ignore_patterns('__pycache__','*.pyc','content'))
            if include_content:
                copy_content(stage,REPO_ROOT)
            backup=Path(temp)/'previous'
            if dest.exists(): dest.rename(backup)
            try:
                stage.rename(dest)
            except OSError:
                if backup.exists(): backup.rename(dest)
                raise
        print(f'Installed: {dest}')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('target')
    p.add_argument('--mode',choices=[*DEST_MAP,'all','both'],default='both')
    p.add_argument('--force',action='store_true')
    p.add_argument('--include-content',action='store_true')
    crawl=p.add_mutually_exclusive_group()
    crawl.add_argument('--crawl',action='store_true',help='Explicitly crawl sources using installed dependencies')
    crawl.add_argument('--skip-crawl',action='store_true',help='Compatibility flag; offline is now default')
    p.add_argument('--crawl-limit',type=int)
    p.add_argument('--crawl-category')
    p.add_argument('--crawl-update',action='store_true')
    args=p.parse_args()
    target=Path(args.target).expanduser().resolve()
    if not target.is_dir(): p.error('Target must be an existing directory')
    if args.skip_crawl and (args.crawl_limit or args.crawl_category or args.crawl_update): p.error('Conflicting crawl options')
    do_crawl=args.crawl or args.crawl_limit is not None or args.crawl_category or args.crawl_update
    if do_crawl:
        cmd=[sys.executable,str(REPO_ROOT/'scripts/crawler/crawl.py')]
        if args.crawl_limit is not None: cmd+=['--limit',str(args.crawl_limit)]
        if args.crawl_category: cmd+=['--category',args.crawl_category]
        if args.crawl_update: cmd+=['--update']
        subprocess.run(cmd,check=True)
    modes=list(DEST_MAP) if args.mode=='all' else ['claude','kiro'] if args.mode=='both' else [args.mode]
    try:
        install(target,modes,args.force,args.include_content or do_crawl)
    except (ValueError,OSError) as exc:
        p.exit(1,f'Installation failed: {exc}\n')
if __name__=='__main__':
    main()
