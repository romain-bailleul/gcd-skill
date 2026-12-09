"""Tests for sitemap discovery, DOM HTML-to-Markdown conversion, gzip, and content sha256."""

import gzip
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests.helpers import load_script

scraper = load_script("scrape-gcd-docs")
sync = load_script("sync-skill")
release_note = load_script("docs-release-note")

BASE_URL = "https://documentation.s3ns.fr"


class SitemapDiscoveryTests(unittest.TestCase):
    def test_parse_sitemap_xml_handles_index_urlset_and_invalid(self):
        index_xml = (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            f"<sitemap><loc>{BASE_URL}/sitemap_1_of_2.xml</loc></sitemap>"
            f"<sitemap><loc>{BASE_URL}/sitemap_2_of_2.xml</loc></sitemap>"
            "</sitemapindex>"
        )
        kind, locs = scraper.parse_sitemap_xml(index_xml)
        self.assertEqual(kind, "sitemapindex")
        self.assertEqual(len(locs), 2)

        urlset_xml = (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            f"<url><loc>{BASE_URL}/spanner/docs/tpc-differences</loc></url>"
            "</urlset>"
        )
        kind2, locs2 = scraper.parse_sitemap_xml(urlset_xml)
        self.assertEqual(kind2, "urlset")
        self.assertEqual(locs2, [f"{BASE_URL}/spanner/docs/tpc-differences"])

        self.assertEqual(scraper.parse_sitemap_xml("<not-xml"), ("", []))

    def test_filter_sitemap_paths_keeps_tpc_and_landings_and_drops_ignored_or_foreign(self):
        urls = [
            f"{BASE_URL}/network-connectivity/docs/network-connectivity-center/tpc-differences",
            f"{BASE_URL}/spanner/docs",
            f"{BASE_URL}/python/docs",  # ignored SDK portal
            f"{BASE_URL}/docs/overview/tpc-key-differences",
            f"{BASE_URL}/compute/docs/instances/create-vm",  # deep non-tpc guide
            "https://evil.example/spanner/docs/tpc-differences",  # foreign host
            "http://documentation.s3ns.fr/vpc/docs/tpc-differences",  # non-HTTPS
        ]
        paths, prods = scraper.filter_sitemap_paths(urls, BASE_URL)
        self.assertEqual(
            paths,
            [
                "/docs/overview/tpc-key-differences",
                "/network-connectivity/docs/network-connectivity-center/tpc-differences",
                "/spanner/docs",
            ],
        )
        self.assertIn("spanner", prods)
        self.assertIn("network-connectivity", prods)
        self.assertNotIn("python", prods)

    def test_discover_sitemap_paths_fetches_sub_sitemaps_via_fetch_http(self):
        index_xml = (
            '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            f"<sitemap><loc>{BASE_URL}/sitemap_1.xml</loc></sitemap>"
            "<sitemap><loc>https://other.example/sitemap_evil.xml</loc></sitemap>"
            "</sitemapindex>"
        )
        sub_xml = (
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            f"<url><loc>{BASE_URL}/network-connectivity/docs/network-connectivity-center/tpc-differences</loc></url>"
            f"<url><loc>{BASE_URL}/spanner/docs</loc></url>"
            "</urlset>"
        )
        responses = {
            "/sitemap.xml": {"html": index_xml, "final_url": BASE_URL + "/sitemap.xml"},
            "/sitemap_1.xml": {"html": sub_xml, "final_url": BASE_URL + "/sitemap_1.xml"},
        }
        seen_paths: list[str] = []

        def fake_fetch(_base, path, _headers):
            seen_paths.append(path)
            return responses.get(path)

        with mock.patch.object(scraper, "fetch_http", fake_fetch):
            paths, prods = scraper.discover_sitemap_paths(BASE_URL, {}, workers=2)

        self.assertEqual(
            paths,
            [
                "/network-connectivity/docs/network-connectivity-center/tpc-differences",
                "/spanner/docs",
            ],
        )
        self.assertIn("spanner", prods)
        self.assertNotIn("/sitemap_evil.xml", seen_paths)

    def test_discover_sitemap_paths_when_missing_returns_empty(self):
        with mock.patch.object(scraper, "fetch_http", return_value={"gone": 404}):
            self.assertEqual(scraper.discover_sitemap_paths(BASE_URL, {}, workers=2), ([], []))


class FallbackAndGzipTests(unittest.TestCase):
    def test_is_fallback_redirect_rejects_hash_redirect_fragment(self):
        redirected, final_path = scraper.is_fallback_redirect(
            "/unknown/docs/tpc-differences",
            f"{BASE_URL}/docs/overview/tpc-key-differences#redirect",
            "<html><title>Overview</title></html>",
        )
        self.assertTrue(redirected)
        self.assertEqual(final_path, "/docs/overview/tpc-key-differences")

        redirected_any, _ = scraper.is_fallback_redirect(
            "/unknown/docs",
            f"{BASE_URL}/docs/something#redirect",
            "<html><title>Something</title></html>",
        )
        self.assertTrue(redirected_any)

    def test_fetch_http_decompresses_gzip_payload(self):
        body = "<html><title>Spanner | S3NS</title><body><article><p>Hello gzip</p></article></body></html>"
        gz = gzip.compress(body.encode("utf-8"))
        resp = mock.MagicMock()
        resp.status = 200
        resp.headers = {"Content-Encoding": "gzip"}
        resp.geturl.return_value = BASE_URL + "/spanner/docs"
        resp.read.return_value = gz
        resp.__enter__.return_value = resp

        with mock.patch.object(scraper.urllib.request, "urlopen", return_value=resp):
            result = scraper.fetch_http(BASE_URL, "/spanner/docs", {})

        self.assertIsNotNone(result)
        self.assertIn("Hello gzip", result["html"])


class DomMarkdownAndSha256Tests(unittest.TestCase):
    def test_html_to_markdown_strips_breadcrumbs_handles_mismatched_headings_and_builds_gfm_tables(self):
        sample_html = """
        <div class="devsite-article-meta nocontent" role="navigation">
          <ul class="devsite-breadcrumb-list">
            <li><a href="https://documentation.s3ns.fr/">Home</a></li>
            <li><a href="https://documentation.s3ns.fr/docs">Documentation</a></li>
          </ul>
        </div>
        <h1 class="devsite-page-title">Compute Engine in Cloud de Confiance versus Google Cloud</h1>
        <p>Intro paragraph with <a href="/compute/docs/overview">\n  Compute Engine overview\n</a>.</p>
        <h2>Key differences</h2>
        <ul>
          <li><p>Only four machine series are available\nin Cloud de Confiance.</p></li>
          <li><p>Hyperdisk Balanced is supported.</p></li>
        </ul>
        <h3>Hardware and OS</h3>
        <table>
          <tbody>
            <tr>
              <td><strong>Machine types</strong></td>
              <td>Only C4, C3, M3, and A3 are available.<ul><li><code>c4-standard</code></li></ul></td>
            </tr>
            <tr>
              <td><strong>Disks</strong></td>
              <td>Hyperdisk Balanced and Hyperdisk Balanced HA.</td>
            </tr>
          </tbody>
        </table>
        <h3 id="related">Related products</h2>
        <p>Except as otherwise noted, the content of this page is licensed under CC BY 4.0.</p>
        <div class="devsite-floating-action-buttons"></div>
        """
        md = scraper.html_to_markdown(sample_html)

        self.assertNotIn("Home", md)
        self.assertNotIn("Except as otherwise noted", md)
        self.assertIn("[Compute Engine overview](/compute/docs/overview)", md)
        self.assertIn("### Related products", md)
        self.assertIn("| --- | --- |", md)
        self.assertIn("| **Machine types** | Only C4, C3, M3, and A3 are available. - `c4-standard` |", md)

        # Verify sync-skill.py parse_tpc_markdown extracts every bullet and table row cleanly.
        stripped = scraper._strip_duplicate_h1(
            md, "Compute Engine in Cloud de Confiance versus Google Cloud"
        )
        self.assertFalse(stripped.startswith("# Compute Engine"))
        full_doc = (
            "# Compute Engine in Cloud de Confiance versus Google Cloud\n\n"
            "Source: https://documentation.s3ns.fr/compute/docs/tpc-differences\n"
            "Last updated: 2026-12-08\n\n"
            + stripped
        )
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "docs-raw-s3ns" / "compute_tpc-differences.md"
            p.parent.mkdir(parents=True)
            p.write_text(full_doc, encoding="utf-8")
            parsed = sync.parse_tpc_markdown(p)

        self.assertEqual(parsed["title"], "Compute Engine")
        self.assertEqual(len(parsed["bullets"]), 2)
        self.assertEqual(len(parsed["sections"]), 1)
        sec_name, rows = parsed["sections"][0]
        self.assertEqual(sec_name, "Hardware and OS")
        self.assertEqual([r[0] for r in rows], ["Machine types", "Disks"])
        self.assertIn("`c4-standard`", rows[0][1])

    def test_docs_release_note_uses_manifest_sha256_for_redated_pages(self):
        sha = scraper.content_sha256("Same body content")
        with tempfile.TemporaryDirectory() as tmp:
            old_dir = Path(tmp) / "old"
            new_dir = Path(tmp) / "new"
            old_dir.mkdir()
            new_dir.mkdir()
            (old_dir / "a.md").write_text("# A\n\nSource: u\nLast updated: 2026-11-01\n\nSame body content\n", encoding="utf-8")
            (new_dir / "a.md").write_text("# A\n\nSource: u\nLast updated: 2026-12-08\n\nSame body content\n", encoding="utf-8")
            (old_dir / "_manifest.json").write_text(
                json.dumps({"/a/docs": {"filename": "a.md", "last_updated": "2026-11-01", "sha256": sha}}),
                encoding="utf-8",
            )
            (new_dir / "_manifest.json").write_text(
                json.dumps({"/a/docs": {"filename": "a.md", "last_updated": "2026-12-08", "sha256": sha}}),
                encoding="utf-8",
            )
            changes = release_note.compare_region(old_dir, new_dir)

        self.assertEqual(changes.changed, [])
        self.assertEqual(changes.redated, 1)


if __name__ == "__main__":
    unittest.main()
