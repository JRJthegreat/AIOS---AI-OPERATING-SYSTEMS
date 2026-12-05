---
name: upwork-sow-generator
description: Generate a polished, branded Statement of Work (SOW) PDF for the member's own Upwork prospects. It is a pageless (single continuous page) PDF with a dark cover in the member's brand colour, summary stat cards, traffic-light/feature visuals, an HTML-drawn dashboard wireframe, and structured scope, timeline, pricing and next-steps sections. Use whenever the member pastes a prospect's context (Upwork messages, job post, discovery call transcript, Loom notes, project brief, attached files) and wants an SOW, proposal, project summary, scope document or quote as a client-ready PDF. Trigger on phrases like "write me an SOW", "draft a proposal", "put together a statement of work", "turn this into an SOW for [client]", "create a project summary for [client]", or any time the member shares a prospect conversation and needs a PDF to send back, including unbranded/white-label SOWs that a middleman will forward to their own client. Also trigger when one inquiry contains several distinct builds, and produce a separate SOW per build.
---

# Upwork SOW Generator (pageless)

## First time setup

The first time this skill runs, ask the member for three things (skip any you already know
from earlier in the chat or from memory):

1. **Your name** (as it should appear in "Prepared by ...")
2. **Your agency or business name** (shown on the cover; use your own name if you work solo)
3. **Your brand colour** (a hex code like `#0F766E`, or just a colour name and Claude picks a hex)

Use these on every SOW: the agency name is the cover mark label, "Prepared by [Your Name],
[Your Agency]" goes in the footer, and the brand colour replaces the accent tokens (see
**Branding** below). If the member also tells you their usual hourly rate, payment split or
quote validity, use those instead of the defaults in **Business rules**.

## Overview

Turns unstructured prospect context (Upwork messages, call transcripts, briefs) into a
polished PDF Statement of Work:

- **Pageless PDF**: one continuous page sized exactly to the content (like a Notion pageless
  doc). No page breaks exist, so nothing can ever break awkwardly across pages. Clients scroll
  it in any PDF viewer, desktop or mobile, including the Upwork file preview.
- **HTML/CSS design system** rendered by WeasyPrint: Space Grotesk display + Inter body
  (bundled in `assets/fonts/`, injected by the build script), navy cover with an accent colour,
  orbital-ring cover motif, overlapping stat cards.
- **Vector wireframes drawn in HTML/CSS**, no AI image generation. The dashboard mock and
  process flow are components in the template: crisp at any zoom, editable in seconds, and
  they always match the actual scope.

**Read `references/design_system.md` before writing any content.** Tokens, component
inventory, copy voice, and WeasyPrint constraints live there.

## Requirements

- **Python 3** with **WeasyPrint** (renders the PDF) and **Pillow** (QA slices).
  Install with `pip install weasyprint pillow` (add `--break-system-packages` inside the
  Claude.ai sandbox). On a Mac, WeasyPrint also needs Pango: `brew install pango`.
- **For QA previews:** `pdftoppm` (from poppler) **or** PyMuPDF (`pip install pymupdf`).
  The QA script uses whichever is available.
- Fonts need no setup. The build script injects them from `assets/fonts/`.

## Workflow

### Step 1: Aggregate context & draft checkpoint

1. Read every piece of provided context. If the context references files that weren't actually
   shared, ask before guessing.
2. **Multiple distinct builds** in one inquiry: flag it and propose separate SOWs (one per
   build). Wait for confirmation.
3. Present a tight draft: one-paragraph summary, 3 to 7 scope bullets, fixed price, payment
   split, timeline in phases. **Wait for the member's approval before building the PDF.**
   - *Skip the checkpoint* only when the conversation already contains an agreed price or
     range and the member has asked to go straight to the document. Always state the chosen
     price and validity in the chat reply so they can ask for a quick re-render.
   - If the member hasn't given a price, propose one using the pricing rule below and say
     clearly that it is a suggestion for them to confirm.

### Step 2: Build the PDF

1. Set up a work dir and copy the template:
   ```bash
   mkdir -p /home/claude/work
   cp <skill>/templates/sow_template.html /home/claude/work/sow.html
   ```
   (`/home/claude/...` and `/mnt/user-data/outputs/` are the Claude.ai sandbox paths. In
   Claude Code or on your own computer, use any work folder and output folder.)
2. **Rewrite the content** in `sow.html` for this prospect. The template ships filled in with a
   fictional worked example (Acme Dental, an AI phone receptionist). Replace all of its words,
   numbers, wireframe rows, and section content. Keep the components and classes; swap the
   substance. Sections are optional: delete whole section blocks that don't fit the project
   (e.g. no UI means delete the wireframe; no phased rollout means delete Built to Extend).
3. Apply the member's branding (cover mark, footer, brand colour). See **Branding**.
4. Ensure WeasyPrint is available (see **Requirements**).
5. Build:
   ```bash
   python3 <skill>/scripts/build_sow.py /home/claude/work/sow.html \
     --out "/mnt/user-data/outputs/SOW_<ClientOrProject>_<YYYY-MM-DD>.pdf"
   ```
   Default mode is pageless, the delivery standard for reading on screen. **A pageless PDF
   cannot be printed** (one tall page), so when the client prints (Dec 2026: a US client asked
   for a resend because he could not print it), build a printable copy too: `--mode letter`
   for US/Canada clients, `--mode a4` elsewhere. Both add print margins.
   For printable builds, put `pb` on the `sec` that should start each new page (e.g.
   `<div class="sec keep pb">`) so every page opens on a section header; `pb` is ignored in
   pageless mode. View every page and move `pb` or tighten spacing until no page is left
   mostly empty and the footer doesn't spill onto its own page.

### Step 3: Visual QA (mandatory)

```bash
python3 <skill>/scripts/qa_preview.py <the.pdf> /home/claude/qa
```
View **every** slice image. Check: no overflowing text, aligned pills/dots, correct totals,
no leftover example content, brand colour applied everywhere. Fix `sow.html`, rebuild, re-QA
until clean. Never deliver a PDF you haven't looked at.

### Step 4: Deliver

Share the PDF (on Claude.ai, `present_files` it from `/mnt/user-data/outputs/`). Keep the chat
reply short, the PDF is the deliverable. Always state: the price used, payment split, and
validity date.

## Branding

- **Branded (default):** cover mark label = the member's agency name in capitals (e.g.
  `[YOUR AGENCY]`), footer left = "Prepared by [Your Name], [Your Agency]". Nothing else
  changes.
- **Brand colour:** set the accent tokens in the template's `:root` block from the member's
  colour: `--blue` = the brand colour, `--blue-deep` = a darker shade (about 15% darker),
  `--blue-bright` = a lighter shade, `--sky` = a very light tint (about 6% strength on white),
  `--sky-line` = a light tint (about 15%). Then set `--ring` to the brand colour's light shade
  as plain `R,G,B` numbers (it drives the cover rings and glow) and `--eyebrow` to a light
  tint that reads on navy. The navy cover and footer stay as they are unless the member asks
  for a different dark colour. Check contrast: white text must stay readable on `--blue`
  (pills, pay bar, step dots). If the brand colour is very light (yellow, pastel), use a
  deeper shade of it for `--blue`.
- **Unbranded / white-label:** when the SOW will be forwarded by a middleman (their client
  must not see the member), the cover mark label = `CONFIDENTIAL PROPOSAL`, footer = neutral.
  No names anywhere, including the **filename** (use the project name, not the middleman's
  name). Keep the default blue unless asked otherwise.

## Business rules

- **Never include email addresses, phone numbers or outside links.** Upwork's Terms of
  Service forbid moving prospects off-platform before a contract starts.
- **Payment:** 30% deposit / 70% on completion unless the member uses a different split.
  Show the dollar split.
- **Pricing:** size the work with the member's own hourly rate (ask once if you don't know
  it), but always quote a **fixed total**. Break the total into 2 to 4 component rows that sum
  exactly. Never invent a price the member hasn't seen: present it in the Step 1 draft first.
- **Validity:** 14 days default; extend to 30 when the buyer is slow-moving (legal,
  enterprise, committees). Take the cue from the conversation.
- **One SOW per distinct build.** Don't bundle.
- **Readable in under 5 minutes.** Plain English, no jargon, the client's vocabulary.
- Output filename `SOW_<ClientOrProject>_<YYYY-MM-DD>.pdf`.

## Pre-flight checklist (before delivering)

1. `grep -iE "acme|receptionist|dr\. patel" sow.html` (aim the grep at the *previous*
   example's distinctive words): zero hits from leftover content.
2. Component rows sum to the total; deposit + balance = total; percentages match.
3. Dates: issue date = today; validity date computed correctly; cover, meta, and footer agree.
4. Branded vs unbranded applied consistently (mark, footer, filename, colour).
5. No email addresses, phone numbers or links anywhere in the document.
6. QA slices all viewed after the final build.

## Troubleshooting

- **WeasyPrint missing:** `pip install weasyprint` (plus `brew install pango` on a Mac).
- **QA script says no rasterizer:** install poppler (`pdftoppm`) or `pip install pymupdf`.
- **Wrong/huge page height:** the build script measures content boxes and skips `html`/`body`;
  if the height looks wrong, check for absolutely-positioned elements pushed far below the footer.
- **Layout looks off:** re-read the WeasyPrint constraints in `references/design_system.md`
  (no box-shadow, margins instead of flex `gap`, no radius on collapsed table cells).
