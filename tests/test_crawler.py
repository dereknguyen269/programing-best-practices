import asyncio
import importlib.util
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('crawl',ROOT/'scripts/crawler/crawl.py')
crawl=importlib.util.module_from_spec(spec)
spec.loader.exec_module(crawl)

class CrawlerTests(unittest.IsolatedAsyncioTestCase):
    def test_url_validation(self):
        for url in ('http://127.0.0.1/','http://169.254.169.254/','http://[::1]/','https://user:pass@example.com/','file:///etc/passwd','http://localhost/'):
            with self.subTest(url=url),self.assertRaises(ValueError): crawl.validate_public_url(url)
        crawl.validate_public_url('https://example.org/')
    def test_catalog_filtering(self):
        rows=crawl.ContentCrawler().extract_links_from_readme()
        self.assertEqual(len({r['id'] for r in rows}),len(rows))
        self.assertTrue(any(r['subcategory']=='Python' for r in rows))
    async def test_bounded_response(self):
        class Response:
            charset='utf-8';content_length=crawl.MAX_BYTES+1
        with self.assertRaises(ValueError): await crawl.bounded_text(Response())
        class Stream:
            async def iter_chunked(self,size):
                yield b'x'*crawl.MAX_BYTES
                yield b'x'
        class Chunked:
            charset='utf-8';content_length=None;content=Stream()
        with self.assertRaises(ValueError): await crawl.bounded_text(Chunked())
    async def test_public_resolver_rejects_loopback(self):
        with self.assertRaises(OSError):
            await crawl.PublicResolver().resolve('localhost',80)

    async def test_fetch_and_redirect(self):
        from unittest.mock import patch
        class Stream:
            async def iter_chunked(self,size):
                yield b"<article><h1>Python guide</h1><p>Use clear names.</p></article>"
        class Response:
            status=200; reason="OK"; content_type="text/html"
            headers={"content-type":"text/html"}; charset="utf-8"; content_length=None; content=Stream()
            async def __aenter__(self): return self
            async def __aexit__(self,*args): pass
        class Session:
            def get(self,url,**kwargs):
                self.last=url
                return Response()
        crawler=crawl.ContentCrawler()
        crawler.session=Session()
        with patch.object(crawl,"REQUEST_DELAY",0):
            result=await crawler.fetch_content("https://example.org/python")
        self.assertIn("Use clear names",result["content"])
        class Redirect(Response):
            status=302; headers={"Location":"http://127.0.0.1/private"}
        class RedirectSession:
            def get(self,url,**kwargs):
                return Redirect()
        crawler.session=RedirectSession()
        with self.assertRaises(ValueError):
            async with crawler.public_get("https://example.org/python"):
                self.fail("Unsafe redirect accepted")
