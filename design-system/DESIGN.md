# Still Thinking — Design System

**Version:** 1.0.0 · 2026-12-30
**Owner:** Gavin Chou / Zhenyi Zhou
**Status:** approved visual direction; page structure and content can evolve.
**Reference:** [Approved homepage concept](examples/homepage-v1.png) · [Visual preview](index.html) · [Design tokens](tokens.json)

## 1. Identity

**Scientific Editorial × Generative Art**（科学编辑设计 × 生成艺术）。

A personal space to record questions, thoughts, and useful resources. Biology and AI are recurring interests, not limits on what can be written. **Different questions, enduring curiosity.** It should feel like a thoughtful independent scientific journal, not a conventional academic CV, corporate biotech landing page or UI template. Beauty should clarify ideas, not distract from them.

Design principles, in priority order:

1. **Content first.** Use generous whitespace, a clear reading order and a quiet canvas. Long reading should remain comfortable.
2. **Science as visual language.** Use original molecular-inspired forms, data relationships, fine lines, grids and figure captions. Every graphic must earn its place; decorative coordinates are explicitly illustrative, not scientific evidence.
3. **Restraint with identity.** Ink on warm paper, one cobalt accent, thoughtful type hierarchy. One strong signature artwork is better than many competing visual effects.
4. **Truth and traceability.** Distinguish authentic research figures from visual metaphors. Preserve attribution, citations and readable labels. Never invent credentials, metrics, scientific results or unsupported claims.
5. **Durability.** Prefer portable HTML/CSS, static assets and progressive enhancement. Reuse design tokens and component patterns before adding new ones.

## 2. Foundations

`tokens.json` is the canonical machine-readable source for colors, type scales, spacing, layout and motion. Values are v1 implementation targets derived from the approved concept, not pixel measurements of the AI-generated image. Future code should consume these values or map them to the site's existing styles in a single well-defined place; do not create a parallel token system.

### Color

| Role | Value | Use |
| --- | --- | --- |
| Paper | `#F5F3ED` | Main canvas; light, warm, quiet |
| Ink | `#24282B` | Main text, headings |
| Secondary ink | `#575D63` | Supporting text, metadata |
| Cobalt | `#3659AD` | Links, selected states, artwork |
| Soft blue | `#D8E2F3` | Supporting molecular illustration, quiet accents |
| Rule | `#9FA6AF` | Dividers, decorative figures; do not use alone for critical control boundaries |
| Grid | `#E4E3DE` | Subtle decorative chart grid |

Avoid glossy gradients, intense neon, glassmorphism, excessive shadows and large saturated blocks. Prefer all color information to have text or shape equivalents. Primary reading text and links must meet WCAG AA contrast on the paper background.

### Typography

- Headlines: an elegant editorial serif, using a classic, high-contrast silhouette. Default stack is Georgia, Times New Roman, serif; a licensed or bundled display face can be selected during implementation.
- Body: readable serif for long prose (including Chinese system serif fallbacks); sans-serif for functional navigation and UI controls. Favor system fonts first to avoid unnecessary web-font dependencies.
- Labels and metadata: mono, uppercase where appropriate in English, restrained letter spacing; never force uppercase for Chinese.
- Desktop hero display: fluid 64–128 px (the image is an aspirational reference); smaller screens reduce size and stack the layout. Article body targets 18 px, line height 1.65–1.8, 65–75 Latin characters/line or roughly 32–40 Chinese characters.
- Avoid excessive weight changes. Use emphasis deliberately and headings semantically.

### Layout and components

- Wide desktop canvas, centered content; narrow gutters adapt on mobile. The approved hero is an asymmetric two-column composition (approximately 40% text / 60% artwork), with ample vertical breathing room. On mobile, use a single column and keep the message before the artwork.
- Masthead: wordmark **Still Thinking.** plus concise navigation. Thin horizontal rule, no decorative heavy header. Approved navigation: Writing, Resources, About. Research and projects are occasional writing topics, not standalone sections.
- Hero: one concise introduction, one clear text link (Explore my writing), and the scientific-art signature image; no marketing slogans or excessive calls to action.
- Editorial index: section titles with small numeric/monospaced labels, article title links and minimal metadata; use rules and spacing instead of rounded card UI. On Writing, articles with covers may have a small 3:2 thumbnail to the right of the text; coverless articles and the compact homepage list stay text-only. Status and project details must stay factual.
- Resources: Recent Reading and Curated Resources are parallel sections, using equal level-two headings. Reading titles use a smaller level-three style, with read date, author, original link and concise description. Show the five most recent entries; the Reading Archive lists all entries in reverse chronological order grouped by year. Maintain a single source in `_data/recent_reading.yml` (title, author, read_date, url, description).
- Article: narrow reading column, visible headings, publication date, inline citations, accessible figures and code; scientific diagrams can extend into margin or wider column where useful. An optional article cover (`cover_image`, `cover_alt`) can sit between the title and the body, at the reading-column width, with natural aspect ratio and no decorative frame; articles without a cover retain the original layout.
- Links: cobalt, clear hover/focus states, text underline for inline links; keyboard focus must be visible. Keep semantic HTML, meaningful alt text, and navigation targets large enough for touch.

### Visual art and motion

The approved concept uses an original abstract biomolecular-inspired ribbon with cobalt filaments, a restrained point cloud, faint gridlines and an editorial figure caption. This is the signature visual family, not an exact protein structure or real experimental result. The user selected the exact artwork in the approved concept for the homepage; use the unaltered cropped illustration in `assets/images/form-information-original.png`. Reuse the visual grammar for other pages rather than repeating the image everywhere.

Prefer light SVG or Canvas for original generative art when it serves the content; any standalone hero artwork must be separately produced, attributed and checked against the approved concept. Do not use the entire concept screenshot as a production background or flatten text/navigation into an image. If motion is used, keep it slow, modest and nonblocking, pause when out of view and honor `prefers-reduced-motion`; static imagery is the default fallback.

### Responsive and accessibility

- Test narrow phones (320–390 px), tablets and desktop. No unintended horizontal scrolling; typography and artwork reflow rather than shrink to illegibility.
- Test keyboard access, contrast, focus, meaningful link labels and reduced motion. Decorative art is aria-hidden or given an appropriate nonessential description. Real data charts need legible labels and equivalent textual descriptions.
- Make the primary navigation, article text and links work without JavaScript. Load optional visual assets progressively; preserve the site’s static hosting model.

## 3. References

The approved [concept](examples/homepage-v1.png) takes precedence for aesthetic direction. Inspiration only (not implementation to clone):

- [Distill](https://distill.pub/): scientific editorial clarity and visual explanations.
- [Until](https://www.untillabs.com/): science-led visual storytelling.
- [Bartosz Ciechanowski](https://ciechanow.ski/): craft and interactive scientific graphics.

## 4. Maintenance and implementation

Keep this folder lightweight. Before updating a visual design, read `DESIGN.md`, `tokens.json`, and the approved reference image. Reuse existing tokens; update tokens and their preview together only when a deliberate design decision changes. Keep original source artwork in `assets/`, approved designs in `examples/`. Start with the approved homepage direction and verify desktop/mobile in a browser before replacing the live site. Record versioned changes in Git; no tool should post, deploy, or modify the approved design direction without the relevant request.
