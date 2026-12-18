---
name: seo-technical-crawl-index-audit
description: >-
  Use when: Diagnosing sudden drops in indexed pages or organic impressions in Google Search Console. Audits site crawlability, robots.txt directives, XML sitemaps, canonical tags, redirect chains, and Core Web Vitals signals to eliminate indexation waste and ranking blockers. Produces: Prioritized Technical SEO Audit report segmented into Critical (P0), High (P1), and Medium (P2) engineering tickets. | Kích hoạt khi cần: Kiểm tra Technical SEO: Thu thập dữ liệu, Canonical, Sitemap và lập chỉ mục - Kiểm toán khả năng thu thập dữ liệu, chỉ thị robots.txt, XML sitemap, thẻ canonical, chuỗi chuyển hướng và Core Web Vitals nhằm loại bỏ lãng phí ngân sách crawl và rào cản xếp hạng..
---

# Technical SEO Crawlability, Canonical, Sitemap, and Indexation Audit (Kiểm tra Technical SEO: Thu thập dữ liệu, Canonical, Sitemap và lập chỉ mục)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** SEO, Content & Copywriting | **Repository:** `vbc-official/seo-technical-crawl-index-audit`
> **VI Summary:** Kiểm toán khả năng thu thập dữ liệu, chỉ thị robots.txt, XML sitemap, thẻ canonical, chuỗi chuyển hướng và Core Web Vitals nhằm loại bỏ lãng phí ngân sách crawl và rào cản xếp hạng.

## 1. When to Use / Khi nào kích hoạt
- Diagnosing sudden drops in indexed pages or organic impressions in Google Search Console.
- Preparing a site migration, domain change, or major URL restructure before launch.
- Cleaning up crawl budget waste caused by faceted navigation, parameter URLs, or soft 404s.
- Conducting a quarterly technical health baseline for medium-to-large websites.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Only indexable, 200-OK, self-canonicalized, high-value pages belong in XML sitemaps.
- Never block a URL in robots.txt if you need Google to read a noindex tag or canonical directive on that page.
- Fix root-cause template and server issues (chains, loops, duplicate parameters) rather than patching individual URLs.
- Prioritize issues by revenue and crawl impact: indexation blockers first, then canonical/redirect hygiene, then speed polish.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Site Domain & Crawl Export** | Screaming Frog, Sitebulb, or Ahrefs crawl CSV covering status codes, directives, canonicals, and depth. |
| **Search Console Indexation Data** | Page Indexing report breakdown (Indexed, Discovered - currently not indexed, Crawled - currently not indexed, Excluded). |
| **Robots.txt & XML Sitemaps** | Current `robots.txt` contents and URLs of all active XML sitemap index and child files. |
| **Tech Stack & Rendering Mode** | Framework details (SSR, SSG, CSR/SPA, Next.js, WordPress, Shopify) and CDN/reverse-proxy configuration. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
### Step 1: Verify Robots.txt and Sitemap Hygiene
  - Inspect `robots.txt` for accidental Disallow rules blocking CSS, JS, or core money directories.
  - Cross-check XML sitemaps against live crawl data to remove 3xx, 4xx, 5xx, noindex, and non-canonical URLs.

### Step 2: Audit Indexation and Rendering Parity
  - Compare Search Console indexed counts against expected canonical inventory to spot index bloat or missing pages.
  - Verify that primary content, links, and metadata are present in initial server HTML or reliably rendered without timeout.

### Step 3: Resolve Canonical and Duplicate URL Conflicts
  - Identify missing self-referencing canonicals, cross-domain canonicals, and canonicals pointing to redirected or 404 URLs.
  - Standardize trailing slash, HTTP/HTTPS, www/non-www, and uppercase/lowercase URL normalization via 301 redirects.

### Step 4: Eliminate Redirect Chains and Broken Links
  - Collapse multi-hop redirect chains (A -> B -> C) into single-hop 301 redirects (A -> C).
  - Replace internal links pointing to 3xx or 4xx URLs with direct links to the final 200-OK destination.

### Step 5: Check Core Web Vitals and Mobile Usability
  - Review field CrUX / PageSpeed Insights metrics for LCP (<= 2.5s), INP (<= 200ms), and CLS (<= 0.1) across key templates.
  - Log template-level fixes (image sizing, font loading, script deferral) ordered by severity and engineering effort.

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- HTTP Status Rule: Internal links and XML sitemaps must point exclusively to 200-OK canonical URLs.
- Directive Conflict Rule: Never combine `Disallow` in robots.txt with `noindex` meta/header on the same URL.
- CWV Thresholds: LCP <= 2.5s, INP <= 200ms, CLS <= 0.1 at the 75th percentile of mobile field data.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Using `302` temporary redirects for permanent URL moves, delaying canonical signal consolidation.
- [!] Allowing infinite crawl traps from sort/filter query parameters (`?sort=`, `?color=`, `?page=`).
- [!] Leaving staging or preview subdomains indexable without password protection or `X-Robots-Tag: noindex`.

### Verification Checklist
- [ ] Prioritized Technical SEO Audit report segmented into Critical (P0), High (P1), and Medium (P2) engineering tickets.
- [ ] Clean `robots.txt` and XML sitemap specification ready for deployment.
- [ ] Redirect and canonical fix sheet with exact source-to-target URL mappings.
- [ ] Post-fix verification plan covering Search Console re-crawl and log/status re-check.
