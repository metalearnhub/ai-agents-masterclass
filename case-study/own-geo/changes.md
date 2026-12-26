# Own-site GEO: change log

Each change is dated so it can be re-measured against the baseline (baseline-2026-12-26.md).

## 2026-12-26: ai-chatbot-cost title and description

Why: Search Console (Oct 12 to Dec 24) showed 861 impressions and 0 clicks at an average position of 9.4. The top queries were "chatbot software pricing" (429 impressions), "chatbot software cost" (114), "ai chatbot pricing" (36) and "ai chatbot cost" (18). The old title didn't use the words people searched for.

- Old title: AI Chatbot Cost for Small Business (2026) | Dijae Dadula
- New title: Chatbot Software Pricing (2026): What an AI Chatbot Costs
- Old description: What an AI chatbot really costs in 2026: the five cost lines, about $0.0013 per AI reply, Botcake, ManyChat and GoHighLevel plans, and a monthly calculator.
- New description: Chatbot software pricing for 2026: Botcake, ManyChat and GoHighLevel plans compared, the real cost per AI reply (about $0.0013) and a free cost calculator.
- Also updated: BlogPosting JSON-LD description, og:description, twitter:description. H1 and body unchanged.
- Published, and checked live with a cache-buster. Reindexing requested in Search Console URL Inspection on 2026-12-26.
- Re-measure: CTR and clicks for this page and these four queries, 28 days after 2026-12-27.

## 2026-12-26: ai-chatbot-philippines (service page) title and description

Why: 119 impressions, 1 click, average position 23.7. Its queries overlap with ai-chatbot-platforms-philippines (309 impressions, position 20.1). Both pages show for "chatbot philippines", "chatbot developer in the philippines" and "chatbots philippines", so they compete with each other. The service page should own the searches that show hiring intent. The platforms post keeps the comparison searches.

- Old title: AI Chatbot Philippines: Done-for-You Builds | Dijae Dadula
- New title: Chatbot Philippines: AI Chatbot Developer for Business
- Old description: Done-for-you AI chatbots in the Philippines for Messenger, Instagram and websites: what is included, six project stages, cost lines and a launch checklist.
- New description: Hire an AI chatbot developer in the Philippines: done-for-you chatbots for Messenger, Instagram and websites, with stages, costs and a launch checklist.
- Also updated: Service JSON-LD description, og:description, twitter:description. H1 and body unchanged.
- Published and checked live. Reindexing requested 2026-12-26.
- Expectation: at position 20 or lower, a title change mostly helps CTR, not rank. Moving to page 1 needs internal links and outside mentions (the profile and entity steps).

## Finding: ird.dijaedadula.com impressions are off-target

161 impressions, 0 clicks, position 6.9, but 110 of them come from the queries "ird" (100) and "itd" (10). Those people are looking for other organizations called IRD. A new title won't turn them into clients, so no change. Brand-plus-service searches are the target instead.

## Finding: deep-ranked pages need content and links, not titles

lead-response-time (372 impressions, position 64.8), ai-automation-philippines (238, position 45.1) and chatbot-roi-metrics (58, position 60.4) are too deep in the results for a title to matter. They need internal links from strong pages, outside mentions, and to be reworked to answer the query directly.

## 2026-12-26: entity page /about and profile-link fixes

- New page www.dijaedadula.com/about (Webcake f40d4eb0-20a2-4e32-91e6-b36f7a432004): answer-first bio, at-a-glance facts, milestones 2016 to 2020, how I work, honest limitation, profile links, FAQ. Schema: ProfilePage with Person (@id home#person) and sameAs LinkedIn, YouTube, Threads, IRD; FAQPage; BreadcrumbList.
- The old /about page (2024, still listing Chatrace and ChatbotBuilder) moved to /about-2024 to free the URL. Page 6e1f4075-79ba-4f7f-911d-6c70e5089842, content kept.
- Found: threads.com/@dijaedadula doesn't exist (Threads error page). The real profile is threads.com/@chatengr. It was in every post footer and every post's author schema.
- Fixed: make_post.py author sameAs (now LinkedIn, YouTube, Threads @chatengr, IRD, /about) and template footer, so all new posts are correct.
- Fixed on /home: Person schema html-box (h_ld01) sameAs, plus an About link in the footer (t_0105).
- Still open: /home head-code schema (bhet) and the footer and author schema on roughly 80 older posts still link @dijaedadula. These need a batch update.
- Re-measure: brand query "dijae dadula" (7 impressions at position 1.0 in the baseline) and whether AI assistants describe Dijae consistently.

## 2026-12-26: sitewide footer fix (Threads link + About link)

- Patched the footer on 82 live pages, plus /about: Threads now links threads.com/@chatengr (the old @dijaedadula link went to a "page not found" screen), and every footer now has an About link to /about. Page list: footer-batch-2026-12-26.txt.
- Verified by fetching all 84 live pages: 0 links to @dijaedadula remain, and every page links /about.
- Template footer (template/live_src.json) updated, so new posts inherit it.
- Still open: the author schema inside each older post's head code still lists @dijaedadula in sameAs. The visible links, /home's Person block and /about are correct. Fixing the head code needs a full-source update per page, so it will happen as each post is next edited.

## 2026-12-26: /transparency hidden (business registration page)

- At the owner's request, the /transparency page content was replaced with a "Page not available" notice, set to noindex, nofollow, and its schema and description removed.
- Removed every link to it: footers on all pages, the /home footer, the /sitemap page entry, sitemap.xml, the post template. Retired tools/footer_link.py.
- Requested removal from Google Search (Removals tool).

- 2026-12-26: Transparency footer link removed from all 79 posts (t_2152 / footer ids) and republished. Live scan of 85 URLs: 0 links to /transparency, 0 registration-seal text. /transparency now a noindex placeholder; Search Console removal submitted.
