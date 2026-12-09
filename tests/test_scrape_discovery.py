"""Tests for sub-product tpc-differences discovery and explicit seed coverage."""

import unittest

from tests.helpers import load_script

scraper = load_script("scrape-gcd-docs")


def _article(links: tuple[str, ...]) -> str:
    anchors = "".join(f'<a href="{link}">{link}</a>' for link in links)
    return (
        "<html><head><title>Sub-product | S3NS</title></head><body>"
        f'<article class="devsite-article">{anchors}</article></body></html>'
    )


class ScraperDiscoveryTest(unittest.TestCase):
    def test_getProductPages_includesNccAndEssentialContacts(self):
        pages = set(scraper.get_product_pages("s3ns"))
        self.assertIn("/network-connectivity/docs/network-connectivity-center", pages)
        self.assertIn(
            "/network-connectivity/docs/network-connectivity-center/tpc-differences",
            pages,
        )
        self.assertIn("/resource-manager/docs/managing-notification-contacts", pages)

    def test_discoverLinks_fromSubProductPage_discoversTpcDifferences(self):
        products = set(scraper.get_products("s3ns"))
        seeded = scraper.get_explicitly_seeded_products()
        page_html = _article(
            (
                "/network-connectivity/docs/network-connectivity-center/tpc-differences",
                "/network-connectivity/docs/network-connectivity-center/concepts/overview",
            )
        )

        new_paths, _ = scraper.discover_links_from_page(
            "/network-connectivity/docs/network-connectivity-center",
            page_html,
            products,
            seeded,
        )

        self.assertIn(
            "/network-connectivity/docs/network-connectivity-center/tpc-differences",
            new_paths,
        )
        self.assertNotIn(
            "/network-connectivity/docs/network-connectivity-center/concepts/overview",
            new_paths,
        )

    def test_discoverLinks_onExcludedHub_doesNotExpandViaSubProductBranch(self):
        products = set(scraper.get_products("s3ns"))
        seeded = scraper.get_explicitly_seeded_products()
        page_html = _article(("/some-unoffered/docs/guide",))

        new_paths, new_prods = scraper.discover_links_from_page(
            "/docs/product-list",
            page_html,
            products,
            seeded,
        )

        self.assertEqual(new_paths, [])
        self.assertEqual(new_prods, [])


if __name__ == "__main__":
    unittest.main()
