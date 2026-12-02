# SOW Design System (pageless)

The canonical implementation of everything here is `templates/sow_template.html`, shipped
filled in with a fictional worked example (Acme Dental, an AI phone receptionist; every name,
number and date in it is made up). Read the template's inline comments; this file explains the
*why* and the rules.

## Identity

- **Format:** pageless PDF — 210mm wide, exactly as tall as the content. One continuous scroll.
- **Type:** Space Grotesk 500/700 for display, numbers, labels; Inter 400/600/700 for body.
  Fonts are injected by `scripts/build_sow.py` from `assets/fonts/` — never add `@font-face`
  to the HTML.
- **Signature motif:** thin orbital rings (concentric circle outlines + soft radial glow)
  bleeding off the navy cover, echoed smaller in the security panel and footer. Keep everything
  else quiet — the rings are the one flourish.

## Tokens (CSS variables in the template)

| Token | Value | Use |
|---|---|---|
| `--navy-950/900/800` | `#0A1424 / #111F38 / #1A2B4A` | Cover & footer gradients, headings, badges |
| `--blue / --blue-deep / --blue-bright` | `#2563EB / #1D4ED8 / #3B82F6` | Accents, pills, pay bar, ring dots (swap for the member's brand colour) |
| `--sky / --sky-line` | `#EFF6FF / #D8E6FB` | Chips, callouts, tinted fills |
| `--ink / --slate / --faint` | `#131A26 / #5A6575 / #8B94A3` | Body, secondary, captions |
| `--line / --soft` | `#E4E8EF / #F6F8FB` | Hairlines, soft fills |
| green / amber / red | `#0E9F6E / #D97706 / #DC2626` (+ `*-bg` tints) | Status pills, traffic lights |
| `--ring` / `--eyebrow` | `96,165,250` / `#7FB0FA` | Cover/panel/footer rings and glow (R,G,B numbers), cover eyebrow text |

The accent tokens (`--blue*`, `--sky*`, `--ring`, `--eyebrow`) are the only things to change
for a member's brand colour. Keep the navy and the green/amber/red status colours as they are
so the status pills keep their meaning.

Body 10px/1.62 left-aligned (never justify at this size). Section titles Space Grotesk 700
16px. Side padding 17mm. Section spacing 34px.

## Section inventory (in order — all optional except cover, scope, investment, next steps, footer)

1. **Cover** — mark, eyebrow, title, 1–2 sentence thesis (the strongest claim of the doc,
   ending on the client's biggest anxiety resolved), meta strip (date / version / valid until /
   currency).
2. **Stat cards** — 4 cards overlapping the cover: investment, delivery, scope size, support.
3. **01 The Brief** — problem in the client's words, then the solution in one paragraph.
   3 objective chips.
4. **02 How It Works** — 6-step numbered flow (HTML circles on a gradient line). Rename steps
   to the project's actual pipeline.
5. **03 Feature spotlight** — the ONE mechanism the client cared most about on the call, made
   visual (in the example: traffic-light cards showing how each kind of call is handled, plus
   a worked example built on the client's own rule). This is the section that closes deals — always rebuild it around what *they*
   said, ideally echoing their exact example back at them.
6. **04 Scope of Work** — 4–7 numbered modules, each with a 2-line description and a one-line
   **Deliverable**.
7. **05 Dashboard Preview** — the HTML wireframe. Adapt sidebar items, table columns, row
   data, and status pills to the actual product. Keep the caption ("illustrative preview")
   and, where the client signalled they want simplicity, the "Deliberately simple" note.
8. **06 Security & Governance** — navy panel, 2×2 grid. Include whenever the client mentioned
   compliance, data, privacy, or regulated industries; otherwise delete.
9. **07 Built to Extend** — modularity/roadmap chips + explicit out-of-scope line (scope
   protection). Delete if irrelevant.
10. **08 Timeline** — week pills, focus, and a "You'll see" column (what's demoable). End with
    an italic assumptions line (client inputs, environment access, feedback turnaround).
11. **09 Investment** — price card (big number + inclusions) beside a component breakdown
    table and the 30/70 payment bar. Validity sentence under the bar.
12. **10 Next Steps** — 4 numbered steps, each one action.
13. **Footer** — navy band: doc name + version left; confidential/validity right.

## Copy voice

- Write from the client's side of the screen: their pain, their vocabulary, their examples.
  Quote-echo specifics from the transcript (numbers, clause examples, tool names) — it signals
  the call was actually heard.
- Plain verbs, short sentences, zero filler. "Your documents stay yours", not "robust
  enterprise-grade security posture".
- Bold sparingly, only the phrases a skimming CEO must catch.
- Never name your other clients in any doc, and never name yourself in an unbranded doc.
- No email addresses, phone numbers or outside links (Upwork's Terms of Service).

## Wireframe construction guide

The mock is pure HTML/CSS (`.wf*` classes): browser bar with a URL pill (use it to reinforce
positioning, e.g. `calls.acmedental · private dashboard`), light sidebar with one active nav
item and a "Recent" group, main area with a title + primary button, and a 4-column table.
Realistic fictional row data, 4 rows max, status pills using the shared `.pill` classes.
For non-dashboard products, repurpose: inbox list, kanban, chat thread — same shell.

## WeasyPrint constraints (violating these is what made old HTML attempts fiddly)

- **No `box-shadow`** — use hairline borders + tinted fills for depth.
- **Margins, not flex `gap`** — `.stat{margin-right:10px}` pattern.
- **No border-radius on cells** of `border-collapse:collapse` tables — use a border-top rule
  for total rows instead.
- **No external images/CDNs** — everything is drawn in CSS or inline; fonts come from the
  build script.
- **Glyph safety** — stick to Latin-1 punctuation (— · →). No emoji, no ✓ (use CSS dots).
- Linear/radial gradients, border-radius on divs, absolute positioning, and CSS variables are
  all safe.
- `sec`/card blocks carry `.keep{break-inside:avoid}` so the `--mode a4` fallback paginates
  acceptably; keep the class on new blocks.

## Pageless mechanics

`scripts/build_sow.py` renders twice: a probe pass on a 12,000mm page to measure the lowest
content box (skipping `html`/`body`, which stretch to page height), then the real pass at the
measured height + 1.5mm. If the doc ever comes out absurdly tall, an absolutely-positioned
element has escaped below the footer.
