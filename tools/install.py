"""Copy one reviewed guide to a project. No network, shell, or user-wide changes."""
from argparse import ArgumentParser
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {'opencode': '.opencode', 'claude': '.claude', 'codex': '.agents'}
NAME = 'make-it-matter'


def linked(path):
    # Also reject Windows junctions on Python versions without Path.is_junction.
    return path.is_symlink() or bool(getattr(path.lstat(), 'st_file_attributes', 0) & 0x400)


def plan(project, agent, lang, commands):
    project = project.expanduser().resolve(strict=True)
    if not project.is_dir() or project == Path.home().resolve() or project == Path(project.anchor):
        raise ValueError('Choose a project directory, not your home directory or a drive root.')
    if commands and agent != 'opencode':
        raise ValueError('--commands is only for OpenCode.')
    source = ROOT / ('skills' if lang == 'en' else 'locales/id') / NAME
    if not (source / 'SKILL.md').is_file():
        raise ValueError('Missing skill. Keep tools/ next to skills/ and locales/.')
    target = project / TARGETS[agent]
    skill = target / 'skills' / NAME
    jobs = []
    for item in sorted(source.rglob('*')):
        if linked(item):
            raise ValueError(f'Unexpected link: {item}')
        if item.is_dir():
            continue
        if item.suffix not in ('.md', '.txt') and item.name != 'LICENSE':
            raise ValueError(f'Unexpected skill file: {item}')
        jobs.append((item, skill / item.relative_to(source)))
    if commands:
        for name in ('mim.md', 'make-it-matter.md'):
            jobs.append((ROOT / 'integrations/opencode/commands' / name, target / 'commands' / name))
    for src, dst in jobs:
        if not src.is_file() or linked(src) or not src.resolve().is_relative_to(ROOT):
            raise ValueError(f'Invalid source: {src}')
        check = dst
        while check != project:
            if check.is_symlink() or (check.exists() and linked(check)):
                raise ValueError(f'Refusing a linked destination: {check}')
            if check.exists() and (check in (skill, dst) or not check.is_dir()):
                raise ValueError(f'Already exists: {check}. Back it up and move it aside first.')
            check = check.parent
    return jobs


def install(jobs):
    created = []
    try:
        for src, dst in jobs:
            dst.parent.mkdir(parents=True, exist_ok=True)
            with src.open('rb') as original, dst.open('xb') as copy:
                created.append(dst)
                shutil.copyfileobj(original, copy)
    except BaseException:
        for path in reversed(created):
            path.unlink(missing_ok=True)
        raise


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('agent', choices=TARGETS)
    parser.add_argument('--project', type=Path, required=True)
    parser.add_argument('--lang', choices=['en', 'id'], default='en')
    parser.add_argument('--commands', action='store_true', help='Include the two OpenCode command templates.')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    try:
        jobs = plan(args.project, args.agent, args.lang, args.commands)
        if not args.dry_run:
            install(jobs)
        print('Planned:' if args.dry_run else 'Installed:', len(jobs), 'files')
        for _, path in jobs:
            if path.name == 'SKILL.md' or path.parent.name == 'commands':
                print(path)
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
