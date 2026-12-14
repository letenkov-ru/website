"""Check the production export with the Python standard library."""
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, unquote, urljoin, urlsplit
from xml.etree import ElementTree

root = Path(sys.argv[1])
origin = 'https://letenkov.ru'
pages = {}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.title = ''
        self.in_title = False
        self.tags = []
        self.ids = set()
        self.schema = []
        self.feed(path.read_text(encoding='utf-8'))
        self.close()

    def handle_starttag(self, tag, attrs):
        self.in_title = tag == 'title'
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, (self.path, attrs['id'])
            self.ids.add(attrs['id'])
        assert tag != 'form', self.path
        if tag == 'script':
            assert attrs.get('src', '/').startswith('/') and not attrs.get('src', '').startswith('//'), self.path

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data.strip()
        if self.tags and self.tags[-1][1].get('type') == 'application/ld+json':
            self.schema.append(json.loads(data))

    def select(self, tag):
        return [attrs for name, attrs in self.tags if name == tag]


def check(base, href):
    url = urlsplit(urljoin(origin + base, href))
    if url.scheme == 'mailto':
        assert url.path == 'eugene@letenkov.ru', href
        return
    assert url.scheme == 'https' and href and href != '#', (base, href)
    if url.netloc != 'letenkov.ru':
        assert href in external or href in evidence, href
        return
    target = root / unquote(url.path).lstrip('/')
    if target.is_dir():
        target /= 'index.html'
    assert target.is_file(), (base, href)
    if url.fragment:
        assert unquote(url.fragment) in pages[target].ids, (base, href)


external = {'https://t.me/letenkov', 'https://github.com/letenkov', 'https://linkedin.com/in/letenkov'}
evidence = {
    'https://github.com/letenkov-ru/website/releases/tag/v0.3.0',
    'https://github.com/letenkov-ru/website/blob/v0.3.0/scripts/check.py',
}
for path in root.rglob('*.html'):
    pages[path] = Page(path)
for path, page in pages.items():
    for _, attrs in page.tags:
        for key in ('href', 'src'):
            if key in attrs:
                check('/' + path.relative_to(root).as_posix(), attrs[key])

assert (root / 'robots.txt').stat().st_size
for name in ('sitemap.xml', 'ru/sitemap.xml', 'en/sitemap.xml'):
    for node in ElementTree.parse(root / name).findall('.//{*}loc'):
        check('/', node.text)

def card_ids(page):
    return [card['id'] for card in page.select('article')]


def subjects(page):
    return [parse_qs(urlsplit(a['href']).query)['subject'][0]
            for a in page.select('a') if a.get('class') == 'inquiry']


def related(page):
    return [a['href'] for a in page.select('a') if a.get('class') == 'crosslink']


services = card_ids(pages[root / 'services/index.html'])
assert {'consultation', 'discovery', 'audit', 'design', 'pilot', 'implementation', 'support'} <= set(services)
catalog = card_ids(pages[root / 'solutions/index.html'])
featured = card_ids(pages[root / 'index.html'])
assert len(catalog) >= 14 and len(featured) == 6
assert {'documents', 'reporting', 'knowledge', 'contracts', 'audit', 'mvp'} == set(featured)
assert featured == [key for key in catalog if key in featured]
slugs = ['', 'about/', 'expertise/', 'solutions/'] + [f'solutions/{key}/' for key in catalog]
slugs += ['services/'] + [f'services/{key}/' for key in services]
portfolio = card_ids(pages[root / 'portfolio/index.html'])
assert {'catalog', 'funnel', 'invoices'} <= set(portfolio)
slugs += ['portfolio/'] + [f'portfolio/{key}/' for key in portfolio]
industries = card_ids(pages[root / 'industries/index.html'])
assert {'retail', 'professional-services'} <= set(industries)
slugs += ['industries/'] + [f'industries/{key}/' for key in industries]

posts = card_ids(pages[root / 'posts/index.html'])
assert {'report-reconciliation', 'release-latency'} <= set(posts)
slugs += ['posts/'] + [f'posts/{key}/' for key in posts]

titles, descriptions = set(), set()
for prefix, language in [('', 'ru'), ('en/', 'en')]:
    sitemap = ElementTree.parse(root / language / 'sitemap.xml')
    locations = {node.text for node in sitemap.findall('.//{*}loc')}
    for slug in slugs:
        path = root / prefix / slug / 'index.html'
        page = pages[path]
        url = origin + '/' + prefix + slug
        assert url in locations, url
        assert page.title and page.title not in titles, path
        titles.add(page.title)
        assert page.select('html')[0]['lang'] == language
        assert len(page.select('h1')) == len(page.select('title')) == 1, path
        links = page.select('link')
        assert [x['href'] for x in links if x['rel'] == 'canonical'] == [url]
        assert {x['hreflang']: x['href'] for x in links if 'hreflang' in x} == {
            'ru': origin + '/' + slug, 'en': origin + '/en/' + slug}
        meta = {x.get('property', x.get('name')): x.get('content') for x in page.select('meta')}
        assert meta['og:url'] == url and meta['og:title'].strip()
        assert meta['description'] == meta['og:description'].strip() != ''
        assert meta['description'] not in descriptions, path
        descriptions.add(meta['description'])
        is_post = slug.startswith('posts/') and slug != 'posts/'
        assert len(page.schema) == (2 if is_post else 1), path
        person = page.schema[0]
        assert person['@type'] == 'Person' and person['name'] and 'image' not in person
        urls = {x['href'] for x in page.select('a')}
        assert external <= urls and 'mailto:eugene@letenkov.ru' in urls
        alternate = ('/' if prefix else '/en/') + slug
        assert [a['href'] for a in page.select('a') if 'lang' in a] == [alternate], path
        assert '/' + prefix + 'solutions/' in urls, path
        assert '/' + prefix + 'services/' in urls, path
        assert '/' + prefix + 'portfolio/' in urls, path
        if slug in ('solutions/', 'services/'):
            assert '/' + prefix + 'industries/' in urls, path
        assert '/' + prefix + 'posts/' in urls, path
        if slug in ('industries/', 'portfolio/', 'posts/'):
            keys = {'industries/': industries, 'portfolio/': portfolio, 'posts/': posts}[slug]
            if slug == 'posts/':
                dates = [tag['datetime'] for tag in page.select('time')]
                assert len(dates) == len(posts) and dates == sorted(dates, reverse=True), path
            assert card_ids(page) == keys, path
            targets = ['/' + prefix + slug + key + '/' for key in keys]
            assert [a['href'] for a in page.select('a') if a['href'] in targets] == targets, path
        elif is_post:
            post = page.schema[1]
            assert post['@type'] == 'BlogPosting' and post['url'] == url, path
            assert post['headline'] == meta['og:title'] and post['description'] == meta['description'], path
            assert post['inLanguage'] == language and post['author']['@id'] == person['@id'], path
            assert post['datePublished'] == meta['article:published_time'], path
            assert [t['datetime'] for t in page.select('time')] == [post['datePublished'][:10]], path
            assert subjects(page) == [post['headline']], path
            solution, = related(page)
            assert solution.startswith('/' + prefix + 'solutions/'), path
            target = pages[root / solution.lstrip('/') / 'index.html']
            assert '/' + prefix + slug in [a['href'] for a in target.select('a')], path
            next_slug = posts[(posts.index(slug.split('/')[1]) + 1) % len(posts)]
            assert [a['href'] for a in page.select('a') if a.get('class') == 'next-post'] == [
                '/' + prefix + 'posts/' + next_slug + '/'], path
        elif slug.startswith(('industries/', 'portfolio/')):
            assert subjects(page) == [meta['og:title']], path
            links = related(page)
            assert len(links) == 2, path
            assert links[0].startswith('/' + prefix + 'solutions/'), path
            assert links[1].startswith('/' + prefix + 'services/'), path
            assert links[1] in related(pages[root / links[0].lstrip('/') / 'index.html']), path
            if language == 'en':
                assert links == ['/en' + dest for dest in related(pages[root / slug / 'index.html'])], path
            if slug.startswith('industries/'):
                solution = pages[root / links[0].lstrip('/') / 'index.html']
                assert '/' + prefix + slug in [a['href'] for a in solution.select('a')], path
                demos = [a['href'] for a in page.select('a') if a.get('class') == 'example']
                expected = {'industries/retail/': 'invoices', 'industries/professional-services/': 'funnel'}
                if slug in expected:
                    assert demos == ['/' + prefix + 'portfolio/' + expected[slug] + '/'], path
                assert len(demos) <= 1, path
                for demo in demos:
                    assert demo.startswith('/' + prefix + 'portfolio/'), path
                    assert related(pages[root / demo.lstrip('/') / 'index.html']) == links, path
                if language == 'en':
                    assert demos == ['/en' + a['href'] for a in pages[root / slug / 'index.html'].select('a')
                                     if a.get('class') == 'example'], path
            elif slug == 'portfolio/catalog/':
                assert evidence <= urls, path
            elif slug == 'portfolio/invoices/':
                assert [row['data-result'] for row in page.select('details')] == [
                    'match', 'mismatch', 'duplicate', 'missing'], path
            elif slug == 'portfolio/funnel/':
                assert [(int(m['value']), int(m['max'])) for m in page.select('meter')] == [
                    (8, 8), (6, 8), (4, 8), (2, 8)], path
                assert len(page.select('dt')) == 8, path
        elif slug in ('', 'solutions/', 'services/'):
            ids = {'': featured, 'solutions/': catalog, 'services/': services}[slug]
            assert card_ids(page) == ids, path
            targets = ['/' + prefix + (slug or 'solutions/') + key + '/' for key in ids]
            assert [a['href'] for a in page.select('a') if a['href'] in targets] == targets, path
            assert subjects(page) == [subjects(pages[root / target.lstrip('/') / 'index.html'])[0]
                                      for target in targets], path
            if not slug:
                assert {'solutions', 'services', 'contact'} <= page.ids
        elif slug.startswith(('solutions/', 'services/')):
            assert subjects(page) == [meta['og:title']], path
            assert len(page.select('h2')) >= 7, path  # Five sections, related links and footer.
            section = 'services/' if slug.startswith('solutions/') else 'solutions/'
            destinations = related(page)
            assert destinations and len(destinations) == len(set(destinations)), path
            for dest in destinations:
                assert dest.startswith('/' + prefix + section), (path, dest)
                target = pages[root / dest.lstrip('/') / 'index.html']
                assert '/' + prefix + slug in related(target), (path, dest)
            if language == 'en':
                original = pages[root / slug / 'index.html']
                assert destinations == ['/en' + dest for dest in related(original)], path
assert (root / 'ru/index.html') in pages
print(f'Checked {len(titles)} content pages, {len(pages)} HTML files and three sitemaps')
