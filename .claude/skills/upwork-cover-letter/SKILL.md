---
name: upwork-cover-letter
description: Write the actual text Jude submits in Upwork's cover letter field when applying to a job. Use when asked to write an Upwork cover letter, draft a proposal message, or create the copy that goes in the Upwork application box. Distinct from upwork-proposal, which builds an optional Google Doc attachment. Output is clean copy-pasteable text, no Google Doc, no commentary.
---

# Upwork Cover Letter

Generates the cover letter text Jude pastes straight into Upwork's application box. This is
what actually gets submitted (per Jude, Aug 2026: he never used the ad hoc cover letters this
repo used to hand-author under `upwork-proposal`; this skill replaces that). Pure copywriting:
Claude authors the text directly. No API call, no Google Doc.

**One lane: the short form** (`templates/short_letter.txt`), which is what Jude actually sends.
**The long form is retired, even when a proposal doc ships with the letter (Jude, Oct 12 2026,
after four long-form letters for a batch that each carried an audit doc: "way too long... they
don't care really, trust me").** A doc link now rides in the short form as one line (part 3c
below); build the doc first with `upwork-proposal` and pass its link in as an input here.

## About Jude (baked-in context, do not re-derive each time)

- Top-rated AI automation engineer on Upwork, runs NEXAM AI.
- Based in Taiwan, works US hours.
- Builds: AI automation systems, outbound lead generation, CRM workflows, voice agents,
  scraping pipelines, SaaS platforms.
- Differentiator: records a **custom Loom** for every single application. For bigger projects
  he also writes a custom proposal doc.

## Inputs

Required every time:
- **The job post text.** Read the ENTIRE post, not just the top. Required phrases or magic
  keywords ("start your proposal with FORIS", "include the word pineapple") are usually
  buried near the bottom, easy to miss on a skim.
- **Jude's Loom link.** If missing, stop and ask for it before writing anything. Never invent
  or omit it silently.
- **Jude's Loom transcript or notes on what the Loom actually covers (Aug 2026, hard gate).**
  Do NOT write the letter until this has been provided, even though the Loom link itself may
  already be in hand. The credibility and technical-insight paragraphs have to match what the
  video actually says; writing them from the job post alone risks the letter promising or
  referencing something the Loom never covers. If Jude gives a Loom link without the
  transcript or notes, ask for it and wait rather than drafting around the gap.

  **Link without a transcript: pull it yourself before asking (Nov 27 2026, Chun video automation
  job).** `curl -sL -A "Mozilla/5.0" <loom share url>` and grep the HTML for `"captions_source_url"`:
  it is a signed `.vtt` link (unescape `&` to `&`) holding the full captions. Ask Jude only
  when that comes back empty (captions can lag a fresh recording by a minute or two).
- **Never reuse a Loom from another job (Jude, Nov 27 2026: "I'm not gonna send the same Loom
  again").** "The one we used earlier" means a proof asset or example, not a Loom. No Loom for this
  job yet means wait for it.

Optional:
- A Google Doc proposal link (from `upwork-proposal`).
- The client's first name.

## Short form (the DEFAULT, Jude, Sep 8 2026)

**Dec 18 2026 (Jude, AI agent MVP job, after cutting both from two letters in a row: "remove the PS and JSS lines from now on"): NO JSS paragraph and NO PS of any kind (US hours, Europe hours, JSS). The letter ends on `Speak soon,` / `Jude`. This SUPERSEDES the Dec 10 JSS paragraph below and part 6 (US-hours PS).**

**Dec 18 2026, same job (Jude: "Don't mention that I have an experience line. I told you that multiple times"): NO experience/proof line at all, and the CTA never opens "I'd love to work with you". The letter is hook, custom line, (doc/attachment line), CTA starting `Send me a message here on Upwork so we can hop on a quick call and discuss your project in more detail.`, close. Every proof rule below is history.**

**Dec 10 2026 (Jude, ORCHID task portal job, "make it standard for every letter"): every letter carries a
JSS paragraph straight after the proof:** `I also have a 100% Job Success Score here on Upwork, because I always go
above and beyond to make sure my clients are satisfied. I've attached examples of similar projects and 5-star reviews
I've gotten from clients, highlighted below in this proposal.` The proof itself is now `I have experience building
{their kind of system} here on Upwork before. In my Loom, I show you a real example of {the build the Loom shows}.`
See `templates/short_letter.txt`. The PS stays the US-hours line.

**CURRENT FORMAT: the Nov 3 2026 reset. `templates/short_letter.txt` is the source of truth; where
any older rule below disagrees with it, the template wins.** Jude said the old template "is not
working anymore"; we pulled the cover letters that actually won contracts and replies (Larry, Axel,
Ted, PNDigital) and rebuilt the letter around what they shared. What changed vs the old template:
- **THE SHORTER VERSION IS THE STANDARD AGAIN (Jude, Nov 26 2026, Full Stack AI Developer job: a
  ~310-word letter got "This is too long", a ~225-word cut got "we will go back to the shorter
  version"). This bullet WINS over every bullet below it and over the older examples.** The whole
  letter is six parts, about 110 to 130 words: hook, custom line, proof, CTA, `Speak soon,` / `Jude`,
  success-score PS. (A doc or attachment line still rides after the custom line when one ships.)
  - **GONE:** the "A little bit about me" paragraph, the long-term paragraph, the "I'd like to get
    a bit more context..." line, and the GitHub line unless the post itself asks for a GitHub, repo
    or code sample.
  - **Proof never opens `I'm the person you're looking for.` (Jude, same day: "too much assumption,
    I think").** His dictated shape: `I have experience building {their kind of system} before. For
    example, I built one for {kind of company} that {what it does}, and it has {real result} on its
    own.` Two sentences, one example, stop.
  - **CTA is a call ask again, one sentence (Jude, same day, SUPERSEDES the Nov 25 message ask):**
    `I think the next best step would be for us to hop on a call so I can learn more about {what
    they want to build, in their words}.` No slot, no "today or tomorrow".
  - Sent example: "I have experience building AI RAG assistants before. For example, I built one for
    a tour company that was integrated with Stripe and takes card payments by itself, and it has
    collected EUR 6,610 from 12 bookings on its own." ("integrated with Stripe" is his own wording
    for that build.) Figure superseded Dec 10 2026: use **EUR 6,120 from 11 bookings** (one was later refunded).
  - He did not mention the custom line or the PS when dictating; keeping both is my reading.
- **Hook is back to the approach phrasing (Jude, Nov 26 2026, SUPERSEDES the Nov 4 "custom Loom video for
  your {project} project" hook):** `Hi {Name}. I created a custom Loom video for you about how I would approach your {their project, in their words} project: {LOOM}`
  Why: only 5 of his last 25 boosted proposals were opened, and "about your project" tells the client
  nothing in the preview. The hook is only honest if the Loom opens on THEIR job, so the Loom follows
  this plan (agreed the same day; a matching past build is NOT required):
  1. Their problem in his words, with one detail from the post (30s).
  2. How he would build it, 3 to 5 plain steps, with their site/post or a one-page plan diagram on screen (90s).
  3. The one or two hard parts and what he would do about them (60s).
  4. His nearest real build, same kind of problem, not necessarily the same thing (30s).
  Claude can make the one-page plan diagram before he records, or a small working prototype of the core
  piece for high-value, low-competition posts. **Vague posts:** say the most likely reading out loud
  ("I'm assuming you mean X"), show the plan under that reading, then name the 2 or 3 questions whose
  answers would change it; the Loom is shorter (about 2 minutes). Still check with
  `scripts/check_hook_length.py`: the Loom link must sit inside the ~230-char preview.
- Proof opens `I'm the person you're looking for.` (not "I'm the perfect fit for this because...").
- **The proof is a real paragraph in the winners' shape, not a one-liner (Jude, Nov 4 2026: "that's
  not how it was before").** Another agent wrote "For one company, I built a Power Automate flow that
  runs sentiment analysis... Tracking your filings and reported defects in Excel is the same kind of
  work" and he rejected it. The winners do three things: (1) name the system he built and its real
  result, pointing at the Loom ("In the Loom I walk you through an automated follow-up system I built
  for a company chasing unpaid invoices: every 7 days it followed up automatically with a human touch
  until the client responded", Larry; "I've already done this for an SEO agency... roughly 1,000
  decision makers and generated 18 sales opportunities", PNDigital); (2) restate THEIR problem with
  THEIR specifics from the post ("follow up at 10 days, escalate to senior management at 21 days, then
  collect and analyze the responses", Larry); (3) say it is the same logic and what he would build for
  it. 3 to 4 sentences. A generic "same kind of work" bridge is the failure mode.
- **The proof stops at his own build and its result. No "Your project is the same logic applied
  to..." sentence, and no sentence spelling out what he would build for them (Jude, Nov 25 2026,
  SharePoint system job, SUPERSEDES steps (2) and (3) above: "it's like we're assuming what the
  clients want, and we don't know what they want. The goal of the cover letter is to get them to
  message us back").** The proof is now 2 to 3 sentences: similar-systems claim, then the example
  with its real result. Their specifics appear only as the short descriptors in the hook and the
  CTA. Older examples below still show the bridge sentence; do not copy it.
- **Never write "In the Loom I walk you through..." in the proof (Jude, Nov 19 2026, said more than
  once: "I don't like when you say in the Loom, I walk you through").** The hook already points at the
  Loom. Open the proof as: `I'm the person you're looking for. I have experience building similar
  systems with {their stack} for other {their kind of business}. For example, I built {system} for
  {kind of company}: {what it does + real result}.` The Larry quote above is history, not the wording.
- **"A little bit about me" paragraph, always, between the proof and the CTA (Jude, Nov 4 2026: "and
  there was an about me section too").** All three winners (Larry, Axel, PNDigital) carry it with the
  same frame, only the braces change: `A little bit about me: I'm a top-rated AI automation engineer
  with hands-on experience building {3 things matching their job}. I've shipped dozens of
  high-performing systems for {their kind of business}, many of which have scaled to $1M+ in revenue.
  I'm extremely proficient at {their tools and skills}.` (PNDigital's variant: "...AI automation
  engineer and B2B lead generation expert... I've implemented dozens of high-performing lead gen
  campaigns, many of which have helped clients scale to $1M+ in revenue.") The approved Nov 3 examples
  below predate this fix and lack it; add it.
- **CTA part 2 is a MESSAGE ask, not a call ask (Jude, Nov 25 2026, SharePoint system job: "I'm not even
  sure if we should ask for the call right away... the goal is to get them to message us back, say,
  hey, let me shoot this guy a message"; he then said "make it standard").** Part 1 (the context + why
  line) is unchanged. Part 2 is now, verbatim: `If you're still looking for help with this, feel free to send me a message here on Upwork.`
  It matches how his Looms end. The call ask moved to the first follow-up (`upwork-followups`). The
  bullet below is history for part 2 only; examples further down still show older CTAs.
- **CTA is a call ask, two short paragraphs (Jude, Nov 24 2026, SUPERSEDES the Nov 4 "Let me know
  if you're interested in working together. Happy to work on this project or long-term, whatever
  works best for you." CTA; that whole line is gone, "I don't think we should put that line
  there").** Both paragraphs are his exact wording, verbatim apart from the braces (he cut my "with
  timelines"). First the why, naming THEIR thing and THEIR project in their words: `I'd like to get a bit more context about your {their thing}, because that will help me create a detailed step-by-step plan explaining exactly how I would build your {their project}.`
  Then the ask: `Let me know if you're available for a short 10-15 minute call. I can hop on a call today or tomorrow around this time, if that works for you.`
  ("I can hop", not "I can even hop": Jude cut "even" on the ChatGPT agent job, Nov 24 2026, and made it the standard.)
  "Today or tomorrow around this time" is his wording and the one exception to never proposing
  call times; never name a clock time or a slot. It matches the first follow-up in
  `upwork-followups`, so letter and follow-up read as one person. The approved examples below
  still show older CTAs.
- **Long-term paragraph, always, its own paragraph right BEFORE the CTA, VERBATIM (Jude, Nov 24
  2026; he first dictated the idea, then sent this exact wording, which replaced my draft; do not
  reword it):** `Anytime I work with someone here on Upwork, I always aim to build a long-term working relationship. My goal isn't only to crush it on this project for you, but to leave you so satisfied that we keep working together on other projects that can help you make more money or save it.`
- (SUPERSEDED Nov 18 2026) ~~NO success-score PS~~: every letter now ends on `PS: I have 100% Job success score here on Upwork, so you're in safe hands.` (part 6).
- **Close is `Speak soon,` / `Jude` (Jude, Nov 4 2026, SUPERSEDES the Nov 3 `Best,` close).**
- The success-score PS is the ONE PS, and it is the LAST line, after `Jude`. No timezone/hours PS anymore (Nov 18 2026).

Approved example, sent Nov 3 2026 (Zapier HubSpot job, with a doc):

```
Hi Donald. I created a custom Loom video for you about how I would approach your HubSpot and Google Sheets lead automation project: https://www.loom.com/share/aaa75b5fb4224369a45289e8886f0e84

I just wanted to send you this Loom instead of some AI-generated proposal, because I wanted to give you something custom.

Here's a quick document I created that goes into more detail on what I shared in the Loom. It took me a lot of time and research to put together for you, so I'd really encourage you to give it a read: https://docs.google.com/document/d/136fxM1OCdCTLUXHyBJQAcqN_CUam2OMzGNaKGNuiMm8/edit?usp=sharing

I'm the person you're looking for. I've built a similar follow-up system on Make.com that watches a client's Stripe account and follows up with every overdue invoice every seven days, with a different human-sounding message each time, until it's paid. Your lead flow runs on the same logic, and I'm just as comfortable building it in Zapier.

If you're still looking for help with your HubSpot lead automation, send me a message here on Upwork and let's jump on a quick call. Happy to work long-term or just on this project, whatever suits you best.

Best,
Jude

PS: I work US hours, so feel free to message me anytime.
```

Approved example without a doc (NHRI biotech data job, Nov 3 2026; Jude asked mid-draft for "I can
start ASAP", which goes inside the CTA when he asks for it):

```
Hi. I created a custom Loom video for you about your AI and data quality evaluation project: https://www.loom.com/share/10133b958caa49fbaea9aa7561557350

I just wanted to send you this Loom instead of some AI-generated proposal, because I wanted to give you something custom.

I'm the person you're looking for. Before Upwork, I worked as a biotech data analyst at the National Health Research Institutes in Taiwan, where I cleaned up people's genetic data and trained machine learning models to predict cancer, so carefully checking data for errors and inconsistencies was a core part of my day-to-day. Since then, I've been helping companies integrate AI into their workflows as an AI engineer here on Upwork.

If you're still looking for someone detail-oriented for your AI and data evaluation work, send me a message here on Upwork and let's jump on a quick call. I can start ASAP, and I'm happy to work long-term or just on this project, whatever suits you best.

Best,
Jude

PS: I typically work EST hours, so feel free to message me anytime.
```

Hook variant Jude set the same day (Tom, AI technical support job): `Hi Tom. I created a custom Loom
video for you about your ongoing AI technical support project: {LOOM}`. No name in the post means
`Hi there.` (Jude, Dec 1 2026: "start with Hi there not just Hi"; the bare `Hi.` is retired). Keep the proof to one or two sentences; he cut a "The part I want you to pay attention to in
the Loom is..." paragraph out of the Tom letter, so no extra paragraph between proof and CTA.

**OUTPUT THE LETTER AND NOTHING ELSE (Jude, Sep 8 2026, after having to ask five times in one
session: "I always tell you that").** No job-post summary, no client-quality read, no budget or
connects analysis, no "three things worth noting", no explanation of why a proof phrase was
chosen, before or after the letter. He asks when he wants that. Deliver the letter text alone.
This overrides the instinct to be helpful with context: the context IS the noise.
**The letter goes in ONE fenced ```text block so he can copy it with the block's copy button, and
NOTHING else goes inside or before it (Jude, Nov 17 2026, SUPERSEDES the Nov 5 plain-text rule: "make
the cover letter something that's copy and pastable. I can just click a button to copy it. Only the
cover letter").** The Nov 5 backtick complaint came from hand-selecting fenced text; the copy button
copies only the contents. **Never put a note, warning or "one thing to check" line ABOVE the letter
(Jude, same day, angry: if he copies the whole reply, the note ships to the client).** Any note (a Loom
vs claims-bank conflict, a missing fact) goes AFTER the closed block, short, or is skipped. Same for
screening answers: one fenced block per answer, notes after.


Jude's actual sending habit. On the Hani trading/agentic-AI job he took the full long-form
letter below, cut roughly 80% of it, and sent this shape instead, then asked for it as a
template. **Use this by default.** The long form is now the exception, not the rule.

Template lives at `templates/short_letter.txt`. These parts, nothing else (1b only when a doc ships):

1. **Hook**, same rules as the long form (the word `custom`, the Loom link inside Upwork's
   ~230 character preview, checked with `scripts/check_hook_length.py`). Two phrasings:
   - `Hi {Name}. I created a custom Loom video for you about your {specific project descriptor} project: {LOOM}`
     (Jude, Nov 24 2026, ChatGPT agent job: he cut "how I would approach" from the hook and made this the standard. Older examples in this file still show the longer wording.)
   - `Hi {Name}. I created a custom Loom video for you, showing an example of {what it shows}: {LOOM}`
   **Default to the first, with the client's own project descriptor in it (Jude, Sep 9 2026).**
   He picked it on the Hani job even though that Loom was mostly a portfolio walkthrough, and on
   the freight quoting job he corrected an example-phrasing hook twice: first to the approach
   phrasing, then again to add the descriptor ("your freight quoting workflow project", not the
   bare "your project" the template shows). Jude's Looms almost always open by naming the
   client's project before showing proof, so the approach phrasing is accurate. Only use the
   example phrasing when the video genuinely never addresses their project, and raise it once
   rather than swapping silently.
   **Loom that demos one specific system (Jude, Nov 5 2026, DTC AI Integrator job, Meta ad spy agent
   Loom):** `Hi {Name}. I created a custom Loom video for you for this {system shown, e.g. Facebook ad
   spy agent} that I think you'll absolutely love: {LOOM}` (115 chars before the link, passes).
   **SUPERSEDED Nov 4 2026 (AI search visibility app + SEO job): even on a showcase Loom, use
   `Hi {Name}. I created a custom Loom video for your {client's project, paraphrased} project: {LOOM}`.**
   I gave that job's showcase Loom the showcase hook below and Jude rewrote it to this shape
   ("Hi. I created a custom Loom video for your AI search visibility app and SEO project: ...").
   **Old rule, kept for history: a showcase Loom gets the showcase hook (Jude, Nov 3 2026, Emanuel AI Shopify job).** When the
   video says it is there to "show you some real live examples" and walks through past builds
   without an approach for theirs, he wants:
   `Hi {Name}. I recorded a custom Loom video for you to show you some {client's own category} I've built before: {LOOM}`
   (sent as "...some AI-powered ecommerce applications I've built before"). I had defaulted to the
   approach phrasing on that Loom and he swapped it.
   **Third phrasing, the exact-match hook (Jude, Sep 11 2026, jewelry/Loupe Factory Shopify agent
   job). When Jude has built the client's exact system before and the Loom walks through that
   build, lead the hook with the proof, not with the video:**
   `Hi {Name}. I've built this exact system before for another {client type}, so here's a custom Loom with a free walkthrough of it: {LOOM}`
   He rewrote the approach-phrasing hook into this himself on that job, after saying up front
   "we can lead with the fact that I have built this exact system before". Two things carry over:
   the word `custom` still appears, and `free walkthrough` is his framing (same reciprocity play as
   the free-audit doc line). When this hook is used, the experience line below must NOT repeat
   "I've built this exact system before", open it on what the system actually does instead.
1a. **Custom line, always, its own paragraph straight after the hook (Jude, Nov 3 2026, added it to
   two letters in a row):**
   `I wanted to send you this Loom and give you something custom, instead of some AI-generated proposal.`
   (Jude, Nov 30 2026, Power Apps job: reworded from "I just wanted to send you this Loom instead of some AI-generated
   proposal, because I wanted to give you something custom", "I don't like the way it sounds". The examples above
   still show the old wording; use this one.)
   (Emanuel variant he also approved: "I just wanted to send you something custom instead of another
   AI-generated proposal, as I'm sure you've been getting a lot of those recently.") A doc line, when
   one ships, follows it.
1b. **Doc line, whenever a proposal doc ships: RIGHT AFTER THE HOOK (Jude, Oct 27 2026,
   LawNeeds job: "the document should be a little bit upward", i.e. straight after the Loom).** Its
   own paragraph, verbatim (Jude, Oct 30 2026, law firm AI agents job, SUPERSEDES the "free audit
   document, showing {...}. Completely free, no strings attached" line):
   `Here's a quick document I created that goes into more detail on what I shared in the Loom. It took me a lot of time and research to put together for you, so I'd really encourage you to give it a read: {DOC LINK}`
   **The link is the share link, `https://docs.google.com/document/d/<ID>/edit?usp=sharing`,
   never the `...?usp=drivesdk` URL `proposal_doc.py` prints (Jude, Nov 3 2026: "why don't you
   used a share link").** Both open for anyone because the driver sets anyone-with-link reader,
   but the drivesdk one looks like an internal edit link; the winning Larry letter used `usp=sharing`.
   **Do not summarize the doc's contents, stats or findings in this line.** On that job I packed it
   with a study stat, both agents and the ethics traps; he cut all of it back to the line above. The
   Loom already sells the doc, so the letter just points at it.
   **Never write "It's my thank you for opening my proposal and watching the video"** (the Oct 12
   wording; Jude, Oct 27 2026: "I don't like when you say it's my thank you").
1c. **Attachment line, whenever mockup screens ship as Upwork attachments (Jude, Nov 5 2026, Evans
   Shoes Retail Express + Claude reporting job).** Same slot as the doc line (its own paragraph
   straight after the custom line; after the doc line if both ship). His brief: say they're examples
   of reports and dashboards he could build, that they took a lot of time and care, that he researched
   the company (their locations etc.), and that he encourages them to look. Sent wording:
   `I've also attached some screenshots of reports and dashboards I could build for you. They took me a lot of time and care to create, and I even researched your company so they're set up around your own store locations. I'd really encourage you to take a look. I do believe you'll find them valuable.`
   Swap "your own store locations" for whatever company detail the screens really use. He said "live
   examples"; the letter drops "live" because the screens are labelled concept mockups with sample
   data, and "live" would contradict that. Build the screens from the JD's own report list, put real
   company facts on them (their store names from their site), mark every figure "Sample data", and
   save the PNGs to `~/Downloads` for him to attach.
2. **One experience line: the similar project he built (Jude, Oct 12 2026, now the default).**
   His words: "I believe I'm a good fit for this job because I worked on a similar project
   before", plus "a little bit of line about what the project was, what the company was, what
   you did for them." Shape, one or two sentences:
   `I'm the perfect fit for this because I've built a similar {system} before: for {Company}, a {what they are}, I built {what it does}. {One clause tying it to their job.}`
   **SUPERSEDED Nov 3 2026: open with `I'm the person you're looking for.` then one or two sentences
   of proof in their problem's terms** (see the CURRENT FORMAT block). The proof-selection rules
   below still apply.
   **Opener is "I'm the perfect fit for this", never "I believe I'm a good fit"** (Jude, Oct 27 2026,
   LawNeeds Pinecone job: "don't say I believe I'm a good fit. Say I am the perfect fit for this").
   Company names follow the claims bank's own rules (EMRG Media by name; Grenke only for
   Australian clients; a demo build with no client stays unnamed).
   **Boat in Paris is never named in a letter (Jude, Oct 30 2026, Aerovect ML ops job).** Cite it as
   "an AI RAG assistant" (never "chatbot") built for a tour company, and lead with the cash it
   collected on its own: 11 paid bookings, EUR 6,055 (recount per the claims bank before quoting).
   Never its test count, stack or architecture: "no one cares about these automated tests, they
   care about cash collected from the bot."
   **But it is NOT the default proof (Jude, Oct 30 2026, law firm AI agents job: "Why do you always
   mention Boat in Paris? I don't think Boat in Paris is the good thing to mention here").** Use it
   only on booking, travel, payments-in-chat or customer-assistant jobs. When the client is in a
   vertical Jude has served, lead with that vertical instead: on the law firm job he wanted "I have
   experience helping companies in the legal sector automate their workflows with AI", then the law
   firm CRM (intake, clients, cases, tasks, hearings; hearing reminders, overdue-task alerts,
   signed intake becomes a client record) and how it was integrated with AI.
   **Only proof that matches the job's actual work, never an off-topic metric (Jude, Oct 29 2026,
   robot-training video/sensor QC pipeline job).** He rejected leading with the Meta ad-spy agent
   and its "20 hours a week to 10 minutes" number as "irrelevant", even though the Loom showed it.
   On data/vision/video-pipeline jobs, open on the NHRI biotech role (claims bank), tied to the part
   of the job it really fits (e.g. calibrating checks against human labels), never pitched as model
   training when the post says "no ML". Then proof he personally built: the AI video clipper, and
   Boat in Paris as a solo, live production system. Never the coaching/consulting video work, since
   posts that screen for "personally built and run, not only contributed" filter exactly that out.
   No ad-agent name and no ad metric. The older
   domain-range line below is the fallback for a job with no single close match:
   `I have direct experience with these types of {DOMAIN} projects, from {PROOF_ONE} to {PROOF_TWO}, so I should be able to handle your project straightforwardly.`
   - `{DOMAIN}` is lifted from the client's own words in the post ("trading and agent AI").
   - `{PROOF_ONE}` and `{PROOF_TWO}` are two real, contrasting claims-bank assets written as
     generic capability phrases, no links and no client names ("custom-coded decentralized
     exchange platforms" to "AI investment analysis workflows"). The plural is deliberate.
   - This single line replaces the long form's credibility, technical insight, "a little bit
     about me" and free next step paragraphs. Do not smuggle any of them back in. (The CTA
     came back as its own line, part 3d, on Oct 27 2026.)
3. **(Removed Nov 3 2026.)** The "Below are a few samples of recent reviews... I can provide dozens of
   additional examples upon request" line is gone (Jude, Emanuel AI Shopify job: "They rarely ask,
   so please remove this section"). The experience line is followed directly by the GitHub line.
3b. **GitHub line: include it when relevant (Jude, Nov 20 2026: "we should add the Github line from
   now on if relevant", SUPERSEDES the Nov 3 default-OFF rule).** Trigger: the Propulse French
   Next.js + Supabase post said applications without a link to code would not be read, and the letter
   shipped without one because the line was only offered in a note after the block. "Relevant" (my
   reading, not his words): the post asks for a GitHub, repo, PR or code sample, or the job is a
   hands-on coding role (full-stack, SaaS, backend). Leave it off no-code, automation-platform,
   GTM and consulting letters. Put it IN the letter, never as an optional note. One line, its own
   paragraph, after the "A little bit about me" paragraph and before the long-term line:
   `You can also see more of my code on my GitHub: https://github.com/JRJthegreat`
   (French letters: `Vous pouvez aussi voir mon code sur mon GitHub : https://github.com/JRJthegreat`)
   History: on Nov 3 2026 he cut it from two letters, once on a post that asked for a GitHub profile
   ("I don't think it's useful here"), so if he cuts it again on a job, don't argue.
3c. **(Moved, see 1b.)** The free-audit line used to sit here, after the GitHub line.
3d. **CTA, always (Jude, Oct 27 2026: "There needs to be a CTA. Message me.").** Its own paragraph,
   after the experience line and before the PS (Nov 3 2026 wording, Jude settled it out loud on the
   Emanuel job: they message first, and the message leads to a call, "The CTA should be a call").
   Name THEIR thing in the CTA, never a bare "this"; he rewrote it that way on both letters that day:
   `If you're still looking for help with your {their thing, e.g. AI voice agent}, reply back to me here on Upwork and let's jump on a quick call. I'd love to help.`
   (or `...someone with experience building {their category}, send me a message here on Upwork and let's jump on a quick call. I'd love to help.`)
   **SUPERSEDED Nov 24 2026 (see the CURRENT FORMAT block): the CTA is now the two-paragraph call ask (context + why, then "Let me know if you're available for a short 10-15 minute call..."). The Nov 4 "Let me know if you're interested in working together..." CTA and the Nov 3 one below are both retired:** **`send me a message here on Upwork and let's jump on a
   quick call. Happy to work long-term or just on this project, whatever suits you best.`** (see the
   CURRENT FORMAT block at the top of this section).
4. **(Removed Nov 3 2026.)** No success-score PS. None of the winning letters had it.
5. **Close: `Speak soon,` / `Jude` (Nov 4 2026, supersedes the Nov 3 `Best,` close).**
6. **(RETIRED Dec 18 2026: no PS at all, see the top of the short form section.) US-hours PS, EVERY letter, the ONE PS and the LAST line, after `Jude` (Jude, Dec 9 2026: "now
   we need to change the PS line to the fact that I work US hours", SUPERSEDES the success-score PS
   below), verbatim:** `PS: I typically work US hours, so feel free to message me anytime.`
   French letters: `PS : Je travaille généralement aux heures américaines, n'hésitez donc pas à m'écrire à tout moment.`
   **Non-US clients get the hours line for THEIR region (Jude, Dec 10 2026, Ascend Skin job, client in France: "that
   client is not from the US").** Europe (incl. UK): `PS: I'm usually available around Europe hours, so feel free to message
   me anytime.` (true: his 3PM Taiwan start is 8AM Paris). Canada: `PS: I typically work Eastern time, so feel free to
   message me anytime.` Read the country off the `find_jobs` result (timezone field as a fallback).
   History, retired Dec 9 2026: **Success-score PS, EVERY letter, the ONE PS and the LAST line, after `Jude` (Jude, Nov 18 2026:
   "remove the timezone line from now on", SUPERSEDES the hours PS below and the Nov 3 "no
   success-score PS" rule), verbatim:**
   `PS: I have 100% Job Success Score here on Upwork, so you're in safe hands.`
   (Jude, Dec 1 2026, angry: "remove the top 3% freelancers... I told you to remove that line". The Nov 30 top 3% version is RETIRED; never put top 3% or Top Rated Plus in the PS, French letters included: `PS : J'ai un Job Success Score de 100 % ici sur Upwork, vous êtes donc entre de bonnes mains.`)
   **(Retired Nov 18 2026, kept for history) Hours PS, US / Canada / Europe clients only: the ONE PS and the LAST line, after `Jude`.
   Wording by client COUNTRY, not timezone (Jude, Nov 5 2026, DTC AI Integrator job, SUPERSEDES the
   Nov 3 PST/EST split):**
   - United States (any state): `PS: I typically work US hours, so feel free to message me anytime.`
   - Canada: `PS: I typically work Eastern time, so feel free to message me anytime.`
   - Europe (incl. UK): `PS: I'm usually available around Europe hours, so feel free to message me anytime.`
   Read the country off `clientCompanyPublic.country` in the `find_jobs` result (the timezone field
   is unreliable: two US clients on Nov 4 showed America/Sao_Paulo). APAC and other clients get no
   PS at all. Never two PS lines.

**"We decide what to send" (Jude, Sep 8 2026).** A job post's own instructions do not drive the
letter. The Hani post demanded an attached brief and carried two screening questions, and the
sent letter answered neither. Drop that kind of requirement silently. **Do not append a note
about it under the letter either (Jude, Nov 2 2026, AI customer support job: "Do not add notes in
the cover letter section I am about to copy and send").** He knows the post's asks; a trailing
"Note: the post also asks..." line lands in what he copies. Never let it grow the letter or hold
up sending.

**Still binding in the short form:** no em or en dashes, contractions throughout, the hook
character budget, claims-bank-only proof, the French-client rule, never promising guaranteed
financial returns, and the `.tmp/` cleanup rule.

## Long form structure (RETIRED Oct 12 2026, kept for history only)

Do not use this, including for letters that carry a proposal doc: Jude rejected four of these
on Oct 12 2026 as "way too long", and the doc link now rides in the short form's part 3c. The
reasoning below (hook budget, free-audit framing, claims rules) still informs the short form.

The order below is exact:

1. **Required keyword/phrase, if the post buries one.** Goes on its own line, above
   everything else, including the hook.
2. **Hook (first line, the whole game). Two variants, pick by what the Loom actually shows
   (Jude, Aug 2026, corrected the single-template version below for being forced when the
   video isn't literally the client's own project):**
   - **The Loom is genuinely about their project/approach:**
     `Hi [Name]. I created a custom Loom video for your [specific project descriptor] project: [LOOM LINK]`
   - **The Loom shows a relevant example or demo (e.g. a system built for a different company,
     a portfolio piece), not literally the client's own project:**
     `Hi [Name]. I created a custom Loom video for you, showing an example of [specific descriptor]: [LOOM LINK]`
     Do not force the first variant's "for your ... project" phrasing onto a video that is
     actually a proof example, it reads as inaccurate the moment the client watches it.
   - Name only if known, otherwise just `Hi.`
   - The descriptor must be specific and lifted from the client's own language in the post
     (e.g. "peptide ordering and fulfillment system," "GoHighLevel customer lifecycle,"
     "Stripe payment reminder") or, for the example variant, name what the Loom concretely
     shows (e.g. "an AI sales feedback automation"). Never generic jargon like "automation
     project."
   - The word **custom** always appears.
   - **Character budget, non-negotiable:** Upwork's preview shows only the first ~230
     characters. Everything before the Loom URL must be under ~170 characters so the full URL
     is visible and clickable in the preview. Check with `scripts/check_hook_length.py` before
     handing the letter back (see below).
   - Never bury the Loom link below other text.
3. **Proposal doc line, only if a doc link was given. Default framing (Jude, Aug 15 2026,
   supersedes the two-variant rule below as the default): the doc is a FREE AUDIT.** The doc
   is now built to carry this framing (see `upwork-proposal`: audit language in the title and
   the researched technical-flags section as the audit's core), and the letter line sells it
   as something free, custom, and worth reading, a reciprocity play in Jude's words ("that
   guy gave me something free"). Shape, close to his own phrasing:
   `I also took the time to create a free audit for you, outlining exactly [what it flags in their specific stack]. I wrote this custom for you and it took real time to put together, so I'd really encourage you to give it a read. Here's the link: [DOC LINK]`
   The framing must stay honest: only call it an audit when the doc actually contains
   researched, client-specific findings (the `upwork-proposal` flow produces these by
   default). If a doc somehow ships without any audit substance, fall back to the older
   two-variant rule below.
   **Older two-variant rule (now the fallback). The dividing line is NOT
   "does the doc contain real research", it is whether the doc explains something the client
   already saw demoed in the Loom, versus something genuinely new beyond it (Jude, Aug 2026,
   corrected a first attempt at this rule that used "research-driven vs portfolio roundup" as
   the split; the sales-coaching doc had real research and tradeoffs in it and he still picked
   the simple variant, because the doc was elaborating on the exact system already shown in the
   video):**
   - **The doc goes deeper on something the Loom already demoed or walked through** (the most
     common case when Jude shows a system in the video and the doc is its detailed written
     companion, even if that doc contains genuine analysis, tradeoffs, or a real technical
     finding): the simpler
     `I also have a Google Doc that outlines in detail [what it covers, tied to what the Loom showed]. Here's the link: [DOC LINK]`
   - **The doc contains something the client has not seen or heard yet**, because it is
     client-specific analysis the Loom did not cover (e.g. a real platform/API constraint about
     the client's own stack that only appears in the doc, like the Halaxy paid-API-add-on
     discovery, where the Loom pointed at the doc without restating the finding):
     `I also took the time to create a custom proposal outlining exactly how I'd [do the thing]. Here's the link: [DOC LINK]`
     followed by
     `I wrote this myself and it took real time and research, so I'd really encourage you to give it a read.`
   - Do not claim "real time and research" for a doc that is really just the written version of
     what the client already watched, that oversells it and reads as templated once they notice.
4. **Credibility paragraph.** Named clients plus concrete results, tight. Do not re-explain
   how the systems work, the Loom already does that; if a system explanation runs three
   sentences, cut it to one. Pull claims **only** from the claims bank below, never invent a
   client, number, or result.
5. **Technical insight paragraph, when applicable.** This is Jude's biggest differentiator on
   complex jobs: name a real constraint or gotcha about the client's specific stack, stated
   directly with the tradeoff. Style reference: "Kajabi's API doesn't expose email analytics,"
   "QuickBooks gives card balances but not credit limits," "Make bills per operation so n8n is
   cheaper at scale," "WhatsApp Business API requires a dedicated number." Skip this paragraph
   entirely if there's no genuine finding for this job; do not force one.
6. **"A little bit about me" paragraph, always this exact shape:**
   `A little bit about me: I'm a top-rated AI automation engineer with hands-on experience building [3-4 relevant things]. I've shipped dozens of high-performing systems for [relevant client type], many of which have scaled to $1M+ in revenue. I'm extremely proficient at [4-6 relevant tools/skills].`
7. **One specific free next step, tied to the job.** A single sentence offering something
   concrete you can send before they commit (a data model, an entity diagram, a permission
   checklist), framed so it is theirs whoever they hire. **Do not open this with "Let me know
   if you're interested in working together"** (Jude, Aug 27 2026: "I don't like this"). The
   interest line moved to step 9, where it doubles as the CTA.
8. **Social proof line.**
   `Below are a few samples of recent reviews from clients and systems I've created. I can provide dozens of additional examples upon request.`
   Keep `dozens`. Jude approved this exact wording, and a bigger number reads as a boast.
9. **Interest plus CTA, in this position.** Jude dictated the order (Aug 27 2026): social proof
   line first, then this.
   `I'd love to help you build your [their thing, in their own words]. Let me know if you're open to a quick chat.`
   **This asks for a chat on purpose, and it does NOT violate the reply-only rule.** That rule
   (`feedback_low_friction_ask`) governs COLD outreach and proposal docs, where a call ask is
   friction against someone who never asked to hear from you. An Upwork client who posted a job
   is already planning to interview candidates, so offering a chat matches what they expect.
   Do not "correct" this back to a reply-only CTA.
10. **Sign-off.** `Best,` / `Jude`
    A bare `Jude` is right here: his Upwork **display name is now Jude** (changed Aug 2026), so
    the letter matches the profile the client is reading it on. Do not expand it to
    the full name (since Dec 1 2026 the proposal DOC signs plain `Jude` too). This
    is a real exception to `feedback_upwork_byline`, recorded there too.
    Also drop the old `Looking forward to connecting!` line: it is redundant next to the chat
    CTA in step 9.
11. **PS, always the last line.** `PS: I work US hours, feel free to message me anytime.` Swap
    for a timezone-overlap line instead if the client is in Australia, Hong Kong, Japan,
    Singapore, or New Zealand (e.g. "PS: I'm in a similar timezone to you, so overlap won't be
    an issue.").

## Claims bank

Pull every credibility-paragraph and technical-insight claim from the
`reference_upwork_proposal_claims_bank` memory. It holds, among others: Grenke Australia
(outbound pipeline, AUD 800K pipeline value, 25,000+ companies classified), EMRG Media (NYC
events, GoHighLevel stack, Speed to Lead system, 40% revenue increase), HiveIQ (SaaS platform,
lead AI engineer, built on Supabase, founder testimonial), cold email campaign results (61
conversations / 58% positive reply rate in logistics, 18 conversations selling SEO to $1M+
companies, 54 conversations in 2 weeks for hotels), a Meta Ad Library / Facebook Ad Spy scraper
for a California ecommerce brand (cut competitor research from 20 hours/week to 10 minutes), a
Monday.com CRM for a law firm (GraphQL API), invoice automation (QuickBooks for a Florida
plumbing company, PDF.co plus Airtable parser for a New Jersey manufacturer, a Stripe overdue
invoice chase system), an AI resume generator plus job application system, custom scrapers
(Google Maps via Apify, Instagram, LinkedIn Sales Navigator), his personal Claude Code AI
operating system with a multi-agent setup and custom skills (this repo), and name-drop-only
mentions of a blockchain decentralized exchange, an AI hedge fund, and a stock analysis app.
**Never invent a client, number, or result beyond what is in that memory.** If nothing in the
bank fits the job, keep the credibility paragraph general instead of stretching a claim to fit.

The bank also holds proof-asset **links**, not just claims: the HiveIQ founder testimonial
YouTube link (https://youtu.be/gwt_qoaR6d0) and Jude's GitHub (https://github.com/JRJthegreat)
are both on file there. When the Loom promises either link "in my cover letter", include the
actual URL in the letter (Aug 2026 miss: a letter shipped saying "you'll find it in my
portfolio" when the YouTube link was sitting in the bank). And apply the bank's audience and
framing rules, not just its facts: Grenke is named for Australian-market clients only
(anonymous "equipment finance company" otherwise), and HiveIQ is always "lead AI engineer"
with "we", never a solo end-to-end build claim.

## Hard rules

- **No dashes of any kind, em or en.** Commas, parentheses, or restructure the sentence.
- **Contractions always** (I'm, I've, you're). It should read like a person talking, not a
  corporate template.
- **Never over-explain the systems.** The Loom carries the detail.
- **Screening questions Upwork asks in separate fields do NOT go in the letter body.** If the
  post has them, ask Jude whether he wants them folded in anyway before doing so.
- **French-speaking clients (Quebec, France, etc.):** write the WHOLE letter in French, every
  paragraph, including the about-me (Jude, Nov 25 2026, AI API integration job: "make sure it is
  completely french"; SUPERSEDES the old rule that kept "A little bit about me" in English). The
  about-me opens `Un petit mot sur moi : je suis un ingénieur en automatisation IA classé Top Rated,
  avec une expérience concrète dans {3 choses}. J'ai livré des dizaines de systèmes performants pour
  {leur type d'entreprise}, dont beaucoup ont atteint plus d'un million de dollars de chiffre
  d'affaires. Je maîtrise parfaitement {leurs outils}.` Job titles go in French too ("ingénieur IA
  principal", not "lead AI engineer"). Only product names and Upwork's own labels (Top Rated, Job
  Success Score, Loom, GitHub) stay as they are.
- **Never promise guaranteed financial returns** on trading or investment jobs.
- **Invite replies and any other pre-contract ROOM message never name a messaging or social
  platform (Nov 23 2026, Bryan S. invite: three versions blocked).** Upwork's notice: "We didn't
  send this message because it includes a reference to another messaging platform." The letter
  named X, Telegram, Instagram, TikTok and Shorts as the client's own publishing targets; a version
  with no YouTube or GitHub link was still blocked, so the names are the trigger, not the links.
  Write "your website, your social channels and your messaging channel" instead. The block is
  shown only to the sender, and blocked messages are missing from `get_messages`. Never obfuscate
  a name to get past the filter; repeated blocks put the account at risk. A youtu.be link in a
  proposal-form cover letter was delivered fine (MLT, Nov 20 2026).
- **Match technical depth to the client.** Technical posts get technical depth, non-technical
  posts get plain language.

## Output format

Clean, copy-pasteable text. **No commentary before or after, ever, unless Jude explicitly asks
for it.** See the hard rule at the top of the short form section: this is the single most
repeated correction in this skill's history. If something required is missing, above all the
Loom link or the Loom transcript/notes, ask before writing anything.

**No job link under the letter (Jude, Oct 28 2026: "remove the job link when you are giving me
the cover letter to copy").** Use the job URL to pull the post (`find_jobs` action=`get`), but
never echo a trailing `Job: <url>` line after the letter; it gets in the way of copying. The
`upwork-proposal` echo rule covers doc handoffs only.

## Character budget check

```bash
python3 .claude/skills/upwork-cover-letter/scripts/check_hook_length.py \
  "Hi Ronald. I created a custom Loom video for your secure pet ID tag activation flow project: https://www.loom.com/share/abc123def456"
```

Reports the character count before the URL (target under ~170) and the total through the end
of the URL (target under ~230, Upwork's real preview cutoff). Run this on the hook line before
handing the letter back; tighten the descriptor if it fails.

## Cleanup (Aug 2026, Jude)

`.tmp/cover_letter_<slug>.txt` piled up badly before this rule: dozens of old letters sat
there indefinitely. Once Jude confirms in chat that a letter was sent or is otherwise done
with (not before, and don't assume silence means done), delete its `.tmp/` file(s) for that
job right away, in the same turn. Do not proactively bulk-delete older `cover_letter_*.txt`
files from earlier sessions without asking first, since their sent/unsent status is unknown.

## Related

- `upwork-proposal`: the Google Doc attachment for bigger jobs, and the skill's own house
  style (no em dashes, Bricolage Grotesque, reply framing) that this one shares.
- `reference_upwork_proposal_claims_bank` memory: the source of truth for every credibility
  claim.
- `feedback_upwork_cover_letters_unused` memory: why the old hand-authored-per-job cover
  letters got replaced by this skill.
- `templates/short_letter.txt`: the short-form template, the default shape for a letter that
  ships on its own.
