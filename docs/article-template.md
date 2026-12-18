---
# Article template (news, launches, weekly and reviews)
# Copy to src/content/news/<slug>.md. The file name becomes the URL /news/<slug>/.
# Page layout: breadcrumb → badges → headline → deck (description) → byline (author, date,
# updated, reading time, share) → cover → [Verdict box for reviews] → Key takeaways → body
# → [Pros & cons for reviews] → Sources → tags | sidebar: At a glance, Tools in this story,
# More from region | Related stories.
# Rules: see EDITORIAL.md. 550–900 words of body text for news, 450–700 for reviews.

title: "Headline: who did what, in plain words"
description: "Deck, 1–2 sentences (20–300 characters). Shown under the headline, on cards and in search."
date: 2026-12-04
# updated: 2026-12-05          # set when facts change after publication
kind: news                      # news | launch | review | weekly | technology
category: models                # a news category id from site.config (news.categories)
region: china                   # a region id from site.config (regions)
tags: [Company, Topic]
sources:                        # at least one; primary source first
  - https://example.com/announcement
tools: [deepseek]               # ids of tools in the directory, shown in the sidebar
reviewOf: deepseek               # reviews only: id of the tool this review tests (fact card + "Read our review" on the tool)
logoDomain: example.com         # company logo on the cover
keyPoints:                      # 3–5 one-sentence takeaways
  - "What happened."
  - "The key number or fact."
  - "Why it matters."
facts:                          # 4–6 label/value pairs for the "At a glance" box
  - label: "Company"
    value: "Name, city"
  - label: "Announced"
    value: "4 December 2026"
# Weekly only (kind: weekly, region: global, any news category):
# issue: 2                        # running number
# weekStart: 2026-12-07           # Monday covered
# weekEnd: 2026-12-11             # last day covered (usually Friday)
# picks:                          # exactly 5, most important first, link to our own reports
#   - title: "Short headline"
#     href: /news/<slug>/
#     region: europe              # europe | us | china | global
#     summary: "One sentence."
# beyond:                         # optional, 1–3 items from neighbouring industries, shown as the
#   - title: "Short headline"     # weekly.beyondTitle box (e.g. "Beyond Solar") under the article body
#     href: https://source.example/article   # the original source; add it to sources too
#     tech: "Offshore wind"       # short label
#     region: europe
#     summary: "One sentence, with the link to our industry where there is one."
# keyPoints: 5 lines starting with a theme ("Money: …", "Security: …"), shown as "The week in brief"
# facts: "Week covered" first, then 4–5 key numbers of the week ("At a glance")
# Reviews only:
# verdict: "One or two sentences."
# pros: ["…"]
# cons: ["…"]
sponsored: false
---

Lead paragraph: who, what, when, where, in two or three sentences.

Second paragraph: context, the most important detail or quote.

## What was announced
Bullets or a table with the concrete facts (numbers, dates, prices).

## How it works / Background
Two or three paragraphs of explanation for a general reader.

## Why it matters
The significance for Europe, the US or China, and for readers who use AI tools.

## What to watch
Two or three open questions or next dates.

<!-- Weekly uses instead (600–1,000 words, published Friday evening, file name weekly-YYYY-WW-<topic>.md):
     short welcome/editor's note · The big picture (1–2 lead stories) · Europe · United States · China
     (3–5 bullets each, every bullet links to our report) · What to watch next week · sign-off with RSS link -->

<!-- Reviews use instead: How we reviewed (blockquote) · What it is · What is new ·
     Performance / In practice · Pricing (table) · Who should use it · Alternatives · Bottom line.
     Full rules (desk review wording, no copied tables/seals/logos, scoring rubrics, right of reply): docs/editorial/reviews.md -->

<!-- Technology: kind: technology; use existing category and region fields. Long-form technical analysis, with primary sources and clear distinctions between research, deployed products and conceptual architectures. -->
