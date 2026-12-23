# Daily blog post runbook: www.dijaedadula.com

One run = write, publish and verify ONE new blog post for Dijae Dadula, then update the blog list, the /sitemap page, sitemap.xml and the content checklist. Work unattended: do not ask questions; make the reasonable call and note it in the final report.

## 0. Setup
```bash
git clone --branch blog-autopilot https://github.com/metalearnhub/ai-agents-masterclass kit && cd kit
(cd tools && npm install --no-audit --no-fund)   # playwright + fonts for height measurement (Chromium is preinstalled; do NOT run "playwright install")
python3 tools/checklist.py next
```
- If it prints `{"none":true}`: every post that needs no screen recording is done. Do NOT write anything. Report: "Queue empty: the remaining posts need Dijae's screen recordings (list them from the checklist)". Stop.
- Otherwise that row is today's post (Working title, Main search target, Funnel stage, Why it wins). Today's date = Asia/Manila date.
- Webcake tools (mcp__Webcake__*), PayMeGPT tools (mcp__MC__*) load through ToolSearch.

## 1. Fixed facts
- Webcake organization_id **93230**. Domain **www.dijaedadula.com**.
- Blog list page id `51cab93b-210b-4516-aa6f-f7f94c533eb6` (path `blog`). Sitemap page id `e103c11c-eedf-40ff-802c-bc35bc7e6d81` (path `sitemap`).
- Affiliate links (add `rel='sponsored nofollow'`): Botcake `https://www.dijaedadula.com/botcake`, Pancake `https://www.dijaedadula.com/pancake`, ManyChat `https://manychat.partnerlinks.io/rozuomtj4677`, GoHighLevel `https://www.gohighlevel.com/?fp_ref=dijae-044b83`.
- Pancake coupon **CHAMP20**: 20% off all Pancake plans plus 30 days free, for new Pancake customers or a new billing account only. Always state the condition.
- Booking CTA: `https://www.dijaedadula.com/book` ("Book a free AI Automation Blueprint call"). Newsletter: `https://grow.dijaedadula.com/newsletter`.
- Existing posts for internal links: every `<loc>` in `sitemap.xml`. Link 2-4 relevant ones in the body and 3 in "Keep reading".
- The validator warning "settings.bhet has a <style> with UNSCOPED selector(s) ... .dd-article" is a known false positive (all rules are scoped to the article wrapper). Ignore it.

## 2. Voice and content rules (read VOICE_dijae.md fully)
- **English only**. No Tagalog/Taglish anywhere, including sample customer messages.
- Senior authority, almost 9 years in the field. Plain, direct, practical. No hype.
- **Never invent first-person practices, numbers, client names or client stories.** Use recommendations ("I recommend", "My rule") and clearly labelled illustrative examples ("Every figure below is an illustrative example").
- Every post has: a `Dijae's rule` callout, a PM or QA element (success metric, test checklist, acceptance criteria or failure modes), and one sentence starting "An honest limitation:".
- Facts about the world (prices, rules, platform features, statistics) must be researched with WebSearch/WebFetch today and cited in References. If you cannot verify a number, leave it out.
- Vendor docs: never write "according to the documentation". State the fact, then "For reference, check the documentation <a href='SPECIFIC PAGE'>here</a>."
- Length 1,300-2,200 words. 5-8 H2 sections + FAQ (3-5 questions).

## 3. Write `posts/<slug>/article.html`
Read `context/README.md` first. On Fridays and Tuesdays also follow NEWSLETTER.md. On Mondays also follow SOCIAL.md. Copy the structure of `examples/c_src.html` (best reference) and `examples/a_src.html`, `examples/b_src.html`. Order:
1. `<div class="dd-article">` wrapper
2. `<!--COVER-->` (replaced by the cover image)
3. 2 intro paragraphs (problem, who it is for, what they will get)
4. `dd-tldr` box, `dd-toc` nav with anchor links
5. H2 sections with `id`s. Use the components: `dd-note` (with `<span class="dd-note-label">Dijae's rule</span>`), `dd-warn`, `dd-table-wrap` tables, `dd-code` copy blocks (`<div class="dd-code"><button class="dd-copy" type="button">Copy</button><pre><code>...</code></pre></div>`), numbered steps.
6. **At least 2 inline SVG figures** (diagram, chart, flow or comparison). Build them like `examples/svgs_examples.py` (viewBox width 640, classes svg-k/svg-t/svg-s/svg-o/svg-w/svg-ws, colors #007a66 teal, #5b9e90, #e8f4f1, #c2410c orange, #fff4ec, #f6f8fa background, `<title>` + `<desc>` for accessibility, unique ids per figure). Caption: `<figcaption><b>Figure N.</b> ...</figcaption>` (auto-numbered). Render each SVG to PNG with Playwright and LOOK at it: no overlapping or clipped text.
7. `<h2 id="faq">Frequently asked questions</h2>` then `<h3>Q</h3>\n<p>A</p>` pairs (this exact shape feeds the FAQ schema)
8. `dd-cta` box (affiliate links where relevant + booking link), `<h2>References</h2>` `<ol class="dd-refs">`, `<h2>Keep reading</h2>` `<ul class="dd-more">` ending with "See all posts on the blog".
Use normal double quotes in your HTML; the build converts everything to the quote-free format Webcake needs.

## 4. Cover image
- `mcp__MC__generate_image`, model `gpt-image-2.5-flare`, aspect 16:9. Dark theme (STYLES.md, Nov 11 2026): matte black-to-graphite-grey gradient background (#0a0b0c to #1f2224), flat matte finish, no gloss or glow, mostly black and grey objects with green (#3fbfa6) accents only, no orange, friendly rounded objects (chat bubbles, robots, calendars, charts, price tags) that show the topic, NO text or letters in the image.
- Re-host with `mcp__Webcake__upload_images` (pass the generated https URL) and use the returned statics.pancake.vn URL. Look at the image (render_preview url) before using it.

## 5. `posts/<slug>/meta.json`
```json
{"slug":"kebab-case-slug","cat":"<one of: AI agents and workflows | CRM and automation that sells | Monetize your skills with AI | AI quality and evaluation | Your career in the AI era | Trends, tools and stories>",
 "short":"Breadcrumb name","h1":"Full title","dek":"One or two sentence subtitle",
 "seo":"SEO title, 60 chars max incl. | Dijae Dadula","desc":"Meta description 120-160 chars: benefit first, keyword early, soft CTA","kw":"comma, separated, keywords, Dijae Dadula",
 "cover":"https://statics.pancake.vn/...","cover_alt":"Specific, searchable description of the 16:9 1536x864 cover (also used for og:image:alt, twitter:image:alt and the ImageObject caption)","date":"YYYY-MM-DD"}
```
Slug: short, keyword-first, not already in sitemap.xml.

## 6. Build and create
```bash
python3 tools/make_post.py posts/<slug>     # writes source.json + geometry.json, prints geometry
```
- `mcp__Webcake__create_page` with name `Blog Post - <short> (www /<slug>)`, organization_id 93230, dry_run false, source = contents of `posts/<slug>/source.json`. Save the page_id into `posts/<slug>/page.json`.
- `mcp__Webcake__publish_page` page_id, custom_domain `www.dijaedadula.com`, custom_path `<slug>`, dry_run false.

## 7. Verify live (mandatory)
- `render_preview` url `https://www.dijaedadula.com/<slug>?v=1` full_page true, width 1280, then width 420. Each result says where the JPG was saved.
- `python3 tools/gap.py <jpg> 1280` (and 420). Then `python3 tools/crop.py <jpg> bottom.png` and Read the PNG.
- Correct: the article ends (Keep reading list) and there is ~110-150px (desktop) / ~90-120px (mobile) of space before "Get one practical idea like this every week".
- Too much space: reduce. Overlap (article text running into the newsletter box): increase by the overlap plus 130. Patch with:
  `patch_page(page_id, dry_run=false, patches=[{"op":"update","id":"eb_2120","styles":{"desktop":{"height":DH},"mobile":{"height":MH}}},{"op":"update","id":"h_css2121","styles":{"desktop":{"top":eb_top_d+DH+47},"mobile":{"top":eb_top_m+MH+39}}},{"op":"update","id":"sec_2108","styles":{"desktop":{"height":eb_top_d+DH+57},"mobile":{"height":eb_top_m+MH+49}}}])`
  (eb_top values are in geometry.json), re-publish with the same domain and path, re-render with a new `?v=` and re-check. Max 3 rounds.
- Also look at the top of the page (H1, dek, byline, cover) and at least two figures.

## 8. Blog list, home page "Latest from the blog", sitemap, checklist
```bash
# get_page(51cab93b-...) -> the result file path (or save the JSON) then:
python3 tools/blog_patch.py <get_page_result.json> <slug> "<H1>" "<one-sentence blurb>"
# patch_page(blog id, patches=blog_patch.json contents, dry_run=false); publish_page(custom_domain www.dijaedadula.com, custom_path blog)
# get_page(e103c11c-...) then:
python3 tools/sitemap_patch.py <get_page_result.json> "<group>" <slug> "<short title>" "<short blurb>" <date>
# groups: "AI agents and chatbots" | "Sales and lead automation" | "Case studies" | "Careers and income in the AI era"
# patch_page(sitemap id, ...); publish_page(custom_path sitemap)
# get_page(e4442f32-e964-4556-9573-02beece9a76e) (/home, saved to a file) then:
python3 tools/home_patch.py <get_page_result_file> <slug> "<H1>"
# patch_page(home id, patches=home_patch.json contents, dry_run=false); publish_page(custom_domain www.dijaedadula.com, custom_path home)
python3 tools/checklist.py publish "<tab>" <#> https://www.dijaedadula.com/<slug> <date>
```

## 9. Save state (mandatory, or tomorrow's run repeats this post)
```bash
git add -A && git commit -m "Publish <slug>" && git push origin blog-autopilot
```
Do not commit node_modules (it is in .gitignore).

## 10. Report to Dijae (SendUserMessage, then final reply)
Short, English: post title + live URL, what visuals it has, any judgment calls, anything that failed. Send the updated `checklist/Blog content checklist.xlsx` and `sitemap.xml` with SendUserFile. If something blocked publishing, say exactly what and leave the checklist row as Planned.

## Site-wide CTA rule (Oct 2026)
- The top-navigation button on every page says **Subscribe** and links to `https://grow.dijaedadula.com/newsletter` (the post template already does this). Never change it back to "Book a call".
- /home hero and closing CTA = "Join the free weekly newsletter". Footers keep their "Book a call" link. Posts about services may still link /book in the body and CTA box.

## 11. Public-content rules
Read CONFIDENTIALITY.md before writing. Run the private zero-hit scan on the final HTML before create_page and again before every publish.

## 12. Vendor changelogs are a required source (Dijae, Oct 25 2026)
Every post that mentions one of these platforms must check its changelog in the same run, cite it in References as a strong primary source, and link it with "For reference, check the changelog here." Changelog entries override older marketing or pricing pages; state the date of the latest entry you saw.
- ChatbotBuilder AI: https://www.chatbotbuilder.ai/log
- Chatrace: https://feedback.chatrace.com/changelog
- PayMeGPT: https://paymegpt.com/changelog (JavaScript-rendered: if WebFetch returns no entries, open it in a browser tool; if it still cannot be read, say so in the report and do not state PayMeGPT features as current)
Add new vendor changelogs here when Dijae provides them.

## 13. /blog list (card grid)
- Source of truth: pages/blog/list.json (newest first). After each new post: `python3 tools/blog_list.py <slug> "<H1>" "<blurb>"` (or `tools/blog_patch.py`, same args) → writes pages/blog/list.html and blog_patch.json.
- Apply blog_patch.json with patch_page (page 51cab93b-…, dry_run false), publish custom_path blog, render at 1280 and 420 and check the gap above the "New posts every week" line.
- Heights: headless measure + per-post padding (2.3px desktop, 7.8px mobile per card) because the live render runs taller. Check the gap above "New posts every week" after every update.
- Mobile header shows Home (n_0207) next to Subscribe.

## 14. Platform recommendations for MCP, RAG and AI agents (Dijae, Oct 27 2026)
- PayMeGPT is THE recommendation for powering and building with MCP and RAG (full agents: knowledge files, instructions from a live Google Doc, guardrails, AI Functions incl. Google Sheets data, multi-model, and its own MCP server at https://paymegpt.com/mcp for Claude/ChatGPT). Say it plainly as Dijae's recommendation.
- Botcake AI = simple RAG (Messenger + Pancake). Chatrace and ChatbotBuilder AI = minor alternatives for chatbot-first builds; mention them briefly, never as the lead.
- Learn and cite from the PayMeGPT YouTube channel: https://www.youtube.com/@PAYMEGPT (e.g. MCP with ChatGPT and Claude: https://www.youtube.com/watch?v=8IpTTydDlGc). Also link the changelog (section 12). Only state PayMeGPT features verified in the same run (YouTube, changelog, or the PayMeGPT MCP tool descriptions).
- Teach the real workflow: what Dijae and Claude do together with Claude + PayMeGPT (rules in GitHub files, Claude builds through MCP, PayMeGPT for images, newsletter, Facebook scheduling and verification, welcome flows, content scan, live checks). Reference walkthrough: mcp-ai-agent-business-tools#this-site.

## 15. Link old posts to new ones (internal links, Oct 27 2026)
- Done once for all posts on Oct 27 (tools/interlink/: parse.py reads get_page files, build.py holds the topic map M and writes plan.json).
- Two layouts exist:
  - Old template (text-block posts): append `<b><a ...>Title</a></b><br><br>` entries to the "Keep reading" text-block just before "See all posts on the blog", grow that block and its section by the added height. Only shift elements whose top is BELOW the list (the CHAMP20 coupon box c_xx90 and the disclosed job-roles boxes t_x970/t_x971 sit above it; never move them).
  - New template (eb_2120 article): add an editor-blog element `eb_newg` ("New guides on this topic" box, Inter inline styles) at top = eb_top + eb_height + 10, height measured with tools/measure_list.js (#bl), then h_css2121 top = block bottom + 47 (mobile +39) and sec_2108 height = block bottom + 57 (mobile +49). If eb_newg already exists, update its html instead of adding a second one.
- After every new post: add a link to it from the 2-3 most related older posts this way, publish each with its own custom_path, and spot-check one per layout at 420 and 1280.
- Shortcut (Oct 29 2026): `python3 tools/interlink/add_link.py <new-slug> "<H1>" <get_page files of 2-3 related posts>` writes tools/interlink/ops.json with ready patch_page ops for both layouts (old: Keep reading list; new: eb_newg box). Publish each page with its own custom_path.

## 16. Three blog styles (Dijae, Nov 1 2026)
Before writing, run `python3 tools/style_next.py` and follow STYLES.md for that style (A Field Guide, B Executive Brief, C Story Explainer): writing order, components, diagram look, caption word (Figure / Exhibit / Sketch) and cover prompt. Put `"style"` in meta.json. make_post.py adds the style CSS and checks the wrapper class. Report which style each post used.

## 17. Current models only (Dijae, Nov 2 2026)
- Any post that names AI models must use the NEWEST generation on the provider's live pricing or models page, opened in that run. Read the whole page (WebFetch with offset for long pages) and lead with the newest model, not the first one you see.
- Note scheduled price changes and retirements with dates. Platform model lists (Botcake, Pancake, ManyChat) change too: say "check the model list in your AI settings" instead of naming old versions.

## 18. Reuse verified research (Dijae, Nov 3 2026)
- Before researching a platform rule, grep posts/*/article.html and context/ for it (e.g. `grep -ril "message tag" posts context`). Earlier posts may already cite the primary source; reuse it and re-check that source for changes.
- Platform rules (Meta messaging windows, tags, utility and marketing messages, policy) must come from Meta's own pages: developers.facebook.com/documentation/... and the Messenger Platform changelog. Third-party summaries only as secondary sources. Facts are in context/META_MESSAGING_2026.md.

## 19. GEO and human-expert data series (Dijae, Nov 14 2026)
- The calendar alternates regular posts with a GEO series (getting a business recommended when people ask ChatGPT and other AI assistants) and adds a human-expert data series (how AI companies invest in domain experts to improve models). Order and rules: SCHEDULE.md.
- GEO posts: cite each AI vendor's own docs and the GEO research paper, date every fact, never promise rankings or guaranteed recommendations.
- Human-expert data posts: public facts only, general industry framing, never first person, never name or describe any private engagement. Run the confidentiality scan as always; it applies to these posts with no exceptions.

## 20. GEO standards for every post (Nov 14 2026)
Read GEO.md before writing. Every new post follows its "Standards for every new post" list (answer-first opening, question-style H2s, dated and sourced facts, FAQ block). make_post.py now adds Dijae's profile links to the author schema. First Monday of each month: run the GEO.md monthly check and report the result.

## 21. Keyword, SERP and AI-answer research BEFORE writing (Dijae, Nov 22 2026)
Work as SEO, GEO, copywriter, CMO and product manager. No post is written until `posts/<slug>/brief.md` exists. Steps:
1. **Keyword set.** From the checklist's "Main search target", list 1 primary keyword and 3-6 variants (question forms, "for small business", "Philippines", "vs", "cost", "how to"). Run WebSearch on the primary and at least 2 variants (send them in one turn).
2. **SERP read.** For the primary query, record the top 8 results: domain, page type (guide, listicle, tool, vendor page, forum), angle, freshness (year in title), and whether a big-authority site owns it (Ahrefs, Semrush, HubSpot, Search Engine Land, Neil Patel, vendors). Note the questions the results answer and the ones they skip.
3. **Trend signal.** If Claude in Chrome is connected, open Google Trends (trends.google.com/trends/explore?q=<primary>&geo=PH, then worldwide, past 12 months) and note direction (rising, flat, falling) and the top related queries. If the browser is offline, say "Trends not checked (browser offline)" in the brief; never invent trend numbers.
4. **Own data.** If the browser is connected, check Google Search Console (Performance, last 3 months, query contains the primary term) and Bing Webmaster Tools for impressions on related queries. Use real numbers only.
5. **AI-answer check (GEO).** Ask the primary question in ChatGPT search or Perplexity when the browser is available; note which sources are cited. Otherwise skip and say so.
6. **Decide (PM call).** Pick: search intent (informational, commercial, transactional), the winnable angle (the gap the top results leave: local Philippines/SEA, small-business cost, step-by-step setup, first-party docs, a checklist), the H1 and SEO title built around the primary keyword, 4-6 question H2s taken from real queries, and internal links. If big-authority sites own the head term, target the long-tail variant in the title and keep the head term in H2s and body.
7. **Acceptance criteria** in the brief: primary keyword in title, H1, first 100 words, one H2 and the meta description; every variant used at least once naturally; answer-first opening; FAQ from real questions; one asset the top results lack (calculator, checklist, template, diagram).
8. Report the brief summary (primary keyword, intent, top competitors, chosen gap, trend status) in the daily report and email.
Brief template: `templates/brief.md`.

## 22. Independent review agent before publishing (Dijae, Nov 22 2026)
After make_post.py and before create_page, spawn ONE fresh review agent (Agent tool, general-purpose, run_in_background false) that has not seen the writing. Give it: posts/<slug>/brief.md, posts/<slug>/article.html, meta.json, VOICE_dijae.md, CONFIDENTIALITY.md, STYLES.md and RUNBOOK sections 2, 20 and 21. It reviews as SEO lead, GEO lead, conversion copywriter, CMO and product manager and returns a scored verdict:
- SEO: primary keyword placement per the brief's acceptance criteria, title <=60, meta 120-160, H2s match real queries, internal links.
- GEO: answer-first opening, quotable dated facts with sources, FAQ shape, no unsupported claims.
- Copy and brand: Dijae's voice, English only, no hype, no invented stories or numbers, clear CTA, Dijae's rule, honest limitation.
- PM/QA: acceptance criteria met, one unique asset, figures readable, every statistic traceable to a cited source.
- Confidentiality: the zero-hit scan terms.
Verdict = APPROVE or FIX (with a numbered list of required edits). Apply every required edit, rebuild, and re-run the review once if anything substantive changed. Publish only on APPROVE. Put the verdict and the edits made in the daily report.

## 23. Webcake organization (Nov 26 2026)
The Webcake connector no longer auto-selects the organization. Pass `organization_id: "93230"` (Chatbot Authority) on EVERY Webcake call (get_page, patch_page, publish_page, update_page, create_page, upload_images), even though some tool schemas do not list it; the server accepts it. Without it every call fails with "organization_required".

## 24. Content bank lives in the CRM (Nov 26 2026)
The content bank moved into the CRM: repo metalearnhub/dijae-cv-landing, folder `crm/content-bank/` (local `/home/claude/cvl/crm/content-bank/`), live at https://crm.dijaedadula.com/crm/content-bank/app. Old `/assets/content-bank/*` links redirect there. Write posts.json, images and posters ONLY under `crm/content-bank/`; never recreate `assets/content-bank/`. Image URLs: `https://crm.dijaedadula.com/crm/content-bank/<file>`.
The content bank now has a Blog tab (the content calendar). After every checklist change (publish or new rows) run `python3 tools/calendar_bank.py` and commit+push cvl.

## Pending (Dec 23 catch-up)
- /blog list page not yet patched with the Dec 23 catch-up posts. The next run's blog_list.py output (blog_patch.json) contains every post in pages/blog/list.json, so applying it brings /blog fully up to date. /home and /sitemap were updated through sops-first-ai-ready-processes; later catch-up posts (from google-ai-overviews-local-business on) still need adding to /home and /sitemap.
