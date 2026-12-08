# DESIGN-LOG: devhub-format

Run: **Full**, **Adaptive** (a documentation site serving developers), cost **lean** (3 seats, one agent per seat, small model, one WHOLE round, fixes measured). Date 2026-12-07. Bound: the owner asked for a nice site and a push to main, with no panel size named; the run is lean and bounded to one round.

## 1. Traversal Plan

Brief: turn the empty `autheo-os/devhub-format` repo into the deployment guide for the DevHub static format (fluid.json, vercel.json, build process, deploy and custom domains), modelled on `autheo-dev-docs`, which deploys without problems.

Tooling inventory: graph/diagram tooling none used (Mermaid text only); agents used for the panel (3 seats, haiku-class); measurement by script and by the browser pane; `check_floor.py` could not run (its `measure.py` is absent), so the Mobile Floor was measured by hand in the browser. Design pack: none fits (`shell-session` is the nearest; palette derived instead).

Seed (labels copied from the anchor graph):
- Stance: *Make It Bigger (Paula Scher)*
- Rules: *Grid Systems in Graphic Design (Josef Müller-Brockmann)*, *Gestalt Principles of Perception (Wertheimer, Koffka, Köhler)*
- Breaker: *Making and Breaking the Grid (Timothy Samara)*
- Counterpoint (dotted edge from Scher): *The Vignelli Canon (Massimo Vignelli)*

Chain: Scher (the file tree set at headline size) → [grounds] Müller-Brockmann (one column, a strict grid of five rows) → Gestalt (a colour per file role groups the parts) → Samara (the tree rows break the page grid: names at 2rem in the hero) ⇢ Vignelli (restraint: the doc pages keep a plain 46rem measure).

Site plan (multi-page): Home (hero tree), Layout, vercel.json, fluid.json, Build, Deploy (with custom-domain screenshot), Checklist. Shared navigation. Not single-page: seven topics.

Palette (source: the colours a terminal and git use for file roles). Hues: index blue `#79c0ff`/`#0b61b8`, vercel.json amber `#e3b341`/`#8a5a00`, fluid.json violet `#d2a8ff`/`#7b3fc4`, `_src` cyan `#39c5cf`/`#0a7480`, `site` green `#56d364`/`#1a7f37`, signal red `#ff7b72`/`#b42318`. Measured (`_src/palette.py`, asserted at build): min contrast 7.51 (dark) and 4.66 (light); min pairwise ΔE76 35.7 (dark) and 41.9 (light). Meaning never rests on hue alone: each role also has its file name.

Frontier (initial): hero tree; per-page role washes; code blocks; deploy screenshot; checker; template.

## 2. Decision Records

### M1: Hero as the repository tree (BREAK)
Depends on: none. Anchors: Stance Make It Bigger | Rule Grid Systems | Breaker Making and Breaking the Grid | Counterpoint The Vignelli Canon (dotted from Scher).
Intent: the five parts of the format are the whole subject, so the hero is the tree itself, each row a mark (colour), a figure (the file name at headline size) and a link, summarising every topic.
Formal argument: claim, the tree is the signature visual; grounds, five roles, five pages; warrant, Scher: scale makes the idea the page.
Alternatives rejected: a diagram of the deploy pipeline (no per-page link); six equal cards (not a form).
Consequence: file names are large and mono; rows must reflow at 375 px.
Fence: the grid rule exists for legibility; the rows keep an even rhythm.
Advanced pole: a repo tree as the hero (Scher). Acceptable pole: it is the layout a developer already reads (Vignelli restraint on the doc pages).

### M2: Colour per file role, git/terminal palette (KEEP-THE-RULE)
Depends on: M1. Anchors: Gestalt. Role colour appears in the tree, the nav underline and the page band, so a visitor knows which part they are in. Alternatives rejected: one accent; brand green only.

### M3: Checker and template (KEEP-THE-RULE)
Depends on: none. The format is only a format if it can be checked. `tools/check_format.py` encodes it; `_src/build.py` runs it and fails the build. Residual diff: the checker's first draft failed two real repos (redirect form `dist/index.html`; root-absolute links); both rules were loosened after reading autheo-dev-docs (inert/regression classification: false failure, fixed).

### M4: Mobile tightening (KEEP-THE-RULE)
Depends on: M1. Measured before: hero tree bottom edge y=809 of 812 at 375 px (3 px margin). Changed: nav 13 px, hero padding, row min-height. After: bottom edge y=720.

## 3. Panel Reports

### Panel, WHOLE, round R1 (artifact: site/*.html, rendered at 375x812 and 1280x800)
| Critic | Anchor used | Observed in the work | Verdict | Requested change |
|---|---|---|---|---|
| Usability (Krug) | Don't Make Me Think | home hero names the subject and five links; site/ row led to deploy steps; two different checker command layouts | OBJECT | link site/ to its own section; one checker command; define DevHub, Shadw, Vercel under the hero |
| Provocateur (Debord) | Society of the Spectacle | hero is a checkable claim; several deploy-page sentences lacked a source | OBJECT | remove or soften unsourced claims |
| Evidence (Cairo) | Cairo, The Truthful Art | code samples equal autheo-dev-docs files; checker looser than the prose | OBJECT | tighten favicon check; state root-only scope; soften "identical" |

Seat count 3 (lean). Seats file: krug, debord, cairo (panel directory in the scratchpad). All three filed on first attempt.

#### Resolutions, round R1
| Seat | Finding | Resolution |
|---|---|---|
| Krug: site/ row links to deploy steps | ADAPT (M5): new section layout.html#served |
| Krug: two checker command layouts | ADAPT (M5): one form, `python tools/check_format.py <path>` from a clone |
| Krug: DevHub, Shadw, Vercel undefined | ADAPT (M5): one line under the hero |
| Krug + Debord: "with no change" on Shadw and Vercel | ADAPT (M5): reworded to what this repo does |
| Debord: "a run of the dashboard" | ADAPT (M5): removed (the screenshot was the owner's, not a run) |
| Debord: "also reachable at couchflare.com" | OVERRULE (premise refuted: HTTP 200 on 2026-12-07, and the existing deck uses it) |
| Debord: "writes are opt-in" | OVERRULE (premise refuted: stated in the MCP tool notes in the earlier deck, "writes are off until you turn them on") |
| Debord + Cairo: autheo-mcp-site row | OVERRULE (premise refuted: its fluid.json is on disk, static_dir "site") |
| Debord: "many projects" | ADAPT (M5): "our static sites" |
| Debord: "registry outage" overclaim | ADAPT (M5): narrowed to the host having no package install |
| Debord + Cairo: Fluid, couchflare.app, strict-route wording | ADAPT (M5): marked as owner description or as seen on Shadw |
| Debord: "checker fails on them" | OVERRULE (premise refuted: failing fixture with builds, catch-all rewrite and src/dest routes failed 3 of 11 checks); text now says root vercel.json |
| Cairo: favicon check weaker than prose | ADAPT (M5): checker requires an icon link to favicon.svg, and warns on the root redirect |
| Cairo: reference repo warns on absolute links | ADAPT (M5): page says Next exports use root-absolute links, checker only warns |
| Cairo: "everything else identical" | ADAPT (M5): vercelignore differences stated |

### M5: Round-1 resolutions (KEEP-THE-RULE)
Applied and re-measured, not re-judged (lean bound). Residual diff: hero tree bottom edge 773 of 812 at 375 px and 654 of 800 at 1280 px (both inside); no sideways scroll at 375 on 7 pages; checker 0 failures on this repo, the template, autheo-dev-docs and one older Shadw site; the favicon rule newly warns on the older site's root redirect (intended).

## 4. Frontier, Anchor Ledger, Compliance

Frontier: M1 to M5 TAKEN. OPEN and DEFERRED: a second WHOLE round to judge M5 (lean bound; resume with `full`); the Mobile Floor script `check_floor.py` (its measure.py is absent; measured by hand); a light-scheme screenshot sweep of all pages; live check on dev.autheo.com that a deploy of this repo works (not run: owner ships).

| Anchor | Role | Status | Note |
|---|---|---|---|
| Make It Bigger (Scher) | Stance | KEEP | survived: "hero is a brochure" (Debord): it is a claim, five checkable parts |
| Grid Systems (Müller-Brockmann) | Rule | KEEP | one column, five equal rows |
| Gestalt Principles | Rule | KEEP | role colour repeats in tree, nav and band |
| Making and Breaking the Grid (Samara) | Breaker | KEEP | oversized mono names break the page rhythm |
| The Vignelli Canon | Counterpoint | applied | doc pages stay plain |

Stop conditions (bounded run): S1 met for taken moves, deferred items logged. S2 NOT met (one round, three OBJECTs resolved but not re-judged). S3 NOT met. S4: the ambition push on the hero (names at 2rem) is measured by the hero fitting at both sizes; no separate escalation. S5 met. Run is incomplete under the lean bound; resume with a full round.

Compliance: tooling inventory done; mode Adaptive stated; Panel seated by hand (picker not run) with reasons; run type Full; Mobile Floor measured by hand at 375 x 812 (script unavailable); Shadw and Vercel files present and checked by the build; palette derived and measured; landing leads with the tree, complete at 1280 x 800 and 375 x 812; BREAK taken (M1); records written; run not yet in the ledger.

Double loop: the criterion held; the panel failed in one way: small-model seats cannot read files outside the paths given, so two premises (autheo-mcp-site, the couchflare.com check) were wrong. Amendment: give evidence seats a file list that includes every repository a claim cites.
