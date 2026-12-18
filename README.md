# Technical SEO Crawlability, Canonical, Sitemap, and Indexation Audit (Kiểm tra Technical SEO: Thu thập dữ liệu, Canonical, Sitemap và lập chỉ mục)

> **Category / Danh mục:** SEO, Content & Copywriting | **Repository:** `vbc-official/seo-technical-crawl-index-audit` | **License:** MIT

- **EN:** Audits site crawlability, robots.txt directives, XML sitemaps, canonical tags, redirect chains, and Core Web Vitals signals to eliminate indexation waste and ranking blockers.
- **VI:** **Kiểm tra Technical SEO: Thu thập dữ liệu, Canonical, Sitemap và lập chỉ mục** - Kiểm toán khả năng thu thập dữ liệu, chỉ thị robots.txt, XML sitemap, thẻ canonical, chuỗi chuyển hướng và Core Web Vitals nhằm loại bỏ lãng phí ngân sách crawl và rào cản xếp hạng.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Technical SEO Crawlability, Canonical, Sitemap, and Indexation Audit** (**Kiểm tra Technical SEO: Thu thập dữ liệu, Canonical, Sitemap và lập chỉ mục**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Diagnosing sudden drops in indexed pages or organic impressions in Google Search Console.
- Preparing a site migration, domain change, or major URL restructure before launch.
- Cleaning up crawl budget waste caused by faceted navigation, parameter URLs, or soft 404s.
- Conducting a quarterly technical health baseline for medium-to-large websites.

**Sample Prompts (EN / VI):**
- *"Use `seo-technical-crawl-index-audit` to execute Technical SEO Crawlability, Canonical, Sitemap, and Indexation Audit for my current project."*
- *"Áp dụng skill `seo-technical-crawl-index-audit` (Kiểm tra Technical SEO: Thu thập dữ liệu, Canonical, Sitemap và lập chỉ mục) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Technical SEO Crawlability, Canonical, Sitemap, and Indexation Audit."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Only indexable, 200-OK, self-canonicalized, high-value pages belong in XML sitemaps.
- Never block a URL in robots.txt if you need Google to read a noindex tag or canonical directive on that page.
- Fix root-cause template and server issues (chains, loops, duplicate parameters) rather than patching individual URLs.
- Prioritize issues by revenue and crawl impact: indexation blockers first, then canonical/redirect hygiene, then speed polish.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Site Domain & Crawl Export** | Screaming Frog, Sitebulb, or Ahrefs crawl CSV covering status codes, directives, canonicals, and depth. |
| **Search Console Indexation Data** | Page Indexing report breakdown (Indexed, Discovered - currently not indexed, Crawled - currently not indexed, Excluded). |
| **Robots.txt & XML Sitemaps** | Current `robots.txt` contents and URLs of all active XML sitemap index and child files. |
| **Tech Stack & Rendering Mode** | Framework details (SSR, SSG, CSR/SPA, Next.js, WordPress, Shopify) and CDN/reverse-proxy configuration. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Site Domain & Crawl Export": "<Screaming Frog, Sitebulb, or Ahrefs crawl CSV co>",
  "Search Console Indexation Data": "<Page Indexing report breakdown (Indexed, Discove>",
  "Robots.txt & XML Sitemaps": "<Current `robots.txt` contents and URLs of all ac>",
  "Tech Stack & Rendering Mode": "<Framework details (SSR, SSG, CSR/SPA, Next.js, W>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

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

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- HTTP Status Rule: Internal links and XML sitemaps must point exclusively to 200-OK canonical URLs.
- Directive Conflict Rule: Never combine `Disallow` in robots.txt with `noindex` meta/header on the same URL.
- CWV Thresholds: LCP <= 2.5s, INP <= 200ms, CLS <= 0.1 at the 75th percentile of mobile field data.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Using `302` temporary redirects for permanent URL moves, delaying canonical signal consolidation.
- [!] Allowing infinite crawl traps from sort/filter query parameters (`?sort=`, `?color=`, `?page=`).
- [!] Leaving staging or preview subdomains indexable without password protection or `X-Robots-Tag: noindex`.

### Verification Checklist
- [ ] Prioritized Technical SEO Audit report segmented into Critical (P0), High (P1), and Medium (P2) engineering tickets.
- [ ] Clean `robots.txt` and XML sitemap specification ready for deployment.
- [ ] Redirect and canonical fix sheet with exact source-to-target URL mappings.
- [ ] Post-fix verification plan covering Search Console re-crawl and log/status re-check.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/seo-technical-crawl-index-audit.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\seo-technical-crawl-index-audit` (Windows) or `~/.gemini/config/plugins/seo-technical-crawl-index-audit` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/seo-technical-crawl-index-audit/` into `.agents/skills/seo-technical-crawl-index-audit` or `.claude/skills/seo-technical-crawl-index-audit`.

### Repository Layout / Cấu trúc tệp
```text
seo-technical-crawl-index-audit/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/seo-technical-crawl-index-audit/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
