"""Check the production export with the Python standard library."""
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree

root = Path(sys.argv[1])
origin = 'https://letenkov.ru'
pages = {}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.ids = set()
        self.schema = []
        self.feed(path.read_text(encoding='utf-8'))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, (path, attrs['id'])
            self.ids.add(attrs['id'])
        assert tag != 'form', path
        if tag == 'script':
            assert attrs.get('src', '/').startswith('/') and not attrs.get('src', '').startswith('//'), path

    def handle_data(self, data):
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
        assert href in external, href
        return
    target = root / unquote(url.path).lstrip('/')
    if target.is_dir():
        target /= 'index.html'
    assert target.is_file(), (base, href)
    if url.fragment:
        assert unquote(url.fragment) in pages[target].ids, (base, href)


external = {'https://t.me/letenkov', 'https://github.com/letenkov', 'https://linkedin.com/in/letenkov'}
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

for prefix, language in [('', 'ru'), ('en/', 'en')]:
    for slug in ('', 'about/', 'expertise/'):
        path = root / prefix / slug / 'index.html'
        page = pages[path]
        url = origin + '/' + prefix + slug
        assert page.select('html')[0]['lang'] == language
        assert len(page.select('h1')) == len(page.select('title')) == 1, path
        links = page.select('link')
        assert [x['href'] for x in links if x['rel'] == 'canonical'] == [url]
        assert {x['hreflang']: x['href'] for x in links if 'hreflang' in x} == {
            'ru': origin + '/' + slug, 'en': origin + '/en/' + slug}
        meta = {x.get('property', x.get('name')): x.get('content') for x in page.select('meta')}
        assert meta['og:url'] == url and meta['og:title'].strip()
        assert meta['description'] == meta['og:description'].strip() != ''
        person, = page.schema
        assert person['@type'] == 'Person' and person['name'] and 'image' not in person
        urls = {x['href'] for x in page.select('a')}
        assert external <= urls and 'mailto:eugene@letenkov.ru' in urls
        if not slug:
            assert len(page.select('article')) >= 4
            assert len([u for u in urls if '?subject=' in u]) == len(page.select('article'))
print(f'Checked {len(pages)} HTML files and three sitemaps')
