"""Exercise content edits on an isolated copy without touching the checkout."""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def build(source, error=None):
    output = source / 'public'
    result = subprocess.run(
        [os.environ.get('HUGO', 'hugo'), '--minify', '--enableGitInfo=false',
         '--source', str(source), '--destination', str(output)],
        capture_output=True, text=True)
    log = result.stdout + result.stderr
    if error:
        assert result.returncode and error in log, log
    else:
        assert result.returncode == 0, log
        subprocess.run([sys.executable, 'scripts/check.py', str(output)], check=True)
        for prefix in ('', 'en'):
            assert (output / prefix / 'solutions/sample/index.html').is_file()


with tempfile.TemporaryDirectory() as temp:
    source = Path(temp) / 'website'
    source.mkdir()
    for folder in ('assets', 'layouts', 'content', 'data', 'static', 'i18n'):
        shutil.copytree(folder, source / folder)
    for name in ('hugo.yaml', 'go.mod', 'go.sum'):
        shutil.copy(name, source)

    folder = source / 'content/solutions'
    data = source / 'data/solutions.yaml'
    original = data.read_text()
    # Reuse the two translations while giving the new pages unique metadata.
    for suffix in ('.md', '.en.md'):
        sample = (folder / ('documents' + suffix)).read_text()
        title = 'Sample RU' if suffix == '.md' else 'Sample EN'
        sample = f'---\ntitle: {title}\ndescription: {title} test\n---' + sample.split('---', 2)[2]
        (folder / ('sample' + suffix)).write_text(sample)
    item = '''
- id: sample
  weight: 150
  featured: false
  status: concept
  ru: {title: Sample RU, problem: Пример, offer: Проверка}
  en: {title: Sample EN, problem: Sample, offer: Check}
'''
    data.write_text(original + item)
    build(source)
    for invalid, message in (
        (item.replace('id: sample', 'id: documents'), 'duplicate id'),
        (item.replace('problem: Sample', 'problem: " "'), 'empty problem'),
        (item.replace('status: concept', 'status: unknown'), 'check status'),
    ):
        data.write_text(original + invalid)
        build(source, message)
    data.write_text(original + item)
    (folder / 'sample.en.md').unlink()
    build(source, 'solutions: missing en/sample')
    print('Catalog addition and four negative tests passed')
