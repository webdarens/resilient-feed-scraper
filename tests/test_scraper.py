import unittest

from feedscraper.dedup import content_fingerprint
from feedscraper.extract import clean_html_text
from feedscraper.proxy_pool import ProxyPool


class ScraperTests(unittest.TestCase):
    def test_cross_post_dedup_ignores_changed_links(self) -> None:
        a = content_fingerprint("Python Async Scraper Needed", "Scrape 10k product pages daily and export JSON. Contact @user_one https://site.a/1")
        b = content_fingerprint("Python Async Scraper Needed", "Scrape 10k product pages daily and export JSON. Contact @other_handle https://site.b/2")
        self.assertTrue(a and a == b)

    def test_proxy_backoff_and_recovery(self) -> None:
        pool = ProxyPool(["socks5://p1:1080", "socks5://p2:1080"], base_cooldown_sec=30.0)
        p1 = pool.pick(now=10.0)
        self.assertIsNotNone(p1)
        pool.mark_bad("socks5://p1:1080", now=10.0)
        self.assertEqual(pool.pick(now=20.0).url, "socks5://p2:1080")
        pool.mark_ok("socks5://p1:1080", elapsed_ms=25.0)
        self.assertEqual(pool.pick(now=25.0).url, "socks5://p1:1080")

    def test_clean_html(self) -> None:
        self.assertEqual(clean_html_text("<p>Hello &amp; <b>world</b></p>"), "Hello & world")


if __name__ == "__main__":
    unittest.main()
