#!/usr/bin/env python3
"""Python runner and input validator for seo-technical-crawl-index-audit."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
