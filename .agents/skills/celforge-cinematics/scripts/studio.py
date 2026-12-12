"""Portable CelForge Cinematics rehearsal. Python standard library, no network."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[2] if len(ROOT.parents) > 2 else ROOT
EXAMPLES = ROOT / 'examples' if (ROOT / 'examples').is_dir() else REPO / 'examples'


def binary(tmp):
    override = os.environ.get('CELFORGE_BIN')
    if override:
        return Path(override).resolve(strict=True)
    bundled = ROOT / 'bin/celforge'
    if bundled.is_file() and platform.system() == 'Linux' and platform.machine() == 'x86_64':
        if hashlib.sha256(bundled.read_bytes()).hexdigest() != (ROOT / 'bin/sha256.txt').read_text().strip():
            raise SystemExit('Damaged bundled renderer. Extract a clean copy.')
        # Some ZIP extractors strip execute permission. Leave installed skill untouched.
        cli = Path(tmp) / 'celforge'
        shutil.copyfile(bundled, cli)
        cli.chmod(0o700)
        return cli
    for candidate in [REPO / 'target/release/celforge', REPO / 'bin/celforge', shutil.which('celforge')]:
        if candidate and Path(candidate).is_file():
            return Path(candidate).resolve()
    raise SystemExit('Set CELFORGE_BIN to the native Cinematics CLI. See references/start.md.')


def generate(script, out):
    # Execute only a generator explicitly selected by the caller, in a fresh take.
    result = out / 'scene.cine'
    subprocess.run([sys.executable, '-B', '-c',
                    'import sys,runpy,json,pathlib; p=pathlib.Path(sys.argv[1]); '
                    'sys.path.insert(0,str(p.parent)); scene=runpy.run_path(str(p))["s"]; '
                    'pathlib.Path("scene.cine").write_text(json.dumps(scene,separators=(",",":"),allow_nan=False))',
                    str(script)], cwd=out, check=True)
    return result


def render(cli, shot, dest, args):
    with subprocess.Popen([cli], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, cwd=dest) as proc:
        def call(tool, **kw):
            print(json.dumps(dict(tool=tool, cinema=True, **kw)), file=proc.stdin, flush=True)
            line = proc.stdout.readline()
            if not line:
                raise SystemExit('Renderer stopped before returning a receipt.')
            reply = json.loads(line)
            if 'error' in reply:
                raise SystemExit(reply['error'])
            return reply
        call('edit', open=str(shot))
        info = call('inspect')
        n = info['frames']
        frames = args.frames or ([84, 123] if args.command == 'start' and args.study == 'city'
                                 else [184, 400] if args.command == 'start'
                                 else sorted({0, n // 2, n - 1}))
        if any(f < 0 or f >= n for f in frames):
            raise SystemExit(f'Frames must be in 0..{n-1}')
        receipt = {k: info[k] for k in ('size','frames','fps','lights','meshes','inserts','warnings')}
        receipt['views'] = []
        for f in frames:
            path = f'{f:05d}-{args.view}.png'
            extra = dict(rect=args.crop) if args.crop else {}
            call('view', frame=f, path=path, **{'pass':args.view}, **extra)
            receipt['views'].append(path)
        if args.movie:
            call('export', path='film.apng')
        proc.stdin.close()
        if proc.wait():
            raise SystemExit('Renderer failed.')
    (dest / 'receipt.json').write_text(json.dumps(receipt, indent=2))
    print(json.dumps(receipt, separators=(',',':')))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest='command', required=True)
    for name in ['start','proof']:
        p = modes.add_parser(name)
        if name == 'start':
            p.add_argument('study', choices=['city','rail'])
        else:
            p.add_argument('shot', type=Path, help='Your trusted Python generator defining s, or .cine/.cinez')
        p.add_argument('out', type=Path, help='A new directory')
        p.add_argument('--frames', nargs='+', type=int)
        p.add_argument('--crop', nargs=4, type=int)
        p.add_argument('--view', default='beauty', choices='beauty mesh depth normal light albedo physics'.split())
        p.add_argument('--movie', action='store_true', help='Also export the full APNG')
    args = parser.parse_args()
    out = args.out.resolve()
    if out.exists():
        raise SystemExit('Choose a new directory to preserve the previous take.')
    with tempfile.TemporaryDirectory() as tmp:
        cli = binary(tmp)
        if args.command == 'start':
            source = EXAMPLES / ('after_rain.py' if args.study == 'city' else 'last_train.py')
            if not source.is_file():
                raise SystemExit('Install the full skill ZIP or run from the source checkout.')
            out.mkdir(parents=True)
            script = out / 'shot.py'
            shutil.copyfile(source,script)
            if args.study == 'rail':
                shutil.copyfile(EXAMPLES / 'portraits.py',out / 'portraits.py')
            dest = out / 'reference'
            dest.mkdir()
            shot = generate(script,dest)
        else:
            shot = args.shot.resolve(strict=True)
            dest = out
            dest.mkdir(parents=True)
            if shot.suffix == '.py':
                shot = generate(shot,dest)
        render(cli,shot,dest,args)


if __name__ == '__main__':
    main()
