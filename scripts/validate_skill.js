#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
