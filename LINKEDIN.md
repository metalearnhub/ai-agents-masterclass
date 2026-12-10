# LinkedIn system (content bank)

- Content bank: https://paymegpt.com/p/TE836bKrZ (PayMeGPT page 8185, passcode 1023). The PayMeGPT page is a small shell; the app UI is `metalearnhub/dijae-cv-landing/crm/content-bank/app.html` and the posts are `.../posts.json`. To change the UI or add posts, edit those files and push. Never edit the PayMeGPT page unless the shell itself must change.
- Two images per post: `image` (diagram, 1080x1350 PNG in the repo) and `art` (AI illustration, flat vector, mostly black and grey objects with green #3fbfa6 accents only, on a matte black-to-graphite gradient background #0a0b0c to #1f2224, no orange, no gloss or glow, no text, generated with mcp__MC__generate_image gpt-image-2.5-flare 3:4, hosted on paymegpt.com). The page overlays `artTitle` + pillar + DIJAE DADULA on the art in the browser and downloads it as `artFile`.
- Dark theme from Nov 11 2026 (STYLES.md): the `image` diagrams are dark matte gradient cards with white text, and the page overlays the pillar (green, 800), white `artTitle` in Inter 900 and a white-outline DIJAE DADULA pill on dark art. Older posts carry `"theme":"light"` in posts.json and keep the cream overlay.
- Four images per post from p09 (Nov 12 2026) onward: `image` (light diagram), `art` (light creative), `image3` (dark diagram, `<stem>-dark.png`, rendered by dijae-cv-landing crm/content-bank/src/render_dark.py) and `art2` (dark creative art, black/grey with green accents, no text, top 40% empty). The app shows tabs Diagram / Creative / Dark diagram / Dark creative. Every new post gets all four; past posts stay with two.
- Two text versions per post (`post` and `post2`, optional `comment2`): same verified facts, different hook and angle, for reposting or recycling later. Verification is tracked per version (`p05` and `p05#2`); a post counts as Verified once either version is posted, and shows "1 of 2" until both are.
- Cadence: Tuesday and Thursday mornings Manila time. One hook line, short lines, one closing question, 3 hashtags, under 1,300 characters. Links only in the first comment.
- Every LinkedIn post points to a LIVE blog post in its first comment. Only link URLs listed in sitemap.xml.
- Confidentiality: zero-hit scan for the private-engagement terms listed in the private project instructions before publishing.
- Stats must come from a primary source opened in the session. HBR 2011 speed-to-lead figures are paywalled: cite only its conclusion.

## Photo creatives (Dijae, Dec 10 2026)
Besides the diagram and illustration creatives, each new post gets a `photo` (Pexels stock photo with a real person, 1080x1350, re-hosted on Webcake's CDN so the /px/ proxy can export it) and an `artSub` subtitle (one short line). The content bank app draws four layouts in the browser from photostyles.js, all keeping the pillar label, the `artTitle` title, the subtitle and the DIJAE DADULA pill: Spotlight (full-bleed photo, green bar), Split (photo top, dark panel), Frame (title top, framed photo), Circle (photo in a green ring). Rotate layouts across posts; never the same layout two posts in a row. Photos are toned down (slight grayscale, darker) to stay on the dark theme. Never use a photo of a known public figure or a photo with a prominent third-party brand.

## Format rotation (Dijae, Dec 10 2026)
Same voice (calm, enterprise, plain English), but every post uses a different structure, tone and ending so the feed never looks repetitive. Never use the same format twice in a row; record it in posts.json as `"format"`.
1. Contrarian take: one bold claim, 3 short paragraphs defending it, no list. Ends on a statement.
2. Mini case: "Imagine a ..." story in 5-6 lines, then the lesson. Open with "Imagine ..." so it reads as a scenario; no extra label line, no invented clients or numbers. Every post must be copy-paste ready: no brackets, notes or placeholders.
3. Before / After: two short labelled blocks (what most do vs what works). Ends on the principle.
4. Myth vs Reality: three Myth/Reality pairs, then one closing line.
5. The one question: one diagnostic question for owners, why it matters, the answer pattern. Ends by handing the question back.
6. Dialogue: owner question in quotes, short back-and-forth answers. Ends on a reframe.
7. Numbered playbook: 1-2-3-4 steps (replaces the old arrow list; use at most 1 in 6 posts). Ends with "Save this ..." or a statement.
8. Data point: one statistic from a source opened in the same session, with the source in the first comment, then what it means for a small business.
Endings rotate: question, statement, choice, "save this". Do not end every post with a question. Same hard rules: under 1,300 characters, 3 hashtags, links only in the first comment, confidentiality scan.

## Calendar

| # | Date | Pillar | Hook | Blog post (first comment) | Matching upcoming blog (autopilot) |
|---|---|---|---|---|---|
| 01 | 2026-10-15 | Development | An AI agent is software. Ship it like software. | /dont-automate-chaos |  |
| 02 | 2026-10-20 | Optimization | Change one thing. Then measure. | /how-to-test-an-ai-chatbot |  |
| 03 | 2026-10-22 | Review & audit | If an agent acted, you should be able to see why. | /what-is-an-ai-agent |  |
| 04 | 2026-10-27 | AI training, explained | "Training an AI" rarely means building a model from scratch. | (sources only) |  |
| 05 | 2026-10-29 | Lead response | The first reply wins more deals than the best reply. | /automate-lead-follow-up | Why Your Business Is Losing Customers in Messenger |
| 06 | 2026-11-03 | Cost control | Ask what your AI costs per resolved conversation. | /chatbot-roi-metrics | How Much Does an AI Chatbot Really Cost |
| 07 | 2026-11-05 | Human handoff | Customers don't hate AI. They hate being trapped by it. | /qualify-leads-messenger-automatically | When Should an AI Chatbot Hand Off to a Human? |
| 08 | 2026-11-10 | Instructions | Your AI agent is only as good as its instructions. | /ai-agent-instructions-template | How to Make Your Chatbot Sound Human |
| 09 | 2026-11-12 | Integrations · MCP | A chatbot answers. An agent acts. MCP is how it acts. | /what-is-mcp | Build an AI Agent That Uses Your Business Tools With MCP |
| 10 | 2026-11-17 | Process first | AI doesn't fix a broken process. It runs it faster. | /dont-automate-chaos |  |
| 11 | 2026-11-19 | Accountability | Your chatbot speaks for your business. Legally, too. | /how-to-test-an-ai-chatbot |  |
| 12 | 2026-11-24 | Pricing | Clients don't buy a chatbot. They buy what changes after it's live. | /price-ai-automation-services |  |
| 13 | 2026-11-26 | Client system | Get clients without living on social media. | /get-more-clients-with-ai | How to Turn Blog and Search Traffic Into Automated Chat Leads |
| 14 | 2026-12-01 | Assistive AI | Assist first. Automate second. | /what-is-an-ai-agent |  |
| 15 | 2026-12-03 | AI search | Write the answer first. Then the explanation. | /what-is-generative-engine-optimization | checklist #53 |
| 16 | 2026-12-08 | Lead response | Every inquiry deserves a next step. | /lead-response-time | checklist #31 |
| 17 | 2026-12-10 | Follow-up | Silence isn't a no. | /automate-lead-follow-up | checklist #34 |
| 18 | 2026-12-15 | Process first | Write the SOP before you write the prompt. | /dont-automate-chaos | checklist #37 |
| 19 | 2026-12-17 | Knowledge | Your best people are your agent's best teachers. | /ai-agent-knowledge-base | checklist #64 |
| 20 | 2026-12-22 | Development | Automate the boring, frequent work first. | /assist-first-automate-second | checklist #40 |
| 21 | 2026-12-24 | Optimization | Peak season tests your chatbot more than any demo. | /how-to-test-an-ai-chatbot | checklist #44 |
| 22 | 2026-12-29 | Review & audit | Hire the AI builder who asks the most questions. | /ai-agent-brief | checklist #36 |
| 23 | 2026-12-31 | Review & audit | Before you add more AI next year, review what you already run. | /ai-agent-monitoring-weekly-review | checklist #49 |
| 24 | 2027-01-05 | Cost control | It's not chatbot or virtual assistant. It's chatbot and virtual assistant. | /ai-chatbot-cost | checklist #67 |
| 25 | 2027-01-07 | Human handoff | Automate the answer. Keep the relationship human. | /ai-chatbot-human-handoff | checklist #70 |
| 26 | 2027-01-12 | AI training, explained | A benchmark score is not a job interview. | /human-feedback-ai-training | checklist #73 |
| 27 | 2027-01-14 | Pricing | How you pay for an AI agent shapes what you get from it. | /ai-model-choice-agent-costs | checklist #76 |
| 28 | 2027-01-19 | Integrations | Pick the automation tool your team can maintain, not just the cheapest one. | /mcp-ai-agent-business-tools | checklist #78 |
| 29 | 2027-01-21 | Governance | Your team may already be using AI tools. Write the rules down. | /prompt-injection-business-owners | checklist #83 |

Entries 15-29 carry `upcomingBlog` (checklist #) in posts.json; generator: dijae-cv-landing crm/content-bank/src/batch_p15.py.
When an upcoming blog post goes live, swap or add its URL in that LinkedIn post's first comment (posts.json) before the LinkedIn date.

Status: #01 posted and verified 2026-10-15.

## Public-content rules
Follow CONFIDENTIALITY.md. The "AI training explained" pillar uses public research only, with citations, and never first person.

## Content bank sync (Oct 25 2026)
- Verifications and the profile ID now sync across devices. Store: Supabase project qbubwemdvwflxvxwesrl, tables cb_state (row id "dijae") and cb_keys (hashed key), edge function `content-bank` (actions get / set / del / merge / me).
- The sync key lives only in the PayMeGPT shell (page 8185, behind the passcode gate), never in a public repo. The app (dijae-cv-landing/crm/content-bank/app.html) reads window.CB_SYNC_KEY and remembers it in the browser.
- On first load a browser uploads any verifications it had saved locally (merge never overwrites the shared copy). Each browser refreshes every 20 seconds and when the tab regains focus.
