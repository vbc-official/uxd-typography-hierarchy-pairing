#!/usr/bin/env python3
"""Python runner and input validator for uxd-typography-hierarchy-pairing."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "277",
  "slug": "uxd-typography-hierarchy-pairing",
  "title": "Modular Type Scales, Line-Height Ratios, and Readability Pairing",
  "description": "Establishes accessible, mathematically consistent typographic systems covering modular scale ratios, optical line-height pairing, measure limits, and responsive fluid type clamping.",
  "category": "UI/UX & Design Systems",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Product Context",
      "detail": "Primary domain (content-heavy editorial, dense B2B SaaS, marketing landing, or mobile app)."
    },
    {
      "field": "Brand Typefaces",
      "detail": "Selected display, body, and monospace font families with available weights and variable axes."
    },
    {
      "field": "Viewport Range",
      "detail": "Minimum mobile width (e.g., 360px) and maximum desktop container width (e.g., 1440px)."
    },
    {
      "field": "Localization Needs",
      "detail": "Scripts supported (Latin, Vietnamese diacritics, CJK, RTL) affecting ascender/descender clearance."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Select Base Size and Modular Scale Ratio",
      "actions": [
        "Anchor body text at 16px (1rem) on desktop/mobile web for accessibility and browser-zoom compatibility.",
        "Choose a scale ratio suited to density: 1.125-1.200 (Major Second / Minor Third) for dense SaaS UIs, or 1.250-1.333 (Major Third / Perfect Fourth) for editorial/marketing."
      ]
    },
    {
      "stepTitle": "Define Semantic Type Roles & Line-Height Pairs",
      "actions": [
        "Map scale steps to semantic roles: display, h1-h4, body-lg, body-md, body-sm, caption, and code.",
        "Assign unitless line-heights (e.g., 1.15 for display, 1.25 for headings, 1.5 for body) and align baselines to a 4px grid."
      ]
    },
    {
      "stepTitle": "Configure Fluid Scaling & Responsive Overrides",
      "actions": [
        "Use CSS clamp(min, preferred, max) for display and h1-h2 headings so hero titles scale smoothly without abrupt jumps.",
        "Keep body copy stable between 15px and 18px across breakpoints while adjusting paragraph spacing and measure."
      ]
    },
    {
      "stepTitle": "Pair Fonts & Configure OpenType Features",
      "actions": [
        "Limit pairing to at most two families (plus monospace for code/IDs) with matching x-heights and distinct weight contrast.",
        "Enable tabular-nums (font-variant-numeric: tabular-nums) for tables, prices, KPIs, and countdown timers."
      ]
    },
    {
      "stepTitle": "Audit Diacritics, Truncation, and Zoom Resilience",
      "actions": [
        "Test stacked diacritics (such as Vietnamese) and accented uppercase letters to ensure line-height prevents clipping.",
        "Verify layout integrity at 200% browser text zoom and with long, unbreakable strings."
      ]
    }
  ],
  "rules": [
    "Modular Scale Formula: size(step) = baseSize * (ratio ^ step), rounded to the nearest 1px or 0.125rem.",
    "Optimal Measure: max-width: 65ch (acceptable range 55ch-75ch) for sustained reading; 35ch-50ch for narrow cards/sidebars.",
    "Heading-to-Body Ratio: H1 should be at least 2.0x body size on marketing pages and >= 1.5x body size in dense web apps."
  ],
  "pitfalls": [
    "Using pixel-based line-heights instead of unitless ratios, causing text overlap when users scale browser fonts.",
    "Forgetting tabular numerals on numeric columns or pricing cards, causing layout jitter during live updates.",
    "Setting uppercase micro-labels without positive letter-spacing (+0.04em to +0.08em), making small caps hard to scan."
  ],
  "checklist": [
    "Complete semantic type scale table (role, font-family, size, weight, line-height, letter-spacing).",
    "CSS clamp() tokens and utility classes ready for theme integration.",
    "Font loading strategy (woff2 subsetting, font-display: swap, fallback metric overrides) minimizing CLS.",
    "Readability audit confirming 200% zoom pass, diacritic clearance, and tabular numerals on numeric UI."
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
