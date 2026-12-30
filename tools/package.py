"""Build checked project and text-only skill archives beside the repository."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from pathlib import PurePosixPath
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def build(folder, filename):
    files = []
    entries = (ROOT/'release-files.txt').read_text(encoding='utf8').splitlines()
    if len(set(s.casefold() for s in entries)) != len(entries):
        raise ValueError('Duplicate release path')
    for entry in entries:
        rel = PurePosixPath(entry)
        if not entry or rel.is_absolute() or '..' in rel.parts or ':' in entry or '\\' in entry or str(rel)!=entry:
            raise ValueError(f'Invalid release path: {entry}')
        f = ROOT/rel
        if not f.is_relative_to(folder):
            continue
        if not f.is_file() or f.is_symlink() or f.resolve()!=f:
            raise ValueError(f'Missing or linked release file: {f}')
        if folder!=ROOT and f.name!='LICENSE' and f.suffix not in ('.md','.txt'):
            raise ValueError(f'Unexpected skill payload: {entry}')
        files.append(f)
    if folder!=ROOT and folder/'SKILL.md' not in files:
        raise ValueError('Missing skill entry in release manifest')
    target = ROOT.parent/filename
    with TemporaryDirectory(dir=ROOT.parent) as temp:
        staged = Path(temp)/filename
        with ZipFile(staged,'w') as out:
            for f in files:
                info = ZipInfo(f.relative_to(folder.parent).as_posix(),(2026,12,30,0,0,0))
                info.compress_type = ZIP_DEFLATED
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                out.writestr(info,f.read_bytes())
        with ZipFile(staged) as check:
            if check.testzip() or any(check.read(f.relative_to(folder.parent).as_posix())!=f.read_bytes() for f in files):
                raise ValueError(f'Archive integrity failure: {filename}')
        staged.replace(target)
    print(filename,len(files),'files',sha256(target.read_bytes()).hexdigest())


if __name__=='__main__':
    subprocess.run([sys.executable,'-I',str(ROOT/'tools/check.py')],check=True)
    build(ROOT,'make-it-matter.zip')
    build(ROOT/'skills/make-it-matter','make-it-matter-en.skill')
    build(ROOT/'locales/id/make-it-matter','make-it-matter-id.skill')
