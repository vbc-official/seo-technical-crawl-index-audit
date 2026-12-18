#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="303"
SKILL_SLUG="seo-technical-crawl-index-audit"
REPO_URL="https://github.com/vbc-official/seo-technical-crawl-index-audit.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Site Domain & Crawl Export" "Screaming Frog, Sitebulb, or Ahrefs crawl CSV covering status codes, directives, canonicals, and depth."
  printf '  - %s: %s\n' "Search Console Indexation Data" "Page Indexing report breakdown (Indexed, Discovered - currently not indexed, Crawled - currently not indexed, Excluded)."
  printf '  - %s: %s\n' "Robots.txt & XML Sitemaps" "Current `robots.txt` contents and URLs of all active XML sitemap index and child files."
  printf '  - %s: %s\n' "Tech Stack & Rendering Mode" "Framework details (SSR, SSG, CSR/SPA, Next.js, WordPress, Shopify) and CDN/reverse-proxy configuration."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Prioritized Technical SEO Audit report segmented into Critical (P0), High (P1), and Medium (P2) engineering tickets."
  printf '%s\n' "2. [ ] Clean `robots.txt` and XML sitemap specification ready for deployment."
  printf '%s\n' "3. [ ] Redirect and canonical fix sheet with exact source-to-target URL mappings."
  printf '%s\n' "4. [ ] Post-fix verification plan covering Search Console re-crawl and log/status re-check."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
