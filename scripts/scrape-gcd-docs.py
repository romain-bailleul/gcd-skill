#!/usr/bin/env python3
"""Scrape sovereign cloud documentation.

Supports multiple regions:
  - berlin: Google Cloud Dedicated in Germany (berlin.devsitetest.how)
  - s3ns:   Cloud de Confiance by S3NS in France (documentation.s3ns.fr)

Uses fast parallel SSR HTTP fetching by default (standard library urllib +
ThreadPoolExecutor), with optional Playwright headless browser rendering
(--use-playwright) as a fallback.

Crawls and dynamically discovers:
  1. Product catalog (/products), release notes (/release-notes), and all
     cross-cutting pages under /docs/*
  2. All available products dynamically discovered from /products,
     /release-notes, and /docs/* category pages (in addition to known seeds)
  3. Per-product landing pages (/<product>/docs or /<product>/overview)
  4. Per-product tpc-differences pages (/<product>/docs/tpc-differences or
     /<product>/tpc-differences)
  5. Explicit product sub-pages known to contain sovereign-cloud-specific
     content, plus 1st-level <article> links for newly discovered products

Detects and skips fallback redirects to /docs/tpc-differences (or
/docs/overview/tpc-key-differences) when a product or tpc-differences page
does not exist, and cleans up stale files not present in the new manifest.

Tracks last-updated dates and full page manifests for incremental updates
and automated skill synchronization (via scripts/sync-skill.py).

Usage:
    python3 scripts/scrape-gcd-docs.py [--region berlin|s3ns|all] [--output-dir DIR] [--use-playwright]
"""

import argparse
from collections import deque
from concurrent.futures import ThreadPoolExecutor, as_completed
import gzip
import hashlib
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

# -- Region configurations ----------------------------------------------------

REGIONS = {
    "berlin": {
        "name": "Google Cloud Dedicated in Germany",
        "base_url": "https://berlin.devsitetest.how",
        "extra_headers": {"X-DevSite-Proxy": "gcd"},
        "default_output_dir": "docs-raw",
    },
    "s3ns": {
        "name": "Cloud de Confiance by S3NS",
        "base_url": "https://documentation.s3ns.fr",
        "extra_headers": {},
        "default_output_dir": "docs-raw-s3ns",
    },
}

MAX_RETRIES = 3
PAGE_TIMEOUT = 30_000
NETWORK_IDLE_TIMEOUT = 10_000
HTTP_TIMEOUT_SECONDS = 20
DEFAULT_WORKERS = 10

# HTTP statuses that prove a page no longer exists. Any other failure (403, 5xx,
# timeouts, connection errors) is a failed fetch, and the previous copy is kept.
GONE_HTTP_STATUSES = frozenset({404, 410})
# Failures not worth retrying. They are still failures, not proof of removal.
NO_RETRY_HTTP_STATUSES = frozenset({400, 403})

# -- Product lists -------------------------------------------------------------

# Core products available in both regions (baseline seeds; new products are
# also discovered dynamically from /products, /release-notes, and /docs/*).
CORE_PRODUCTS = [
    "access-context-manager",
    "api-keys",
    "artifact-registry",
    "assured-workloads/access-transparency",
    "bigquery",
    "bigtable",
    "billing",
    "composer",
    "compute",
    "dns",
    "filestore",
    "iam",
    "kms",
    "kubernetes-engine",
    "logging",
    "managed-spark",
    "monitoring",
    "pubsub",
    "resource-manager",
    "run",
    "secret-manager",
    "service-usage",
    "sql",
    "storage",
    "storage-transfer",
]

# Networking products available in both regions (referenced in both regions'
# key-differences documentation and /products catalog)
NETWORKING_PRODUCTS = [
    "armor",
    "firewall",
    "load-balancing",
    "nat",
    "network-connectivity",
    "network-tiers",
    "vpc",
    "vpc-service-controls",
]

# Products documented without a /docs segment in their URL path
NON_DOCS_PRODUCTS = [
    "gemini-enterprise-agent-platform",
    "organization-policy",
]

# Additional products documented in the S3NS region (or cross-referenced)
S3NS_EXTRA_PRODUCTS = [
    "api-registry",
    "code",
    "container-optimized-os",
    "lakehouse",
    "marketplace",
    "sdk",
    "service-directory",
]


def get_products(region: str) -> list[str]:
    """Return the initial seed product list for a given region."""
    products = CORE_PRODUCTS + NETWORKING_PRODUCTS + NON_DOCS_PRODUCTS
    if region == "s3ns":
        products = products + S3NS_EXTRA_PRODUCTS
    return sorted(set(products))


# Paths that are deep GCP docs trees we should NOT recurse into blindly.
DEEP_CRAWL_BLOCKLIST = {
    "ai-introduction", "samples", "pricing", "quotas-limits", "resources", "api",
}

# Product sub-pages known to contain sovereign-cloud-specific content
# (rewritten with region endpoints, project prefixes, etc.).
COMMON_PRODUCT_PAGES = [
    "/access-context-manager/docs/create-access-level",
    "/access-context-manager/docs/create-access-policy",
    "/access-context-manager/docs/create-basic-access-level",
    "/access-context-manager/docs/manage-access-levels",
    "/access-context-manager/docs/reference/rest",
    "/access-context-manager/docs/release-notes",
    "/api-keys/docs/quotas",
    "/api-keys/docs/reference/rest",
    "/api-keys/docs/release-notes",
    "/artifact-registry/docs/access-control",
    "/artifact-registry/docs/quickstarts",
    "/artifact-registry/docs/reference/rest",
    "/artifact-registry/docs/release-notes",
    "/bigquery/docs/bq-command-line-tool",
    "/bigquery/docs/controlling-costs",
    "/bigquery/docs/create-machine-learning-model",
    "/bigquery/docs/custom-quotas",
    "/bigquery/docs/dataframes-quickstart",
    "/bigquery/docs/exporting-data",
    "/bigquery/docs/loading-data-cloud-storage-csv",
    "/bigquery/docs/quickstarts/load-data-bq",
    "/bigquery/docs/quickstarts/query-public-dataset-console",
    "/bigquery/docs/quickstarts/quickstart-client-libraries",
    "/bigquery/docs/release-notes",
    "/bigquery/docs/reservations-intro",
    "/bigquery/docs/tables",
    "/bigquery/docs/troubleshoot-quotas",
    "/compute/docs/disks/hyperdisks",
    "/compute/docs/gpus",
    "/compute/docs/instances/create-start-instance",
    "/compute/docs/instances/ssh",
    "/compute/docs/reference/rest/v1",
    "/compute/docs/release-notes",
    "/compute/shielded-vm/docs",
    "/dns/docs/overview",
    "/dns/docs/policies",
    "/dns/docs/records",
    "/dns/docs/release-notes",
    "/dns/docs/set-up-dns-records-domain-name",
    "/dns/docs/zones",
    "/iam/docs/attach-service-accounts",
    "/iam/docs/configuring-temporary-access",
    "/iam/docs/creating-custom-roles",
    "/iam/docs/grant-role-console",
    "/iam/docs/granting-changing-revoking-access",
    "/iam/docs/manage-access-other-resources",
    "/iam/docs/permissions-change-log",
    "/iam/docs/reference/rest",
    "/iam/docs/release-notes",
    "/iam/docs/roles-overview",
    "/iam/docs/service-account-creds",
    "/iam/docs/service-accounts-create",
    "/iam/docs/service-agents",
    "/iam/docs/workforce-identity-federation",
    "/iam/docs/workload-identity-federation",
    "/iam/docs/write-policy-client-libraries",
    "/kms/docs/creating-keys",
    "/kms/docs/destroy-restore",
    "/kms/docs/importing-a-key",
    "/kms/docs/reference/rest",
    "/kms/docs/release-notes",
    "/kms/docs/retrieve-public-key",
    "/kubernetes-engine/docs/concepts/kubernetes-engine-overview",
    "/kubernetes-engine/docs/concepts/machine-learning",
    "/kubernetes-engine/docs/how-to/cluster-access-for-kubectl",
    "/kubernetes-engine/docs/how-to/workload-identity",
    "/kubernetes-engine/docs/quickstarts/create-cluster",
    "/kubernetes-engine/docs/reference/rest",
    "/kubernetes-engine/docs/release-notes",
    "/logging/docs/audit",
    "/logging/docs/buckets",
    "/logging/docs/reference/libraries",
    "/logging/docs/reference/v2/rest",
    "/logging/docs/release-notes",
    "/logging/docs/view/building-queries",
    "/logging/docs/view/logs-viewer-interface",
    "/logging/docs/write-query-log-entries-gcloud",
    "/monitoring/docs/reference/libraries",
    "/monitoring/docs/release-notes",
    "/pubsub/docs/access-control",
    "/pubsub/docs/create-topic",
    "/pubsub/docs/monitoring",
    "/pubsub/docs/publish-receive-messages-console",
    "/pubsub/docs/publish-receive-messages-gcloud",
    "/pubsub/docs/publisher",
    "/pubsub/docs/release-notes",
    "/pubsub/docs/resource-location-restriction",
    "/pubsub/docs/troubleshooting",
    "/resource-manager/docs/authorizing",
    "/resource-manager/docs/creating-managing-folders",
    "/resource-manager/docs/creating-managing-projects",
    "/resource-manager/docs/limits",
    "/resource-manager/docs/listing-all-resources",
    "/resource-manager/docs/manage-google-cloud-resources",
    "/resource-manager/docs/managing-notification-contacts",
    "/resource-manager/docs/reference/essentialcontacts/rest",
    "/resource-manager/docs/release-notes",
    "/resource-manager/docs/tags/tags-creating-and-managing",
    "/service-usage/docs/enable-disable",
    "/service-usage/docs/list-services",
    "/service-usage/docs/overview",
    "/service-usage/docs/quotas",
    "/service-usage/docs/reference/rest",
    "/service-usage/docs/release-notes",
    "/service-usage/docs/set-up-development-environment",
    "/sql/docs/release-notes",
    "/storage/docs/creating-buckets",
    "/storage/docs/discover-object-storage-console",
    "/storage/docs/json_api",
    "/storage/docs/reference/libraries",
    "/storage/docs/release-notes",
    "/storage/docs/troubleshooting",
    "/storage/docs/uploading-objects",
    "/storage/docs/xml-api/overview",
]

# Networking sub-pages that require explicit seeding because the auto-seed
# (/<product>/docs and /<product>/docs/tpc-differences) does not cover
# sub-products under network-connectivity or important VPC sub-pages.
NETWORKING_PRODUCT_PAGES = [
    "/network-connectivity/docs/interconnect",
    "/network-connectivity/docs/interconnect/tpc-differences",
    "/network-connectivity/docs/network-connectivity-center",
    "/network-connectivity/docs/network-connectivity-center/tpc-differences",
    "/network-connectivity/docs/router",
    "/network-connectivity/docs/router/tpc-differences",
    "/network-connectivity/docs/vpn",
    "/network-connectivity/docs/vpn/concepts/tpc-differences",
    "/vpc/docs/create-modify-vpc-networks",
    "/vpc/docs/flow-logs",
    "/vpc/docs/shared-vpc",
    "/vpc/docs/vpc-peering",
]

# Sub-pages for products only in the S3NS region
S3NS_EXTRA_PRODUCT_PAGES = [
    "/code/docs/intellij",
    "/code/docs/vscode",
    "/organization-policy/overview",
    "/organization-policy/tpc-differences",
]


def get_product_pages(region: str) -> list[str]:
    """Return the product sub-pages list for a given region."""
    pages = COMMON_PRODUCT_PAGES + NETWORKING_PRODUCT_PAGES
    if region == "s3ns":
        pages = pages + S3NS_EXTRA_PRODUCT_PAGES
    return sorted(set(pages))


def get_explicitly_seeded_products() -> set[str]:
    """Return products that already have curated sub-page rules (core + networking + S3NS extra)."""
    seeded: set[str] = set(NETWORKING_PRODUCTS + S3NS_EXTRA_PRODUCTS + ["organization-policy"])
    for page in COMMON_PRODUCT_PAGES:
        parts = page.lstrip("/").split("/")
        if len(parts) >= 3 and parts[1] == "docs":
            seeded.add(parts[0])
    return seeded


# -- Link & product discovery helpers ------------------------------------------

# Matches internal documentation hrefs inside <article> or page HTML
INTERNAL_HREF_RE = re.compile(r'href="(/[a-z0-9][a-z0-9/_-]*)"')

# Hub pages from which we do NOT auto-discover new products:
# - /docs/product-list contains ~140 links to public GCP products that 404
# - /docs/sdk-languages-frameworks-tools links to language portals (/python/docs, /go/docs, etc.)
PRODUCT_DISCOVERY_EXCLUDED_HUBS = {
    "/docs",
    "/release-notes",
    "/docs/product-list",
    "/docs/sdk-languages-frameworks-tools",
}

# Non-service DevSite portals that should never be treated as sovereign cloud products
IGNORED_PRODUCT_SLUGS = {
    "apis", "appengine", "cpp", "dotnet", "go", "java",
    "nodejs", "php", "python", "ruby", "support", "gemini/enterprise",
}

# Known generic fallback redirect destinations when a product or tpc-differences
# page does not exist in the sovereign cloud documentation.
FALLBACK_REDIRECT_PATHS = {
    "/docs/tpc-differences",
    "/docs/overview/tpc-key-differences",
}


def extract_links(html_fragment: str) -> list[str]:
    """Extract all internal documentation links from an HTML fragment."""
    links: set[str] = set()
    for m in INTERNAL_HREF_RE.finditer(html_fragment):
        path = m.group(1).rstrip("/")
        if not path or path == "/docs":
            continue
        # Skip static assets or non-doc paths
        if any(path.endswith(ext) for ext in (".png", ".svg", ".jpg", ".css", ".js", ".json", ".xml")):
            continue
        links.add(path)
    return sorted(links)


def infer_product_from_link(link: str) -> str | None:
    """Infer a product identifier from a documentation link, if applicable.

    Examples:
      /bigtable/docs -> "bigtable"
      /bigtable/docs/tpc-differences -> "bigtable"
      /assured-workloads/access-transparency/docs -> "assured-workloads/access-transparency"
      /gemini-enterprise-agent-platform -> "gemini-enterprise-agent-platform"
      /organization-policy/overview -> "organization-policy"
    """
    if link.startswith("/docs/") or link in ("/docs", "/products", "/release-notes"):
        return None

    parts = link.lstrip("/").split("/")
    prod = None
    if len(parts) >= 2 and parts[1] == "docs":
        prod = parts[0]
    elif len(parts) >= 3 and parts[2] == "docs":
        prod = f"{parts[0]}/{parts[1]}"
    elif parts[0] in NON_DOCS_PRODUCTS:
        prod = parts[0]
    elif (
        len(parts) == 2
        and parts[1] in ("tpc-differences", "overview")
        and parts[0] not in ("docs", "products", "release-notes")
    ):
        prod = parts[0]
        if prod not in NON_DOCS_PRODUCTS and prod not in IGNORED_PRODUCT_SLUGS:
            NON_DOCS_PRODUCTS.append(prod)

    if prod and prod in IGNORED_PRODUCT_SLUGS:
        return None
    return prod


def product_seed_paths(product: str) -> list[str]:
    """Return the standard landing and tpc-differences seed paths for a product."""
    if product in NON_DOCS_PRODUCTS:
        paths = [
            f"/{product}",
            f"/{product}/overview",
            f"/{product}/tpc-differences",
        ]
        return paths
    return [
        f"/{product}/docs",
        f"/{product}/docs/tpc-differences",
        f"/{product}/docs/release-notes",
    ]


def is_product_landing_or_diff(path: str, products: set[str]) -> str | None:
    """If path is a product landing or tpc-differences page, return its product name."""
    for prod in products:
        if prod in NON_DOCS_PRODUCTS:
            if path in (f"/{prod}", f"/{prod}/overview", f"/{prod}/tpc-differences"):
                return prod
        else:
            if path in (f"/{prod}/docs", f"/{prod}/docs/tpc-differences"):
                return prod
    return None


def is_allowed_product_subpage(link: str, product: str) -> bool:
    """Check whether a 1st-level link inside a product's landing <article> should be crawled."""
    if product in NON_DOCS_PRODUCTS:
        prefix = f"/{product}/"
    else:
        prefix = f"/{product}/docs/"

    if not link.startswith(prefix):
        return False

    subpath = link[len(prefix):]
    if not subpath:
        return False

    segments = subpath.split("/")
    # Avoid recursing into blocked deep trees (except reference/rest, reference/libraries, etc.)
    if segments[0] in DEEP_CRAWL_BLOCKLIST:
        return False
    # Limit depth of auto-discovered sub-pages to keep crawl focused and fast
    if len(segments) > 4:
        return False
    return True


# -- Content extraction --------------------------------------------------------

def extract_last_updated(page_html: str) -> str:
    """Extract the 'last updated' date from DevSite pages."""
    for pattern in [
        r'Updated\s+([\d]{4}-[\d]{2}-[\d]{2})',
        r'Last updated\s+([\d]{4}-[\d]{2}-[\d]{2})',
        r'Updated\s+(\w+ \d{1,2},\s*\d{4})',
        r'Last updated\s+(\w+ \d{1,2},\s*\d{4})',
        r'date"[^>]*>\s*([\d]{4}-[\d]{2}-[\d]{2})',
        r'date"[^>]*>\s*(\w+ \d{1,2},\s*\d{4})',
        r'UTC\.\s*([\d]{4}-[\d]{2}-[\d]{2})',
    ]:
        m = re.search(pattern, page_html, re.IGNORECASE)
        if m:
            return m.group(1).strip()
    return ""


def extract_title(page_html: str) -> str:
    """Extract the page title."""
    m = re.search(r"<title>([^<]+)</title>", page_html)
    if m:
        title = html.unescape(m.group(1))
        title = title.split("|")[0].strip()
        title = title.replace("&nbsp;", " ").replace("\xa0", " ").strip()
        return title
    return ""


def extract_article_content(page_html: str) -> str:
    """Extract the main article content from the rendered page."""
    for pattern in [
        r'<article[^>]*class="[^"]*devsite-article[^"]*"[^>]*>(.*?)</article>',
        r"<article[^>]*>(.*?)</article>",
        r'<div[^>]*class="[^"]*devsite-article-body[^"]*"[^>]*>(.*?)</div>\s*(?:</div>)',
    ]:
        m = re.search(pattern, page_html, re.DOTALL)
        if m:
            return m.group(1)
    body = re.search(r"<body[^>]*>(.*?)</body>", page_html, re.DOTALL)
    return body.group(1) if body else page_html


def is_fallback_redirect(requested_path: str, final_url: str, page_html: str) -> tuple[bool, str]:
    """Detect whether a fetched page redirected to the generic fallback differences page.

    Returns (is_fallback_redirect, final_path).
    Note: Legitimate content redirects (e.g. /kms/docs/creating-keys -> /kms/docs/create-key
    or /docs/tpc-differences -> /docs/overview/tpc-key-differences) are NOT treated as
    bogus fallback redirects.
    """
    req_norm = requested_path.rstrip("/") or "/"
    parsed = urllib.parse.urlparse(final_url)
    final_path = parsed.path.rstrip("/") or "/"

    if req_norm not in FALLBACK_REDIRECT_PATHS:
        if parsed.fragment == "redirect":
            return True, final_path
        if final_path in FALLBACK_REDIRECT_PATHS:
            return True, final_path
        title = extract_title(page_html)
        if title.startswith("Key differences between "):
            return True, "/docs/tpc-differences"

    return False, final_path


_VOID_HTML_TAGS = frozenset({
    "area", "base", "br", "col", "embed", "hr", "img",
    "input", "link", "meta", "param", "source", "track", "wbr",
})
_SKIP_HTML_TAGS = frozenset({
    "script", "style", "noscript", "nav", "header", "footer", "aside", "svg",
    "button", "devsite-language-selector", "devsite-toc", "devsite-feedback",
    "devsite-page-rating", "devsite-thumbs-rating", "devsite-book-nav",
    "devsite-snackbar", "devsite-hat",
})
_SKIP_HTML_CLASSES = frozenset({
    "devsite-nav", "devsite-breadcrumb", "devsite-breadcrumb-list",
    "devsite-toc", "devsite-doc-set-nav-row", "devsite-page-rating",
    "devsite-content-footer", "devsite-article-meta", "devsite-content-data",
    "devsite-floating-action-buttons", "devsite-banner", "nocontent",
    "feedback-widget", "copy-button", "doc-page-nav",
})
_HEADING_TAGS = frozenset({"h1", "h2", "h3", "h4", "h5", "h6"})
_LICENSE_MARKERS = (
    "except as otherwise noted, the content of this page is licensed",
    "java is a registered trademark of oracle",
)


class _DevSiteMarkdownConverter(HTMLParser):
    """Stdlib DOM-aware HTML-to-Markdown converter tailored for DevSite docs."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._out: list[str] = []
        self._skip_depth = 0
        self._in_pre = False
        self._pre_buf: list[str] = []
        self._in_code = False
        self._code_buf: list[str] = []
        self._heading_level = 0
        self._heading_buf: list[str] = []
        self._link_href: str | None = None
        self._link_buf: list[str] = []
        self._in_strong = False
        self._in_em = False
        self._in_blockquote = False
        self._list_depth = 0
        self._li_depth = 0
        self._in_table = False
        self._table_rows: list[tuple[bool, list[str]]] = []
        self._row_cells: list[str] = []
        self._row_is_header = False
        self._in_cell = False
        self._cell_buf: list[str] = []

    def _emit(self, text: str) -> None:
        if self._in_pre:
            self._pre_buf.append(text)
        elif self._in_code:
            self._code_buf.append(text)
        elif self._link_href is not None:
            self._link_buf.append(text)
        elif self._heading_level:
            self._heading_buf.append(text)
        elif self._in_cell:
            self._cell_buf.append(text)
        else:
            self._out.append(text)

    def _close_inline_emphasis(self) -> None:
        if self._in_strong:
            self._in_strong = False
            self._emit("**")
        if self._in_em:
            self._in_em = False
            self._emit("*")

    def _flush_table(self) -> None:
        if not self._table_rows:
            return
        max_cols = max((len(cells) for _, cells in self._table_rows), default=0)
        if max_cols == 0:
            self._table_rows.clear()
            return
        lines: list[str] = []
        first_is_header, first_cells = self._table_rows[0]
        if first_is_header:
            padded = first_cells + [""] * (max_cols - len(first_cells))
            lines.append("| " + " | ".join(padded) + " |")
            lines.append("| " + " | ".join(["---"] * max_cols) + " |")
            body_rows = self._table_rows[1:]
        else:
            # Headless 2-col tables (DevSite tpc-differences) need an empty GFM header row.
            lines.append("| " + " | ".join([""] * max_cols) + " |")
            lines.append("| " + " | ".join(["---"] * max_cols) + " |")
            body_rows = self._table_rows
        for _, cells in body_rows:
            padded = cells + [""] * (max_cols - len(cells))
            lines.append("| " + " | ".join(padded) + " |")
        self._out.append("\n\n" + "\n".join(lines) + "\n\n")
        self._table_rows.clear()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        classes = set(attr_map.get("class", "").split())

        if self._skip_depth > 0:
            if tag not in _VOID_HTML_TAGS:
                self._skip_depth += 1
            return
        if tag in _SKIP_HTML_TAGS or (classes & _SKIP_HTML_CLASSES):
            if tag not in _VOID_HTML_TAGS:
                self._skip_depth = 1
            return

        if tag == "pre":
            self._in_pre = True
            self._pre_buf = []
        elif self._in_pre:
            return
        elif tag == "code":
            self._in_code = True
            self._code_buf = []
        elif tag in _HEADING_TAGS:
            self._heading_level = int(tag[1])
            self._heading_buf = []
        elif tag == "a":
            self._link_href = attr_map.get("href", "").strip()
            self._link_buf = []
        elif tag in ("strong", "b"):
            if not self._in_strong:
                self._in_strong = True
                self._emit("**")
        elif tag in ("em", "i"):
            if not self._in_em:
                self._in_em = True
                self._emit("*")
        elif tag == "br":
            self._emit(" " if (self._in_cell or self._li_depth > 0) else "\n")
        elif tag == "p":
            self._emit(" " if (self._in_cell or self._li_depth > 0) else "\n\n")
        elif tag == "blockquote":
            self._in_blockquote = True
            self._emit("\n\n> ")
        elif tag in ("ul", "ol"):
            self._list_depth += 1
            if not self._in_cell:
                self._emit("\n")
        elif tag == "li":
            self._li_depth += 1
            if self._in_cell:
                self._emit(" - ")
            else:
                indent = "  " * max(0, self._list_depth - 1)
                self._emit(f"\n{indent}- ")
        elif tag == "table":
            self._in_table = True
            self._table_rows = []
        elif tag == "tr" and self._in_table:
            self._row_cells = []
            self._row_is_header = False
        elif tag in ("td", "th") and self._in_table:
            self._in_cell = True
            self._cell_buf = []
            if tag == "th":
                self._row_is_header = True

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if self._skip_depth > 0:
            if tag not in _VOID_HTML_TAGS:
                self._skip_depth -= 1
            return

        if tag == "pre" and self._in_pre:
            self._in_pre = False
            code_text = "".join(self._pre_buf).strip("\n")
            self._pre_buf = []
            if self._in_cell:
                self._emit(" `" + " ".join(code_text.split()) + "` ")
            else:
                self._emit(f"\n\n```\n{code_text}\n```\n\n")
        elif self._in_pre:
            return
        elif tag == "code" and self._in_code:
            self._in_code = False
            code_text = " ".join("".join(self._code_buf).split())
            self._code_buf = []
            if code_text:
                self._emit(f"`{code_text}`")
        elif tag in _HEADING_TAGS and self._heading_level:
            # Handle mismatched DevSite heading tags like <h3>Related products</h2>.
            level = self._heading_level
            self._heading_level = 0
            text = " ".join("".join(self._heading_buf).split())
            self._heading_buf = []
            if text:
                if self._in_cell:
                    self._emit(f" **{text}** ")
                else:
                    self._emit(f"\n\n{'#' * level} {text}\n\n")
        elif tag == "a" and self._link_href is not None:
            href = self._link_href
            self._link_href = None
            label = " ".join("".join(self._link_buf).split())
            self._link_buf = []
            if label and href:
                self._emit(f"[{label}]({href})")
            elif label:
                self._emit(label)
        elif tag in ("strong", "b"):
            if self._in_strong:
                self._in_strong = False
                self._emit("**")
        elif tag in ("em", "i"):
            if self._in_em:
                self._in_em = False
                self._emit("*")
        elif tag == "p":
            self._close_inline_emphasis()
            self._emit(" " if (self._in_cell or self._li_depth > 0) else "\n\n")
        elif tag == "blockquote" and self._in_blockquote:
            self._in_blockquote = False
            self._emit("\n\n")
        elif tag in ("ul", "ol"):
            self._list_depth = max(0, self._list_depth - 1)
            if not self._in_cell:
                self._emit("\n")
        elif tag == "li":
            self._close_inline_emphasis()
            self._li_depth = max(0, self._li_depth - 1)
            if not self._in_cell:
                self._emit("\n")
        elif tag in ("td", "th") and self._in_cell:
            self._close_inline_emphasis()
            self._in_cell = False
            cell_text = " ".join("".join(self._cell_buf).replace("\xa0", " ").split())
            cell_text = cell_text.replace("|", "\\|")
            self._cell_buf = []
            self._row_cells.append(cell_text)
        elif tag == "tr" and self._in_table:
            if any(c.strip() for c in self._row_cells):
                self._table_rows.append((self._row_is_header, self._row_cells))
            self._row_cells = []
        elif tag == "table" and self._in_table:
            self._in_table = False
            self._flush_table()

    def handle_data(self, data: str) -> None:
        if self._skip_depth > 0:
            return
        if self._in_pre:
            self._pre_buf.append(data)
            return
        if self._li_depth > 0 and not self._in_cell:
            data = re.sub(r"[\r\n]+", " ", data)
        self._emit(data)

    def get_markdown(self) -> str:
        if self._table_rows:
            self._flush_table()
        return "".join(self._out)


def html_to_markdown(content: str) -> str:
    """Convert DevSite HTML content to clean, compact GFM markdown (stdlib DOM parser)."""
    converter = _DevSiteMarkdownConverter()
    converter.feed(content)
    converter.close()
    text = converter.get_markdown()
    text = html.unescape(text)
    # Escaped markers (&lt;!--) only become real after unescaping: strip them again.
    text = re.sub(r"<!--|--!?>", "", text)
    text = text.replace("\xa0", " ")

    cleaned_lines: list[str] = []
    in_fence = False
    for raw_line in text.splitlines():
        if raw_line.strip().startswith("```"):
            in_fence = not in_fence
            cleaned_lines.append(raw_line.strip())
            continue
        if in_fence:
            cleaned_lines.append(raw_line.rstrip())
            continue
        stripped_low = raw_line.strip().lower()
        if any(marker in stripped_low for marker in _LICENSE_MARKERS):
            continue
        # Preserve indentation on nested list items, collapse internal runs of spaces.
        lead_match = re.match(r"^( *- )", raw_line)
        if lead_match:
            prefix = lead_match.group(1)
            body = re.sub(r"[ \t]+", " ", raw_line[len(prefix):]).strip()
            if body:
                cleaned_lines.append(prefix + body)
        else:
            line = re.sub(r"[ \t]+", " ", raw_line).strip()
            cleaned_lines.append(line)

    result = "\n".join(cleaned_lines)
    result = re.sub(r"\n{3,}", "\n\n", result)
    return result.strip()


def content_sha256(markdown: str) -> str:
    """Return a stable SHA-256 digest of the normalized markdown body (excluding headers)."""
    return hashlib.sha256(markdown.strip().encode("utf-8")).hexdigest()


def _strip_duplicate_h1(markdown: str, title: str) -> str:
    """Drop a leading '# <title>' line when crawl_and_scrape already prepends it."""
    if not title or not markdown.startswith("# "):
        return markdown
    first_line, _, rest = markdown.partition("\n")
    h1_norm = " ".join(first_line[2:].split()).lower()
    title_norm = " ".join(title.split()).lower()
    if h1_norm == title_norm:
        return rest.lstrip("\n")
    return markdown


def path_to_filename(path: str) -> str:
    """Convert a URL path to a safe filename."""
    if path.startswith("/docs"):
        name = path.replace("/docs/", "").replace("/docs", "index")
    else:
        name = path.lstrip("/").replace("/docs/", "_").replace("/docs", "")
    if not name:
        name = "index"
    name = name.replace("/", "_")
    return name + ".md"


DOCS_HUB_COLLISION_PREFIX = "docs_"


def assign_filenames(paths) -> dict[str, str]:
    """Map each page path to a filename that no other path in this run shares.

    path_to_filename maps both /docs/<x> (a hub page) and /<x>/docs (a product
    page) to <x>.md. When two paths claim one name, the product page keeps it,
    since its filename feeds product detection in sync-skill.py, and the /docs
    hub page takes the "docs_" prefix. All other names are unchanged, so files
    referenced by name elsewhere keep their names.

    Raises ValueError when a name is still shared, rather than letting one page
    silently overwrite another.
    """
    claims: dict[str, list[str]] = {}
    for path in sorted(paths):
        claims.setdefault(path_to_filename(path), []).append(path)

    assigned: dict[str, str] = {}
    for name, claimants in claims.items():
        for path in claimants:
            if len(claimants) > 1 and path.startswith("/docs"):
                assigned[path] = DOCS_HUB_COLLISION_PREFIX + name
            else:
                assigned[path] = name

    owners: dict[str, list[str]] = {}
    for path, name in assigned.items():
        owners.setdefault(name, []).append(path)
    clashes = {name: ps for name, ps in owners.items() if len(ps) > 1}
    if clashes:
        raise ValueError(f"Pages would overwrite each other: {clashes}")
    return assigned


def read_manifest_paths(manifest_path: Path) -> set[str]:
    """Return the page paths of a saved manifest, or an empty set if it is unreadable."""
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return set()
    return set(data) if isinstance(data, dict) else set()


# -- Fetchers (HTTP SSR + Optional Playwright) ---------------------------------

class SameHostHttpsRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Follow a redirect only to https on the same host as the original request.

    The default handler follows redirects to any host and scheme, and forwards
    custom headers such as X-DevSite-Proxy to the new host. A refused redirect
    raises HTTPError, which callers treat as a failed fetch.
    """

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        newurl = urllib.parse.urljoin(req.full_url, newurl)
        old = urllib.parse.urlsplit(req.full_url)
        new = urllib.parse.urlsplit(newurl)
        if new.scheme != "https" or new.hostname != old.hostname:
            raise urllib.error.HTTPError(
                newurl, code,
                f"refused redirect from {old.hostname} to {new.scheme}://{new.hostname}",
                headers, fp,
            )
        return super().redirect_request(req, fp, code, msg, headers, newurl)


SITEMAP_NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
SITEMAP_TPC_MARKERS = ("/tpc-differences", "/tpc-key-differences")


def _decode_response_bytes(raw_bytes: bytes, resp) -> str:
    """Decode HTTP body bytes, transparently gunzipping when Content-Encoding is gzip."""
    headers = getattr(resp, "headers", None)
    encoding = ""
    if headers is not None and hasattr(headers, "get"):
        val = headers.get("Content-Encoding")
        if isinstance(val, str):
            encoding = val.lower()
    if "gzip" in encoding or raw_bytes[:2] == b"\x1f\x8b":
        try:
            raw_bytes = gzip.decompress(raw_bytes)
        except OSError:
            pass
    return raw_bytes.decode("utf-8", errors="replace")


def fetch_http(base_url: str, path: str, extra_headers: dict[str, str]) -> dict | None:
    """Fetch a DevSite page via standard HTTP (SSR).

    Returns {"html", "final_url"} on success, {"redirect_to"} for a fallback
    redirect, {"gone": status} for a 404/410, and None when the fetch failed
    (403, 5xx, timeout). Callers must not treat None as proof of removal.
    """
    url = base_url + path
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; GCD-Docs-Scraper/3.0)",
        "Accept": "text/html,application/xhtml+xml,application/xml",
        "Accept-Encoding": "gzip",
        **extra_headers,
    }
    for attempt in range(MAX_RETRIES):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT_SECONDS) as resp:
                if resp.status in GONE_HTTP_STATUSES:
                    return {"gone": resp.status}
                final_url = resp.geturl()
                raw_bytes = resp.read()
                page_html = _decode_response_bytes(raw_bytes, resp)
                if not path.endswith(".xml"):
                    redirected, final_path = is_fallback_redirect(path, final_url, page_html)
                    if redirected:
                        return {"redirect_to": final_path}
                return {"html": page_html, "final_url": final_url}
        except urllib.error.HTTPError as e:
            if e.code in GONE_HTTP_STATUSES:
                return {"gone": e.code}
            if e.code in NO_RETRY_HTTP_STATUSES:
                print(f"  [HTTP {e.code}] {path} - not retried", file=sys.stderr)
                return None
            wait = 2 ** (attempt + 1)
            print(f"  [HTTP {e.code}] {path} - retry {attempt + 1}", file=sys.stderr)
            time.sleep(wait)
        except Exception as e:
            wait = 2 ** (attempt + 1)
            print(f"  [Error] {path}: {e} - retry {attempt + 1}", file=sys.stderr)
            time.sleep(wait)

    print(f"  [FAILED] {path}", file=sys.stderr)
    return None


def parse_sitemap_xml(xml_text: str) -> tuple[str, list[str]]:
    """Parse a sitemapindex or urlset XML document into (kind, list_of_loc_urls)."""
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return "", []
    kind = root.tag.rsplit("}", 1)[-1]
    if kind == "sitemapindex":
        locs = [
            loc.text.strip()
            for loc in root.findall(".//sm:sitemap/sm:loc", SITEMAP_NS)
            if loc.text and loc.text.strip()
        ]
        return kind, locs
    if kind == "urlset":
        locs = [
            loc.text.strip()
            for loc in root.findall(".//sm:url/sm:loc", SITEMAP_NS)
            if loc.text and loc.text.strip()
        ]
        return kind, locs
    return "", []


def filter_sitemap_paths(urls: list[str], base_url: str) -> tuple[list[str], list[str]]:
    """Keep same-host tpc-differences pages and top-level product /<slug>/docs landings."""
    base_host = urllib.parse.urlsplit(base_url).hostname
    paths: set[str] = set()
    products: set[str] = set()
    for url in urls:
        parsed = urllib.parse.urlsplit(url)
        if parsed.scheme != "https" or parsed.hostname != base_host:
            continue
        path = parsed.path.rstrip("/")
        if not path or not path.startswith("/"):
            continue
        is_tpc = any(path.endswith(marker) for marker in SITEMAP_TPC_MARKERS)
        parts = path.lstrip("/").split("/")
        is_top_landing = (
            len(parts) == 2
            and parts[1] == "docs"
            and parts[0] not in IGNORED_PRODUCT_SLUGS
            and parts[0] not in ("docs", "products", "release-notes")
        )
        if is_tpc or is_top_landing:
            paths.add(path)
            prod = infer_product_from_link(path)
            if prod:
                products.add(prod)
    return sorted(paths), sorted(products)


def discover_sitemap_paths(
    base_url: str,
    extra_headers: dict[str, str],
    workers: int = DEFAULT_WORKERS,
) -> tuple[list[str], list[str]]:
    """Discover tpc-differences and top-level product landing paths via /sitemap.xml.

    Fetches through ``fetch_http`` so same-host HTTPS enforcement, retries, gzip,
    and unit-test mocks apply automatically. Returns ([], []) if sitemap.xml is absent.
    """
    root_res = fetch_http(base_url, "/sitemap.xml", extra_headers)
    if not root_res or "html" not in root_res:
        return [], []
    kind, locs = parse_sitemap_xml(root_res["html"])
    if kind == "urlset":
        return filter_sitemap_paths(locs, base_url)
    if kind != "sitemapindex":
        return [], []

    base_host = urllib.parse.urlsplit(base_url).hostname
    sub_paths: list[str] = []
    for loc in locs:
        parsed = urllib.parse.urlsplit(loc)
        if parsed.scheme == "https" and parsed.hostname == base_host and parsed.path.startswith("/"):
            sub_paths.append(parsed.path)

    all_urls: list[str] = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = [executor.submit(fetch_http, base_url, sp, extra_headers) for sp in sub_paths]
        for future in as_completed(futures):
            res = future.result()
            if not res or "html" not in res:
                continue
            sub_kind, sub_locs = parse_sitemap_xml(res["html"])
            if sub_kind == "urlset":
                all_urls.extend(sub_locs)

    return filter_sitemap_paths(all_urls, base_url)


def discover_links_from_page(
    path: str,
    page_html: str,
    products: set[str],
    explicitly_seeded_products: set[str],
) -> tuple[list[str], list[str]]:
    """Return (new_paths_to_visit, newly_discovered_products) from a fetched page."""
    new_paths: list[str] = []
    new_products: list[str] = []

    article_html = extract_article_content(page_html)

    # 1. Cross-cutting /docs/* pages: scan full page HTML for /docs/... links
    # so sidebar navigation (<devsite-book-nav>) under /docs/terraform,
    # /docs/quotas, /docs/discovery, /docs/overview, etc. is fully discovered.
    if path == "/docs" or path.startswith("/docs/"):
        for link in extract_links(page_html):
            if link.startswith("/docs/"):
                new_paths.append(link)
            elif "tpc-differences" in link:
                new_paths.append(link)

    # 1b. Release notes (/release-notes): scan <article> for any tpc-differences
    # links or newly announced product documentation hubs.
    if path == "/release-notes" or path.endswith("/release-notes"):
        for link in extract_links(article_html):
            if "tpc-differences" in link:
                new_paths.append(link)
                prod = infer_product_from_link(link)
                if prod:
                    if prod not in products:
                        products.add(prod)
                        new_products.append(prod)
                    for seed in product_seed_paths(prod):
                        new_paths.append(seed)

    # 2. Product discovery hubs (/products and /docs/* category pages):
    # scan <article> for product links and tpc-differences links.
    is_product_hub = (
        path == "/products"
        or (path.startswith("/docs/") and path not in PRODUCT_DISCOVERY_EXCLUDED_HUBS)
    )
    if is_product_hub:
        for link in extract_links(article_html):
            if "tpc-differences" in link:
                new_paths.append(link)

            prod = infer_product_from_link(link)
            if prod:
                if prod not in products:
                    products.add(prod)
                    new_products.append(prod)
                for seed in product_seed_paths(prod):
                    new_paths.append(seed)
                if path == "/products" or link.endswith("/docs") or "tpc-differences" in link:
                    new_paths.append(link)
        return new_paths, new_products

    # 3. Product landing page or tpc-differences page (including newly probed products)
    inferred_self = infer_product_from_link(path)
    if inferred_self and inferred_self not in products:
        products.add(inferred_self)
        new_products.append(inferred_self)
        for seed in product_seed_paths(inferred_self):
            new_paths.append(seed)

    matched_prod = is_product_landing_or_diff(path, products)
    if matched_prod:
        for link in extract_links(article_html):
            if "tpc-differences" in link:
                new_paths.append(link)
            elif link.startswith("/docs/"):
                new_paths.append(link)
            elif matched_prod not in explicitly_seeded_products:
                # Automatically crawl 1st-level <article> guides for any product
                # that does not have a static list in COMMON_PRODUCT_PAGES
                if is_allowed_product_subpage(link, matched_prod):
                    new_paths.append(link)
    elif path not in PRODUCT_DISCOVERY_EXCLUDED_HUBS:
        # Sub-product pages (e.g. /network-connectivity/docs/network-connectivity-center)
        # still link to their own tpc-differences pages inside <article>.
        for link in extract_links(article_html):
            if "tpc-differences" in link:
                new_paths.append(link)

    return new_paths, new_products


# Mapping from PREMI3NS service names (including upcoming roadmap services)
# to documentation product slugs so they are automatically probed during crawl.
PREMI3NS_NAME_TO_PRODUCT_SLUG = {
    "gemini platform": "gemini-enterprise-agent-platform",
    "model garden": "gemini-enterprise-agent-platform",
    "model registry": "gemini-enterprise-agent-platform",
    "online inference": "gemini-enterprise-agent-platform",
    "managed service for apache airflow": "composer",
    "managed service for apache spark": "managed-spark",
    "cloud quota": "quotas",
    "storage transfer service": "storage-transfer",
    "cloud key management service": "kms",
    "google kubernetes engine autopilot": "kubernetes-engine",
    "virtual private cloud": "vpc",
    "identity and access management": "iam",
    "cloud spanner": "spanner",
    "cloud build": "build",
    "cloud asset inventory": "asset-inventory",
    "network connectivity center": "network-connectivity",
}


def discover_products_from_secnumcloud(secnum_payload: dict | None) -> tuple[set[str], list[str]]:
    """Extract product slugs and probe paths from the PREMI3NS SecNumCloud catalog."""
    discovered_prods: set[str] = set()
    probe_paths: list[str] = []
    if not secnum_payload:
        return discovered_prods, probe_paths

    known_set = set(get_products("s3ns"))
    for item in secnum_payload.get("services", []):
        name_lower = item.get("name", "").strip().lower()
        status = item.get("status", "")
        url = item.get("url", "")
        candidates: list[str] = []

        mapped = PREMI3NS_NAME_TO_PRODUCT_SLUG.get(name_lower)
        if mapped:
            candidates.append(mapped)

        if url:
            parsed = urllib.parse.urlparse(url)
            clean_path = parsed.path.rstrip("/")
            if parsed.netloc in ("documentation.s3ns.fr", "berlin.devsitetest.how", "cloud.google.com", "docs.cloud.google.com"):
                doc_slug = infer_product_from_link(clean_path)
                if doc_slug and doc_slug not in candidates:
                    candidates.append(doc_slug)
                # Also extract slug from marketing URLs like /spanner or /products/alloydb
                parts = [p for p in clean_path.strip("/").split("/") if p]
                if len(parts) == 1 and parts[0] not in ("docs", "products") and re.match(r"^[a-z0-9-]+$", parts[0]):
                    mkt_slug = parts[0].removesuffix("-service").removesuffix("-center")
                    if mkt_slug and mkt_slug not in candidates:
                        candidates.append(mkt_slug)
                elif len(parts) == 2 and parts[0] == "products" and re.match(r"^[a-z0-9-]+$", parts[1]):
                    if parts[1] not in candidates:
                        candidates.append(parts[1])

        # Also derive a normalized slug directly from the service name for zero-maintenance future services
        norm_name = re.sub(r"^(?:google\s+cloud\s+|cloud\s+|google\s+)", "", name_lower)
        norm_name = re.sub(r"\s+service$", "", norm_name).strip()
        norm_slug = re.sub(r"[^a-z0-9]+", "-", norm_name).strip("-")
        if norm_slug and len(norm_slug) >= 3 and norm_slug not in candidates:
            candidates.append(norm_slug)

        for slug in candidates:
            if not slug or slug in ("quotas", "terraform", "networking"):
                continue
            if status != "upcoming" and slug in known_set:
                discovered_prods.add(slug)
            else:
                # Probe landing and tpc-differences (both /docs and non-/docs variants)
                # for upcoming or brand-new PREMI3NS services
                for p in (f"/{slug}/docs", f"/{slug}/docs/tpc-differences", f"/{slug}/tpc-differences"):
                    if p not in probe_paths:
                        probe_paths.append(p)

    return discovered_prods, probe_paths


# -- Main crawl ----------------------------------------------------------------

def load_previous_manifest(output_dir: Path) -> dict:
    """Return the manifest saved by the previous run, or {} if absent or unreadable."""
    manifest_path = output_dir / "_manifest.json"
    if not manifest_path.exists():
        return {}
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"  [Warning] Could not read {manifest_path}: {e}", file=sys.stderr)
        return {}
    return data if isinstance(data, dict) else {}


def carry_over_failed_pages(previous_manifest: dict, failed_paths: set[str], output_dir: Path) -> dict:
    """Return the previous manifest entries of pages whose fetch failed this run.

    A failed fetch (403, 5xx, timeout) does not prove a page was removed, so its
    previous copy is kept. Only a 404/410 or a fallback redirect removes a page.
    Entries whose file is missing or whose filename is not a bare name are skipped.
    """
    carried: dict[str, dict] = {}
    for path in sorted(failed_paths):
        entry = previous_manifest.get(path)
        if not isinstance(entry, dict):
            continue
        filename = entry.get("filename")
        if not isinstance(filename, str) or Path(filename).name != filename:
            continue
        if (output_dir / filename).is_file():
            carried[path] = entry
    return carried


def crawl_and_scrape(
    output_dir: Path,
    region: str,
    use_playwright: bool = False,
    workers: int = DEFAULT_WORKERS,
    force: bool = False,
    use_sitemap: bool = True,
) -> dict:
    """Crawl and scrape all documentation pages for a region."""
    region_config = REGIONS[region]
    base_url = region_config["base_url"]
    extra_headers = region_config["extra_headers"]
    products: set[str] = set(get_products(region))
    explicitly_seeded_products = get_explicitly_seeded_products()
    product_pages = get_product_pages(region)

    output_dir.mkdir(parents=True, exist_ok=True)
    previous_manifest = load_previous_manifest(output_dir)

    # Refresh or load S3NS PREMI3NS SecNumCloud status first so any newly added
    # or newly launched PREMI3NS services seed the documentation crawler.
    secnum_payload = None
    if region == "s3ns":
        secnum_payload = scrape_s3ns_secnumcloud_status(output_dir)
    else:
        s3ns_status_file = output_dir.parent / REGIONS["s3ns"]["default_output_dir"] / "_secnumcloud_status.json"
        if s3ns_status_file.exists():
            try:
                secnum_payload = json.loads(s3ns_status_file.read_text(encoding="utf-8"))
            except Exception:
                secnum_payload = None

    secnum_prods, secnum_probes = discover_products_from_secnumcloud(secnum_payload)
    products.update(secnum_prods)

    sitemap_paths: list[str] = []
    if use_sitemap:
        sitemap_paths, sitemap_prods = discover_sitemap_paths(base_url, extra_headers, workers=workers)
        if sitemap_paths:
            print(f"Sitemap discovery: {len(sitemap_paths)} candidate pages across {len(sitemap_prods)} products")
        products.update(sitemap_prods)

    discovered: set[str] = set()
    to_visit: deque[str] = deque()
    visited: set[str] = set()
    results: dict[str, dict] = {}
    failed_paths: set[str] = set()

    # Seed paths: top-level hubs + product seeds + curated sub-pages + PREMI3NS probes
    # + sitemap discoveries + every previously saved page, so a page is re-checked directly
    # even when the hub that links to it fails this run.
    seeds = ["/docs", "/products", "/release-notes"]
    for product in sorted(products):
        seeds.extend(product_seed_paths(product))
    seeds.extend(product_pages)
    seeds.extend(secnum_probes)
    seeds.extend(sitemap_paths)
    seeds.extend(sorted(previous_manifest))

    for p in seeds:
        p_norm = p.rstrip("/")
        if p_norm and p_norm not in discovered:
            discovered.add(p_norm)
            to_visit.append(p_norm)

    mode_label = "Playwright" if use_playwright else f"HTTP SSR ({workers} workers)"
    print(f"Starting crawl: {region_config['name']} [{mode_label}]")
    print(f"Base URL: {base_url}")
    print(f"Initial products: {len(products)}")
    print(f"Initial seed pages: {len(discovered)}")
    print(f"Output directory: {output_dir}")
    print()

    print("Phase 1: Discovering and fetching pages...")
    page_count = 0

    if use_playwright:
        from playwright.sync_api import sync_playwright, TimeoutError as PwTimeout

        with sync_playwright() as pw:
            browser = pw.chromium.launch(headless=True)
            context = browser.new_context(
                extra_http_headers=extra_headers,
                user_agent="GCD-Docs-Scraper/3.0 (Playwright)",
            )

            def fetch_pw(path: str) -> dict | None:
                url = base_url + path
                for attempt in range(MAX_RETRIES):
                    page = context.new_page()
                    try:
                        resp = page.goto(url, timeout=PAGE_TIMEOUT,
                                         wait_until="domcontentloaded")
                        if resp and resp.status in GONE_HTTP_STATUSES:
                            page.close()
                            return {"gone": resp.status}
                        try:
                            page.wait_for_selector(
                                "article, .devsite-article-body",
                                timeout=NETWORK_IDLE_TIMEOUT)
                        except PwTimeout:
                            pass
                        page.wait_for_timeout(500)
                        final_url = page.url
                        rendered = page.content()
                        page.close()
                        redirected, final_path = is_fallback_redirect(path, final_url, rendered)
                        if redirected:
                            return {"redirect_to": final_path}
                        return {"html": rendered, "final_url": final_url}
                    except Exception as e:
                        page.close()
                        wait = 2 ** (attempt + 1)
                        print(f"  [Error] {path}: {e}", file=sys.stderr)
                        time.sleep(wait)
                return None

            while to_visit:
                path = to_visit.popleft()
                if path in visited:
                    continue
                visited.add(path)
                result = fetch_pw(path)
                if result is None:
                    failed_paths.add(path)
                    print(f"  FAILED (previous copy kept) {path}")
                    continue
                if "gone" in result:
                    print(f"  SKIP (HTTP {result['gone']}) {path}")
                    continue
                if "redirect_to" in result:
                    target = result["redirect_to"]
                    print(f"  SKIP (redirect -> {target}) {path}")
                    continue

                page_html = result["html"]
                new_links, new_prods = discover_links_from_page(
                    path, page_html, products, explicitly_seeded_products
                )
                for prod in new_prods:
                    print(f"  [NEW PRODUCT DISCOVERED] {prod}")
                added = 0
                for link in new_links:
                    if link not in discovered:
                        discovered.add(link)
                        to_visit.append(link)
                        added += 1

                results[path] = result
                page_count += 1
                print(f"  [{page_count}] FOUND {path} (+{added} new)")
                time.sleep(0.2)

            browser.close()
    else:
        # Fast parallel BFS using ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=workers) as executor:
            while to_visit:
                batch: list[str] = []
                while to_visit and len(batch) < workers * 2:
                    path = to_visit.popleft()
                    if path not in visited:
                        visited.add(path)
                        batch.append(path)

                if not batch:
                    break

                future_to_path = {
                    executor.submit(fetch_http, base_url, path, extra_headers): path
                    for path in batch
                }
                for future in as_completed(future_to_path):
                    path = future_to_path[future]
                    result = future.result()
                    if result is None:
                        failed_paths.add(path)
                        print(f"  FAILED (previous copy kept) {path}")
                        continue
                    if "gone" in result:
                        print(f"  SKIP (HTTP {result['gone']}) {path}")
                        continue
                    if "redirect_to" in result:
                        target = result["redirect_to"]
                        print(f"  SKIP (redirect -> {target}) {path}")
                        continue

                    page_html = result["html"]
                    new_links, new_prods = discover_links_from_page(
                        path, page_html, products, explicitly_seeded_products
                    )
                    for prod in new_prods:
                        print(f"  [NEW PRODUCT DISCOVERED] {prod}")
                    added = 0
                    for link in new_links:
                        if link not in discovered:
                            discovered.add(link)
                            to_visit.append(link)
                            added += 1

                    results[path] = result
                    page_count += 1
                    print(f"  [{page_count}] FOUND {path} (+{added} new)")

    print(f"\nFetched {len(results)} valid pages total (across {len(products)} products)")

    # Anti-wipe safety check: abort before modifying files if page count dropped >20%
    manifest_path = output_dir / "_manifest.json"
    if manifest_path.exists() and not force:
        try:
            prev_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            prev_count = len(prev_manifest)
        except Exception:
            prev_count = 0
        if prev_count > 50 and len(results) < int(prev_count * 0.8):
            print(
                f"\nERROR: Fetched page count ({len(results)}) dropped by >20% compared to "
                f"previous manifest ({prev_count} pages). Aborting save and cleanup to prevent "
                f"data loss from a transient documentation outage. Pass --force to override.",
                file=sys.stderr,
            )
            sys.exit(1)

    # Phase 2: Process and save
    print("\nPhase 2: Processing and saving pages...")
    manifest = {}
    valid_filenames: set[str] = set()
    # Pages from the previous run take part in name assignment too, so a page's
    # filename does not change between runs just because a page it collides with
    # was missing from this run.
    filenames = assign_filenames(set(results) | read_manifest_paths(manifest_path))

    for path, data in sorted(results.items()):
        page_html = data["html"]
        title = extract_title(page_html)
        last_updated = extract_last_updated(page_html)
        article_html = extract_article_content(page_html)
        markdown = _strip_duplicate_h1(html_to_markdown(article_html), title)

        if not markdown or len(markdown) < 50:
            print(f"  SKIP (too short) {path}")
            continue

        filename = filenames[path]
        filepath = output_dir / filename
        valid_filenames.add(filename)

        header = f"# {title}\n\n" if title else ""
        header += f"Source: {base_url}{path}\n"
        if last_updated:
            header += f"Last updated: {last_updated}\n"
        header += "\n"

        full_content = header + markdown
        filepath.write_text(full_content, encoding="utf-8")

        manifest[path] = {
            "title": title,
            "filename": filename,
            "size": len(full_content),
            "url": f"{base_url}{path}",
            "last_updated": last_updated,
            "sha256": content_sha256(markdown),
        }
        date_tag = f" [{last_updated}]" if last_updated else ""
        print(f"  SAVED {filename} ({len(full_content)} chars){date_tag}")

    # Keep the previous copy of every page whose fetch failed this run
    for path, entry in carry_over_failed_pages(previous_manifest, failed_paths, output_dir).items():
        manifest.setdefault(path, entry)
        valid_filenames.add(entry["filename"])
        print(f"  KEPT {entry['filename']} (fetch failed, previous copy retained)")
    manifest = dict(sorted(manifest.items()))

    # Clean up stale/redirect-duplicate .md files no longer in manifest
    removed_files = 0
    for existing_md in sorted(output_dir.glob("*.md")):
        if existing_md.name not in valid_filenames:
            existing_md.unlink()
            removed_files += 1
            print(f"  REMOVED stale file {existing_md.name}")

    # Save manifest
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Save update tracker
    tracker_path = output_dir / "_last_updated.json"
    tracker = {
        path: info["last_updated"]
        for path, info in manifest.items()
        if info.get("last_updated")
    }
    tracker_path.write_text(
        json.dumps(tracker, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    pages_with_dates = sum(1 for v in manifest.values() if v.get("last_updated"))
    print(f"\nManifest: {manifest_path}")
    print(f"Tracker: {tracker_path}")
    print(f"Total: {len(manifest)} pages ({pages_with_dates} with dates, {removed_files} stale files removed)")

    return manifest


S3NS_PREMI3NS_URL = "https://www.s3ns.io/offres/premi3ns-cloud-de-confiance"


# Badge labels the PREMI3NS page shows on services that are not yet qualified.
NON_QUALIFIED_BADGE_LABELS = ("qualification en cours", "à venir")
NEGATION_RE = re.compile(r"\b(?:non|pas|not)\b")


def _classify_secnumcloud_badge(badge_raw: str) -> tuple[str, str]:
    """Classify one PREMI3NS service card badge into (status, label).

    Qualified services carry no badge on the page; only services in
    qualification or upcoming carry one. An empty badge therefore means
    qualified. A badge that is not recognised, or that negates qualification
    ("Non qualifié"), returns "other" with its raw text, never "qualified".
    """
    badge = badge_raw.strip()
    badge_lower = badge.lower()
    if not badge:
        return "qualified", "Qualifié SecNumCloud 3.2"
    if NEGATION_RE.search(badge_lower):
        return "other", badge
    if "en cours" in badge_lower or "qualification" in badge_lower:
        return "in_progress", "Qualification en cours"
    if "venir" in badge_lower:
        return "upcoming", "À venir"
    if "qualifié" in badge_lower or "secnumcloud" in badge_lower:
        return "qualified", "Qualifié SecNumCloud 3.2"
    return "other", badge


def badge_markup_drifted(services: list[dict], page_html: str) -> bool:
    """Return True when the page shows non-qualified badges but none were parsed.

    Because qualified cards have no badge, a change to the badge markup would
    make every card parse as qualified. Seeing the badge labels in the page
    text while parsing none of them is the signature of that drift.
    """
    if any(s.get("status") in ("in_progress", "upcoming") for s in services):
        return False
    text = html.unescape(re.sub(r"<[^>]+>", " ", page_html)).lower()
    return any(label in text for label in NON_QUALIFIED_BADGE_LABELS)


def scrape_s3ns_secnumcloud_status(output_dir: Path) -> dict | None:
    """Fetch S3NS PREMI3NS product page and extract SecNumCloud 3.2 qualification status per service."""
    output_dir.mkdir(parents=True, exist_ok=True)
    status_path = output_dir / "_secnumcloud_status.json"
    print(f"\nFetching S3NS SecNumCloud qualification status from {S3NS_PREMI3NS_URL}...")

    raw_html = None
    for attempt in range(MAX_RETRIES):
        req = urllib.request.Request(
            S3NS_PREMI3NS_URL,
            headers={
                "User-Agent": (
                    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"
                ),
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                raw_html = resp.read().decode("utf-8", errors="replace")
                break
        except Exception as e:
            wait = 2 ** (attempt + 1)
            print(
                f"  [Warning] Fetch {S3NS_PREMI3NS_URL} attempt {attempt + 1} failed: {e}",
                file=sys.stderr,
            )
            if attempt + 1 < MAX_RETRIES:
                time.sleep(wait)

    if not raw_html:
        print(f"  [Warning] Could not fetch {S3NS_PREMI3NS_URL}; keeping existing status file.", file=sys.stderr)
        if status_path.exists():
            return json.loads(status_path.read_text(encoding="utf-8"))
        return None

    idx = raw_html.find("Liste des services")
    snippet = raw_html[idx:] if idx != -1 else raw_html

    seen_names: set[str] = set()
    services: list[dict] = []

    # Primary parser: card container split
    parts = snippet.split('<div class="relative flex flex-col items-center rounded-[10px]')
    for part in parts[1:]:
        card = part.split("</a></div>")[0]
        h3_m = re.search(r"<h3[^>]*>([^<]+)</h3>", card)
        if not h3_m:
            continue
        name = html.unescape(h3_m.group(1)).strip()
        if not name or name in seen_names:
            continue
        seen_names.add(name)

        badge_m = re.search(r'<div class="absolute right-3 z-10 top-3">(.*?)</div>', card, re.S)
        badge_raw = (
            re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", badge_m.group(1)))).strip()
            if badge_m
            else ""
        )
        status, status_label = _classify_secnumcloud_badge(badge_raw)

        p_m = re.search(r"<p[^>]*>([^<]+)</p>", card)
        desc = html.unescape(p_m.group(1)).strip() if p_m else ""
        href_m = re.search(r'<a[^>]+href="([^"]+)"', card)
        href = html.unescape(href_m.group(1)).strip() if href_m else ""

        services.append(
            {
                "name": name,
                "status": status,
                "status_label": status_label,
                "description": desc,
                "url": href,
            }
        )

    # Structural fallback parser (CSS-class independent) if Tailwind classes changed on s3ns.io
    if not services:
        for a_m in re.finditer(r'<a\s+[^>]*href="([^"]+)"[^>]*>(.*?)</a>', snippet, re.S):
            href = html.unescape(a_m.group(1)).strip()
            inner = a_m.group(2)
            h3_m = re.search(r"<h3[^>]*>([^<]+)</h3>", inner)
            p_m = re.search(r"<p[^>]*>([^<]+)</p>", inner)
            if not h3_m or not p_m:
                continue
            name = html.unescape(h3_m.group(1)).strip()
            if not name or name in seen_names:
                continue
            seen_names.add(name)
            desc = html.unescape(p_m.group(1)).strip()
            # Check preceding 350 chars before <a> for any badge ("Qualification en cours" / "À venir")
            start_pos = max(0, a_m.start() - 350)
            pre_context = re.sub(r"<[^>]+>", " ", snippet[start_pos:a_m.start()])
            pre_context = re.sub(r"\s+", " ", html.unescape(pre_context)).strip()
            badge_raw = ""
            if "qualification en cours" in pre_context.lower():
                badge_raw = "Qualification en cours"
            elif "à venir" in pre_context.lower():
                badge_raw = "À venir"
            status, status_label = _classify_secnumcloud_badge(badge_raw)
            services.append(
                {
                    "name": name,
                    "status": status,
                    "status_label": status_label,
                    "description": desc,
                    "url": href,
                }
            )

    if len(services) < 15:
        print(
            f"  [Warning] Only {len(services)} service cards parsed from PREMI3NS page; "
            f"preserving existing {status_path.name}.",
            file=sys.stderr,
        )
        if status_path.exists():
            return json.loads(status_path.read_text(encoding="utf-8"))
        return None

    if badge_markup_drifted(services, snippet):
        print(
            "  [Warning] PREMI3NS page shows non-qualified badges but none were parsed; "
            f"the badge markup likely changed. Preserving existing {status_path.name}.",
            file=sys.stderr,
        )
        if status_path.exists():
            return json.loads(status_path.read_text(encoding="utf-8"))
        return None

    unknown = sorted({s["status_label"] for s in services if s["status"] == "other"})
    if unknown:
        print(f"  [Warning] Unrecognised PREMI3NS badges kept as 'other': {unknown}", file=sys.stderr)

    counts = {
        "qualified": sum(1 for s in services if s["status"] == "qualified"),
        "in_progress": sum(1 for s in services if s["status"] == "in_progress"),
        "upcoming": sum(1 for s in services if s["status"] == "upcoming"),
    }
    payload = {
        "source_url": S3NS_PREMI3NS_URL,
        "summary": counts,
        "services": services,
    }
    status_path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(
        f"  SAVED {status_path.name} ({len(services)} services: "
        f"{counts['qualified']} qualified SecNumCloud 3.2, "
        f"{counts['in_progress']} qualification in progress, "
        f"{counts['upcoming']} upcoming)"
    )
    return payload


def main():
    parser = argparse.ArgumentParser(description="Scrape sovereign cloud docs")
    parser.add_argument("--region", default="berlin",
                        choices=["berlin", "s3ns", "all"],
                        help="Region to scrape (default: berlin)")
    parser.add_argument("--output-dir", default=None,
                        help="Output directory (default: per-region)")
    parser.add_argument("--use-playwright", action="store_true",
                        help="Use Playwright headless browser instead of fast HTTP SSR fetcher")
    parser.add_argument("--workers", type=int, default=DEFAULT_WORKERS,
                        help=f"Number of parallel HTTP workers (default: {DEFAULT_WORKERS})")
    parser.add_argument("--secnumcloud-only", action="store_true",
                        help="Only fetch and update S3NS SecNumCloud qualification status")
    parser.add_argument("--force", action="store_true",
                        help="Override the >20%% page-drop safety check")
    parser.add_argument("--no-sitemap", action="store_true",
                        help="Skip /sitemap.xml discovery pass")
    args = parser.parse_args()

    urllib.request.install_opener(urllib.request.build_opener(SameHostHttpsRedirectHandler))
    script_dir = Path(__file__).parent.parent

    if args.secnumcloud_only:
        output_dir = script_dir / (args.output_dir or REGIONS["s3ns"]["default_output_dir"])
        scrape_s3ns_secnumcloud_status(output_dir)
        return

    regions_to_scrape = ["s3ns", "berlin"] if args.region == "all" else [args.region]

    for region in regions_to_scrape:
        if args.output_dir and len(regions_to_scrape) == 1:
            output_dir = script_dir / args.output_dir
        else:
            output_dir = script_dir / REGIONS[region]["default_output_dir"]

        manifest = crawl_and_scrape(
            output_dir,
            region,
            use_playwright=args.use_playwright,
            workers=args.workers,
            force=args.force,
            use_sitemap=not args.no_sitemap,
        )

        if not manifest:
            print(f"\nERROR: No pages were scraped for {region}!",
                  file=sys.stderr)
            sys.exit(1)

        print(f"\nDone! Scraped {len(manifest)} pages for {region} to {output_dir}")
        print()


if __name__ == "__main__":
    main()
