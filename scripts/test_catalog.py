"""Exercise content edits on an isolated copy without touching the checkout."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def build(source, error=None, section='solutions'):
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
            assert (output / prefix / section / 'sample/index.html').is_file()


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
    services = source / 'data/services.yaml'
    registry = services.read_text()
    # A new solution must be reachable from at least one service.
    services.write_text(re.sub(r'(solution_ids:\s*\[)', r'\1sample, ', registry, count=1))
    weights = [int(value) for value in re.findall(r'weight:\s*(-?\d+)', registry)]
    next_weight = str(max(weights) + 1)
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

    # Restore the original solutions before testing service-only changes.
    (folder / 'sample.md').unlink()
    data.write_text(original)
    services.write_text(registry)
    shutil.rmtree(source / 'public')
    folder = source / 'content/services'
    for suffix in ('.md', '.en.md'):
        sample = (folder / ('discovery' + suffix)).read_text()
        title = 'Sample RU' if suffix == '.md' else 'Sample EN'
        fields = (f'---\ntitle: {title}\ndescription: {title} test\n'
                  'situation: Example\ndeliverable: Summary\n---')
        (folder / ('sample' + suffix)).write_text(fields + sample.split('---', 2)[2])
    item = '''
- id: sample
  weight: NEXT
  solution_ids: [documents]
'''.replace('NEXT', next_weight)
    services.write_text(registry + item)
    build(source, section='services')
    for invalid, message in (
        (item.replace('id: sample', 'id: discovery'), 'duplicate id'),
        (item.replace('weight: ' + next_weight, 'weight: ' + str(weights[0])), 'duplicate weight'),
        (item.replace('documents', 'missing-id'), 'unknown solution'),
        (item.replace('documents', 'documents, documents'), 'duplicate solution_ids'),
        (item.replace('documents', ''), 'nonempty solution_ids'),
    ):
        services.write_text(registry + invalid)
        build(source, message)
    services.write_text(registry + item)
    translation = folder / 'sample.en.md'
    translation.write_text(translation.read_text().replace('deliverable: Summary', 'deliverable: " "'))
    build(source, 'empty deliverable')
    translation.unlink()
    build(source, 'services: missing en/sample')
    print('Service addition and seven negative tests passed')

    # Keep the original catalogs valid while testing portfolio safeguards.
    services.write_text(registry)
    (folder / 'sample.md').unlink()
    portfolio = source / 'content/portfolio'
    project = portfolio / 'catalog.en.md'
    original = project.read_text()
    project.write_text(original.replace('sources:', 'unused:'))
    build(source, 'portfolio: missing sources')
    project.write_text(original.replace('evidence_type: project', 'evidence_type: demo'))
    build(source, 'portfolio: inconsistent evidence_type')
    project.write_text(original.replace('solution: documents', 'solution: nonexistent'))
    build(source, 'portfolio: unknown destination')
    project.unlink()
    build(source, 'portfolio: check translation')
    print('Four portfolio safeguards passed')

    project.write_text(original)
    shutil.rmtree(source / 'public')
    folder = source / 'content/industries'
    data = source / 'data/industries.yaml'
    original = data.read_text()
    weights = [int(value) for value in re.findall(r'weight:\s*(-?\d+)', original)]
    weight = max(weights) + 1
    existing = re.search(r'^- id: (.+)$', original, re.M)[1]
    item = f'''
- id: sample
  weight: {weight}
  solution: documents
  service: discovery
'''
    for suffix, lang in (('.md', 'RU'), ('.en.md', 'EN')):
        (folder / ('sample' + suffix)).write_text(
            f'---\ntitle: Industry {lang}\ndescription: Industry test {lang}\n'
            'question: Example?\n---\nTest scenario.')
    data.write_text(original + item)
    build(source, section='industries')
    for prefix in ('', 'en'):
        output = source / 'public' / prefix / 'industries'
        assert 'class=example' not in (output / 'sample/index.html').read_text()
        cards = re.findall(r'<article id="?([a-z0-9-]+)', (output / 'index.html').read_text())
        assert len(cards) == len(weights) + 1 and cards[-1] == 'sample', cards
    for invalid, message in (
        (item.replace('id: sample', 'id: ' + existing), 'duplicate id'),
        (item.replace(f'weight: {weight}', f'weight: {weights[0]}'), 'duplicate weight'),
        (item.replace('documents', 'missing-id'), 'unknown solution'),
        (item.replace('discovery', 'audit'), 'incompatible service'),
        (item + '  demo: missing-id\n', 'incompatible demo'),
        (item + '  demo: funnel\n', 'incompatible demo'),
        (item + '  demo: catalog\n', 'incompatible demo'),
    ):
        data.write_text(original + invalid)
        build(source, message, section='industries')
    data.write_text(original + item)
    translation = folder / 'sample.en.md'
    translation.write_text(translation.read_text().replace('question: Example?', 'question: " "'))
    build(source, 'industries: empty question', section='industries')
    translation.unlink()
    build(source, 'industries: missing en/sample', section='industries')
    print('Industry addition without demo and nine negative tests passed')

    data.write_text(original)
    (folder / 'sample.md').unlink()
    shutil.rmtree(source / 'public')
    folder = source / 'content/posts'
    for suffix, lang in (('.md', 'RU'), ('.en.md', 'EN')):
        (folder / ('sample' + suffix)).write_text(
            f'---\ntitle: Article {lang}\ndescription: Test article {lang}\n'
            'date: 2025-01-01T10:00:00+03:00\nsolution: reporting\n---\nTest body.')
    build(source, section='posts')
    translation = folder / 'sample.en.md'
    article = translation.read_text()
    for change, message in (
        (article.replace('Test body.', ''), 'empty body'),
        (article.replace('Test article EN', '" "'), 'empty description'),
        (article.replace('2025-01', '2025-02'), 'translations disagree'),
        (article.replace('reporting', 'operations'), 'translations disagree'),
        (article.replace('reporting', 'unknown'), 'unknown solution'),
    ):
        translation.write_text(change)
        build(source, 'posts: ' + message)
    translation.unlink()
    build(source, 'posts: missing translation')
    print('Post addition and six negative tests passed')
