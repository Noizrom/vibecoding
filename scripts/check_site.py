"""Smoke-test the static site and ensure the download matches its source."""

from functools import partial
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from pathlib import Path
from tarfile import open as open_tar
from threading import Thread
from urllib.parse import urljoin, urlsplit
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1] / 'deck'


class LocalAssets(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.references: set[str] = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        url = attrs.get('href' if tag in {'a', 'link'} else 'src')
        if url and urlsplit(url).path and not urlsplit(url).netloc and not urlsplit(url).scheme:
            self.references.add(url)


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def read_url(url: str) -> bytes:
    with urlopen(url, timeout=5) as response:
        return response.read()


def check_archive(data: bytes) -> None:
    kit = ROOT / 'kit' / 'vibe-demo'
    expected = {
        path.relative_to(kit.parent).as_posix(): path
        for path in kit.rglob('*') if path.is_file()
    }
    with open_tar(fileobj=BytesIO(data), mode='r:gz') as archive:
        files = [member for member in archive if not member.isdir()]
        if sorted(member.name for member in files) != sorted(expected):
            raise SystemExit('Download does not contain exactly the starter kit files')
        for member in files:
            if not member.isfile() or archive.extractfile(member).read() != expected[member.name].read_bytes():
                raise SystemExit(f'Download differs from source: {member.name}')
    print(f'Download matches all {len(expected)} starter kit files')


def main() -> None:
    handler = partial(QuietHandler, directory=ROOT)
    with ThreadingHTTPServer(('127.0.0.1', 0), handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f'http://127.0.0.1:{server.server_port}'
        checked = set()
        try:
            for page in ('/', '/handson/', '/kit/'):
                url = base + page
                html = LocalAssets()
                html.feed(read_url(url).decode())
                for reference in sorted(html.references):
                    target = urljoin(url, reference)
                    if target not in checked:
                        read_url(target)
                        checked.add(target)
            check_archive(read_url(base + '/kit/vibe-demo.tar.gz'))
        finally:
            server.shutdown()
            thread.join()
    print(f'Deck, hands-on and kit served successfully; verified {len(checked)} local links and assets')


if __name__ == '__main__':
    main()
