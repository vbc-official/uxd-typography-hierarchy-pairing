#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="277"
SKILL_SLUG="uxd-typography-hierarchy-pairing"
REPO_URL="https://github.com/vbc-official/uxd-typography-hierarchy-pairing.git"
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
  printf '  - %s: %s\n' "Product Context" "Primary domain (content-heavy editorial, dense B2B SaaS, marketing landing, or mobile app)."
  printf '  - %s: %s\n' "Brand Typefaces" "Selected display, body, and monospace font families with available weights and variable axes."
  printf '  - %s: %s\n' "Viewport Range" "Minimum mobile width (e.g., 360px) and maximum desktop container width (e.g., 1440px)."
  printf '  - %s: %s\n' "Localization Needs" "Scripts supported (Latin, Vietnamese diacritics, CJK, RTL) affecting ascender/descender clearance."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Complete semantic type scale table (role, font-family, size, weight, line-height, letter-spacing)."
  printf '%s\n' "2. [ ] CSS clamp() tokens and utility classes ready for theme integration."
  printf '%s\n' "3. [ ] Font loading strategy (woff2 subsetting, font-display: swap, fallback metric overrides) minimizing CLS."
  printf '%s\n' "4. [ ] Readability audit confirming 200% zoom pass, diacritic clearance, and tabular numerals on numeric UI."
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
