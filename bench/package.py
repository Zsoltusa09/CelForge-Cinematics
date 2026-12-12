"""Bundle the release from a public checkout. Run after building both binaries."""
import argparse
import gzip
import hashlib
import platform
from pathlib import Path
import tarfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path('.agents/skills/celforge-cinematics')
DOCS = ['LICENSE','CONTRACT.md','README.md','RESULTS.md','CINEMA.md','MOTION.md','THIRD_PARTY.txt']

def files(folder,extensions):
    return [p.relative_to(ROOT) for p in sorted((ROOT/folder).rglob('*'))
            if p.is_file() and not p.is_symlink() and p.suffix in extensions and '__pycache__' not in p.parts]

def archive_zip(path,mapping):
    with zipfile.ZipFile(path,'w') as archive:
        for dst,src in sorted(mapping.items()):
            info=zipfile.ZipInfo(str(dst))
            info.external_attr=0o100644<<16
            archive.writestr(info,(ROOT/src).read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(path) as archive:
        assert archive.testzip() is None

def linux(path,shared,bins):
    mapping={p:p for p in shared}
    for name in bins:
        mapping[Path('bin')/name]=Path('target/release')/name
    with path.open('wb') as stream,gzip.GzipFile(filename='',fileobj=stream,mode='wb',mtime=0) as compressed,tarfile.open(fileobj=compressed,mode='w|') as archive:
        for dst,src in sorted(mapping.items()):
            info=tarfile.TarInfo('Cel.Forge/'+str(dst))
            info.mode=0o755 if dst.parts[0]=='bin' else 0o644
            info.size=(ROOT/src).stat().st_size
            with (ROOT/src).open('rb') as f:archive.addfile(info,f)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',type=Path,default=ROOT/'downloads')
    args=parser.parse_args()
    out=args.out.resolve()
    out.mkdir(exist_ok=True,parents=True)
    skill=files(SKILL,{'.md','.json','.jsonl','.png','.py'})
    refs=files('refs',{'.txt','.png','.md','.json','.py'})
    examples=files('examples',{'.cine','.cinez','.cel','.apng','.png','.json','.py','.rs'})
    shared=skill+refs+[Path(p) for p in DOCS]
    studio=out/'Cinematics-Studio-linux-x86_64.tar.gz'
    head=out/'Cinematics-Headless-linux-x86_64.tar.gz'
    agent=out/'celforge-cinematics.zip'
    linux(studio,shared+examples,['celforge','cel-editor'])
    linux(head,shared+[Path("examples")/n for n in ("after_rain.py","last_train.py","portraits.py","after-hours.png","platform.png")],['celforge'])
    mapping={Path('celforge-cinematics')/p.relative_to(SKILL):p for p in skill}
    mapping.update({Path('celforge-cinematics/references')/p:p for p in refs})
    # Standalone skill installs have neither a checkout nor an engine on PATH.
    for name in ['after_rain.py','after_rain_mix.py','last_train.py','portraits.py','After-Hours.cinez','last-train.review.json']:
        mapping[Path('celforge-cinematics/examples')/name]=Path('examples')/name
    for name in ['platform.png','after-hours.png']:
        mapping[Path('celforge-cinematics/references/frames')/name]=Path('examples')/name
    if platform.system()!='Linux' or platform.machine()!='x86_64':
        raise SystemExit('Build Linux x86-64 distribution archives on Linux x86-64')
    cli=Path('target/release/celforge')
    digest=out/'renderer.sha256'
    digest.write_text(hashlib.sha256((ROOT/cli).read_bytes()).hexdigest()+'\n')
    mapping[Path('celforge-cinematics/bin/celforge')]=cli
    mapping[Path('celforge-cinematics/bin/sha256.txt')]=digest
    mapping[Path('celforge-cinematics/THIRD_PARTY.txt')]=Path('THIRD_PARTY.txt')
    mapping[Path('celforge-cinematics/LICENSE')]=Path('LICENSE')
    mapping[Path('celforge-cinematics/references/CINEMA.md')]=Path('CINEMA.md')
    archive_zip(agent,mapping)
    (out/'SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in (head,studio,agent)))
    src=shared+examples+files('src',{'.rs'})+files('tests',{'.rs','.py','.cel','.apng'})+files('bench',{'.md','.json','.txt','.py'})
    src+=[Path(f) for f in ['.gitignore','Cargo.lock','Cargo.toml']]
    src+=files('results',{'.json','.jsonl','.png','.txt'})
    archive_zip(out/'Cinematics-source.zip',{Path('CelForge')/p:p for p in src})
