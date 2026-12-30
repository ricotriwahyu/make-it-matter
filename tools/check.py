"""Validate guides, local links, benchmark records and temporary project installs."""
from html.parser import HTMLParser
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
EDITIONS = {'en': ROOT/'skills/make-it-matter', 'id': ROOT/'locales/id/make-it-matter'}
AGENTS = {'opencode': '.opencode', 'claude': '.claude', 'codex': '.agents'}
VERSION = '0.2.0'
MODULES = {'writing','design','visual-craft','ui-tells','styles','review','platforms','frontend','accessibility','performance',
           'games','games-graphics','games-recipes','games-optimization','engineering','verification'}


def check_path(file, ref):
    if ref.startswith(('https://','http://','#','mailto:')):
        return
    path = (file.parent / ref.split('#')[0].split('?')[0]).resolve()
    if not path.is_relative_to(ROOT) or not path.exists():
        raise ValueError(f'Unresolved local link in {file}: {ref}')


class Links(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.ids = set()
        self.file = file

    def handle_starttag(self, tag, attrs):
        props = dict(attrs)
        if 'id' in props:
            if props['id'] in self.ids:
                raise ValueError(f'Duplicate HTML id: {self.file} {props["id"]}')
            self.ids.add(props['id'])
        for key in ('href', 'src'):
            ref = props.get(key)
            if not ref:
                continue
            if tag != 'a' and ref.startswith(('https:', 'http:', '//')):
                raise ValueError(f'External asset: {self.file} {ref}')
            check_path(self.file, ref)


def check_sources():
    entries = (ROOT/'release-files.txt').read_text(encoding='utf8').splitlines()
    if len(set(entries)) != len(entries) or 'release-files.txt' not in entries:
        raise ValueError('Incomplete or duplicated release manifest')
    for entry in entries:
        item = ROOT/entry
        if not item.is_file() or item.resolve()!=item or not item.resolve().is_relative_to(ROOT):
            raise ValueError(f'Invalid release entry: {entry}')
        if item.suffix=='.md' and re.search(r'\d\?\d|\?[A-Z][^\n?]{0,25}\?|\ufffd',item.read_text(encoding='utf8')):
            raise ValueError(f'Possible damaged punctuation in {entry}')
    for path in ROOT.rglob('*'):
        if '.git' in path.parts or '__pycache__' in path.parts:
            continue
        if path.is_symlink():
            raise ValueError(f'Unexpected link: {path}')
        if path.suffix == '.html':
            Links(path).feed(path.read_text(encoding='utf8'))
        if path.suffix == '.md':
            text = re.sub(r'```.*?```','',path.read_text(encoding='utf8'),flags=re.S)
            for ref in re.findall(r'\]\(([^)]+)\)',text):
                check_path(path,ref)
    for folder in EDITIONS.values():
        body = (folder/'SKILL.md').read_text(encoding='utf8')
        if not body.startswith(f'---\nname: make-it-matter\nmetadata:\n  version: "{VERSION}"\ndescription: ') or body.count('\n---\n') != 1:
            raise ValueError(f'Invalid frontmatter in {folder}')
        modules = {p.stem for p in (folder/'references').glob('*.md')}
        if modules != MODULES or any('references/'+m+'.md' not in body for m in MODULES):
            raise ValueError(f'Missing reference or routing in {folder}')
        if len(list((folder/'licenses').glob('*.txt'))) != 8 or (folder/'LICENSE').read_bytes() != (ROOT/'LICENSE').read_bytes():
            raise ValueError(f'License bundle mismatch in {folder}')
        for f in folder.rglob('*'):
            if f.is_file() and f.suffix not in ('.md','.txt') and f.name != 'LICENSE':
                raise ValueError(f'Unexpected skill payload {f}')
    for module in MODULES:
        shape = []
        for folder in EDITIONS.values():
            text = (folder/'references'/f'{module}.md').read_text(encoding='utf8')
            shape.append((len(re.findall(r'^#{1,3} ',text,re.M)),len(re.findall(r'^\|',text,re.M)),
                          re.findall(r'```\w*\n.*?```',text,re.S) if module=='accessibility' else None))
        if shape[0] != shape[1]:
            raise ValueError(f'Editions differ in headings, table rows or code: {module}')
    for file in ['README.md','README.id.md']:
        text=(ROOT/file).read_text(encoding='utf8')
        if f'v{VERSION}' not in text or f'## {VERSION} ' not in (ROOT/'CHANGELOG.md').read_text(encoding='utf8'):
            raise ValueError(f'Preview version mismatch in {file}')
        images=re.findall(r'!\[[^\]]*\]\(([^)]+)\)',text)
        if len(set(images))!=len(images) or not all(any(f'/{case}/assisted/' in img for img in images) for case in ['poster','product','banking','short-brief']):
            raise ValueError(f'Missing or duplicated gallery image in {file}')
    for cmd in ('mim','make-it-matter'):
        text = (ROOT/f'integrations/opencode/commands/{cmd}.md').read_text(encoding='utf8')
        if '$ARGUMENTS' not in text or '!`' in text or '`make-it-matter`' not in text:
            raise ValueError(f'Invalid template {cmd}')
    recorded = {'baseline': 0, 'assisted': 0}
    total = 0
    expected_scores = []
    fingerprints=json.loads((ROOT/'benchmarks/evidence.json').read_text(encoding='utf8'))
    seen=set()
    for case in json.loads((ROOT/'benchmarks/cases.json').read_text(encoding='utf8')):
        path = ROOT/'benchmarks'/case['name']
        for f in path.rglob('*'):
            if f.is_file() and f.relative_to(ROOT).as_posix() in entries:
                name=f.relative_to(ROOT/'benchmarks').as_posix()
                if sha256(f.read_bytes()).hexdigest()!=fingerprints.get(name):
                    raise ValueError(f'Evidence changed: {name}. Review the affected trial and rerun its checks.')
                seen.add(name)
        criteria = re.findall(r'^\d+\. (.*)$',(path/'criteria.md').read_text(encoding='utf8'),re.M)
        total += len(criteria)
        for mode in ('baseline','assisted'):
            artifacts = ['result.md'] if case['name'] in ('engineering','editorial') else ['index.html','desktop.png','mobile.png']
            for name in artifacts:
                if not (path/mode/name).is_file():
                    raise ValueError(f'Missing evidence: {path}/{mode}/{name}')
            grades = json.loads((path/mode/'grading.json').read_text(encoding='utf8'))
            if [e['text'] for e in grades['expectations']] != criteria or len(criteria)!=6:
                raise ValueError(f'Rubric mismatch in {path}/{mode}')
            passed=sum(e['passed'] for e in grades['expectations'])
            if any(type(e['passed']) is not bool or not e['evidence'].strip() for e in grades['expectations']) or grades['summary']!={'passed':passed,'failed':len(criteria)-passed,'total':len(criteria),'pass_rate':passed/len(criteria)}:
                raise ValueError(f'Score mismatch in {path}/{mode}')
            recorded[mode] += grades['summary']['passed']
            expected_scores.append((passed,len(criteria),case['name'],mode))
    if seen!=set(fingerprints):
        raise ValueError('Missing benchmark evidence file')
    for report in ('RESULTS.md','RESULTS.id.md'):
        text=(ROOT/'benchmarks'/report).read_text(encoding='utf8')
        scores=[(int(a),int(b),case,mode) for a,b,case,mode in re.findall(r'\[(\d+)/(\d+)\]\(([^/]+)/([^/]+)/grading.json\)',text)]
        if sorted(scores)!=sorted(expected_scores) or any(f'{score}/{total}' not in text for score in recorded.values()):
            raise ValueError(f'Summary mismatch in {report}')


def check_install():
    with TemporaryDirectory(prefix='matter-') as tmp:
        collision = Path(tmp)/'existing-commands'
        user_command = collision/'.opencode/commands/mim.md'
        user_command.parent.mkdir(parents=True)
        user_command.write_text('my shortcut',encoding='utf8')
        attempt = subprocess.run([sys.executable,'-I',str(ROOT/'tools/install.py'),'opencode',
                                  '--project',str(collision),'--commands'],capture_output=True)
        if not attempt.returncode or user_command.read_text(encoding='utf8')!='my shortcut' or (collision/'.opencode/skills').exists():
            raise ValueError('Command conflict resulted in a partial install')
        for lang,source in EDITIONS.items():
            for agent,config in AGENTS.items():
                project = Path(tmp)/f'{agent} {lang}'
                project.mkdir()
                args = [sys.executable,'-I',str(ROOT/'tools/install.py'),agent,'--project',str(project),'--lang',lang]
                if agent == 'opencode':
                    args.append('--commands')
                subprocess.run(args+['--dry-run'],check=True,stdout=subprocess.DEVNULL)
                if list(project.iterdir()):
                    raise ValueError('Dry run wrote files')
                subprocess.run(args,check=True,stdout=subprocess.DEVNULL)
                dest = project/config/'skills/make-it-matter'
                for f in source.rglob('*'):
                    if f.is_file() and (dest/f.relative_to(source)).read_bytes()!=f.read_bytes():
                        raise ValueError(f'Installed file mismatch: {f}')
                if agent=='opencode':
                    for cmd in ('mim.md','make-it-matter.md'):
                        if (project/config/'commands'/cmd).read_bytes() != (ROOT/'integrations/opencode/commands'/cmd).read_bytes():
                            raise ValueError(f'Command mismatch: {cmd}')
                guard = dest/'SKILL.md'
                guard.write_text('local change',encoding='utf8')
                if subprocess.run(args,capture_output=True).returncode==0 or guard.read_text(encoding='utf8')!='local change':
                    raise ValueError('Overwrite protection failed')


if __name__=='__main__':
    check_sources()
    check_install()
    print('OK: local links, skill contents, command templates, recorded runs and six temporary installs.')
