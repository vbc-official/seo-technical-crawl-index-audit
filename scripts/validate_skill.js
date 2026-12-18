#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "303",
  "slug": "seo-technical-crawl-index-audit",
  "title": "Technical SEO Crawlability, Canonical, Sitemap, and Indexation Audit",
  "description": "Audits site crawlability, robots.txt directives, XML sitemaps, canonical tags, redirect chains, and Core Web Vitals signals to eliminate indexation waste and ranking blockers.",
  "category": "SEO, Content & Copywriting",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Site Domain & Crawl Export",
      "detail": "Screaming Frog, Sitebulb, or Ahrefs crawl CSV covering status codes, directives, canonicals, and depth."
    },
    {
      "field": "Search Console Indexation Data",
      "detail": "Page Indexing report breakdown (Indexed, Discovered - currently not indexed, Crawled - currently not indexed, Excluded)."
    },
    {
      "field": "Robots.txt & XML Sitemaps",
      "detail": "Current `robots.txt` contents and URLs of all active XML sitemap index and child files."
    },
    {
      "field": "Tech Stack & Rendering Mode",
      "detail": "Framework details (SSR, SSG, CSR/SPA, Next.js, WordPress, Shopify) and CDN/reverse-proxy configuration."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Verify Robots.txt and Sitemap Hygiene",
      "actions": [
        "Inspect `robots.txt` for accidental Disallow rules blocking CSS, JS, or core money directories.",
        "Cross-check XML sitemaps against live crawl data to remove 3xx, 4xx, 5xx, noindex, and non-canonical URLs."
      ]
    },
    {
      "stepTitle": "Audit Indexation and Rendering Parity",
      "actions": [
        "Compare Search Console indexed counts against expected canonical inventory to spot index bloat or missing pages.",
        "Verify that primary content, links, and metadata are present in initial server HTML or reliably rendered without timeout."
      ]
    },
    {
      "stepTitle": "Resolve Canonical and Duplicate URL Conflicts",
      "actions": [
        "Identify missing self-referencing canonicals, cross-domain canonicals, and canonicals pointing to redirected or 404 URLs.",
        "Standardize trailing slash, HTTP/HTTPS, www/non-www, and uppercase/lowercase URL normalization via 301 redirects."
      ]
    },
    {
      "stepTitle": "Eliminate Redirect Chains and Broken Links",
      "actions": [
        "Collapse multi-hop redirect chains (A -> B -> C) into single-hop 301 redirects (A -> C).",
        "Replace internal links pointing to 3xx or 4xx URLs with direct links to the final 200-OK destination."
      ]
    },
    {
      "stepTitle": "Check Core Web Vitals and Mobile Usability",
      "actions": [
        "Review field CrUX / PageSpeed Insights metrics for LCP (<= 2.5s), INP (<= 200ms), and CLS (<= 0.1) across key templates.",
        "Log template-level fixes (image sizing, font loading, script deferral) ordered by severity and engineering effort."
      ]
    }
  ],
  "rules": [
    "HTTP Status Rule: Internal links and XML sitemaps must point exclusively to 200-OK canonical URLs.",
    "Directive Conflict Rule: Never combine `Disallow` in robots.txt with `noindex` meta/header on the same URL.",
    "CWV Thresholds: LCP <= 2.5s, INP <= 200ms, CLS <= 0.1 at the 75th percentile of mobile field data."
  ],
  "pitfalls": [
    "Using `302` temporary redirects for permanent URL moves, delaying canonical signal consolidation.",
    "Allowing infinite crawl traps from sort/filter query parameters (`?sort=`, `?color=`, `?page=`).",
    "Leaving staging or preview subdomains indexable without password protection or `X-Robots-Tag: noindex`."
  ],
  "checklist": [
    "Prioritized Technical SEO Audit report segmented into Critical (P0), High (P1), and Medium (P2) engineering tickets.",
    "Clean `robots.txt` and XML sitemap specification ready for deployment.",
    "Redirect and canonical fix sheet with exact source-to-target URL mappings.",
    "Post-fix verification plan covering Search Console re-crawl and log/status re-check."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
