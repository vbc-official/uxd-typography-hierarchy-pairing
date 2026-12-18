---
name: uxd-typography-hierarchy-pairing
description: >-
  Use when: Setting up typography tokens for a new web app, marketing site, or design system. Establishes accessible, mathematically consistent typographic systems covering modular scale ratios, optical line-height pairing, measure limits, and responsive fluid type clamping. Produces: Complete semantic type scale table (role, font-family, size, weight, line-height, letter-spacing). | Kích hoạt khi cần: Thang tỷ lệ chữ mô-đun, chiều cao dòng và phối cặp font dễ đọc - Thiết lập hệ thống kiểu chữ nhất quán về toán học và khả năng tiếp cận gồm thang tỷ lệ mô-đun, tỷ lệ line-height quang học, giới hạn độ dài dòng và co giãn chữ linh hoạt theo màn hình..
---

# Modular Type Scales, Line-Height Ratios, and Readability Pairing (Thang tỷ lệ chữ mô-đun, chiều cao dòng và phối cặp font dễ đọc)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-typography-hierarchy-pairing`
> **VI Summary:** Thiết lập hệ thống kiểu chữ nhất quán về toán học và khả năng tiếp cận gồm thang tỷ lệ mô-đun, tỷ lệ line-height quang học, giới hạn độ dài dòng và co giãn chữ linh hoạt theo màn hình.

## 1. When to Use / Khi nào kích hoạt
- Setting up typography tokens for a new web app, marketing site, or design system.
- Fixing cluttered visual hierarchy where headings, subheadings, and body text lack clear contrast.
- Optimizing long-form reading comfort, data-table legibility, and responsive scaling across mobile and desktop.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Establish clear hierarchy through size, weight, and line-height contrast rather than multiplying font families.
- Pair line-height inversely with font size: tighter leading for display headings (1.1-1.25), generous leading for body copy (1.45-1.65).
- Constrain line length (measure) to 55-75 characters (55ch-75ch) for body text to prevent eye-tracking fatigue.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Product Context** | Primary domain (content-heavy editorial, dense B2B SaaS, marketing landing, or mobile app). |
| **Brand Typefaces** | Selected display, body, and monospace font families with available weights and variable axes. |
| **Viewport Range** | Minimum mobile width (e.g., 360px) and maximum desktop container width (e.g., 1440px). |
| **Localization Needs** | Scripts supported (Latin, Vietnamese diacritics, CJK, RTL) affecting ascender/descender clearance. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
### Step 1: Select Base Size and Modular Scale Ratio
  - Anchor body text at 16px (1rem) on desktop/mobile web for accessibility and browser-zoom compatibility.
  - Choose a scale ratio suited to density: 1.125-1.200 (Major Second / Minor Third) for dense SaaS UIs, or 1.250-1.333 (Major Third / Perfect Fourth) for editorial/marketing.

### Step 2: Define Semantic Type Roles & Line-Height Pairs
  - Map scale steps to semantic roles: display, h1-h4, body-lg, body-md, body-sm, caption, and code.
  - Assign unitless line-heights (e.g., 1.15 for display, 1.25 for headings, 1.5 for body) and align baselines to a 4px grid.

### Step 3: Configure Fluid Scaling & Responsive Overrides
  - Use CSS clamp(min, preferred, max) for display and h1-h2 headings so hero titles scale smoothly without abrupt jumps.
  - Keep body copy stable between 15px and 18px across breakpoints while adjusting paragraph spacing and measure.

### Step 4: Pair Fonts & Configure OpenType Features
  - Limit pairing to at most two families (plus monospace for code/IDs) with matching x-heights and distinct weight contrast.
  - Enable tabular-nums (font-variant-numeric: tabular-nums) for tables, prices, KPIs, and countdown timers.

### Step 5: Audit Diacritics, Truncation, and Zoom Resilience
  - Test stacked diacritics (such as Vietnamese) and accented uppercase letters to ensure line-height prevents clipping.
  - Verify layout integrity at 200% browser text zoom and with long, unbreakable strings.

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Modular Scale Formula: size(step) = baseSize * (ratio ^ step), rounded to the nearest 1px or 0.125rem.
- Optimal Measure: max-width: 65ch (acceptable range 55ch-75ch) for sustained reading; 35ch-50ch for narrow cards/sidebars.
- Heading-to-Body Ratio: H1 should be at least 2.0x body size on marketing pages and >= 1.5x body size in dense web apps.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Using pixel-based line-heights instead of unitless ratios, causing text overlap when users scale browser fonts.
- [!] Forgetting tabular numerals on numeric columns or pricing cards, causing layout jitter during live updates.
- [!] Setting uppercase micro-labels without positive letter-spacing (+0.04em to +0.08em), making small caps hard to scan.

### Verification Checklist
- [ ] Complete semantic type scale table (role, font-family, size, weight, line-height, letter-spacing).
- [ ] CSS clamp() tokens and utility classes ready for theme integration.
- [ ] Font loading strategy (woff2 subsetting, font-display: swap, fallback metric overrides) minimizing CLS.
- [ ] Readability audit confirming 200% zoom pass, diacritic clearance, and tabular numerals on numeric UI.
