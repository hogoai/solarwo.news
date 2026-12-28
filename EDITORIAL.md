# Editorial guidelines (all WO Industry Media sites)

Every site in this network covers one industry in English across **Europe, the United States and China**,
side by side. Regions are always listed in that order (navigation, homepage, lists): we are based in Germany
and start from a European perspective.

The site-specific part — which industry, what we cover per region, which news categories and directory
categories exist — lives in two places:

- `src/site.config.ts`: regions (with their focus line), news categories, directory categories.
- `docs/editorial/<preset>.md`: the editorial focus per region and signature topics (`ai.md`, `auto.md`, `solar.md`).

**Story selection checklist**
1. Does it fit a region focus in `docs/editorial/<preset>.md`? Prefer it over generic gossip.
2. Is it new (ideally within the last 7 days) and verifiable from primary or reputable sources?
3. Can we add context: why it matters, how it compares across regions?
4. Balance each batch across Europe, the US and China (at least a third from China: English coverage of
   Chinese companies is our signature everywhere).

## Weekly (name in site.config → weekly.name)
- Published every **Friday evening** (Berlin time); covers Monday to Friday of that week.
- Built from our own reports of the week: the five most important stories as `picks`, then short briefs
  in the region order of site.config, then "What to watch next week".
- Every bullet links to our full report; original sources go in `sources`. No new facts that we have not reported or checked.
- Template and fields: `docs/article-template.md` (kind `weekly`). The issue appears on `/weekly/` and the homepage.

## 2. Article format
- Front matter as in `README.md`; every article needs at least one source link.
- Structure: short news lead → key facts → "Why it matters".
- Write in our own words. No copied paragraphs, quotes under 15 words, one quote per source at most.
- Images: generated cover art by default. Own photos or licensed images only, with `imageCredit`.
- Company logos: for company news and reviews set `logoDomain` (e.g. `nvidia.com`); the logo appears as an
  avatar on the cover. Tools use the domain of their `website` automatically. Not for stories about
  governments or public bodies (no state emblems).

## Logo sources (in order)
1. **Official press / brand kit**: download the logo from the company's press or brand page and save it as
   `public/logos/<domain>.svg` or `.png`. Always preferred; follow the company's brand guidelines.
2. **The company's own app icon** (`https://<domain>/apple-touch-icon.png`), downloaded automatically at build time.
3. **Google's favicon service** for the domain as a fallback, also downloaded at build time.

Automatic logos are stored in `public/logos/auto/` during the build and served from the site itself, so
visitors' browsers never contact third-party logo services (GDPR). Logos are used only to identify the
company being reported on, never to suggest endorsement. If a company asks us to change or remove its logo,
we do so promptly.

## External links and internal coverage

When solarwo.news selects a development as a substantive news or technology story, publish an original internal report and use its canonical URL in weekly picks and site navigation. Keep the primary announcement, research paper, regulator document or other reputable source in the article's source list, and link inline where that helps readers verify a claim. An internal report is our coverage of the source; it does not replace the source citation. Do not write a second, substantially duplicate article merely to remove an editorial source link. External research and official sources are part of transparent attribution, not substitutes for our own coverage.

Use external links for attribution and reader verification. Do not remove reputable source links solely out of concern that a normal editorial link will reduce site authority. Qualify links as sponsored when they are paid; use nofollow for untrusted links or other cases where the site should not endorse the destination, not as a blanket setting for citations. For commercial and user-submitted links, follow the disclosure and link qualification rules above.

## 3. Our own products
There is no separate "Our products" section. Our own products go through the normal content system:

| Channel | How |
|---|---|
| Directory | Listed in the directory like any other entry, with `affiliated: true` ("Our product" label) |
| Product Launch | Article with `kind: launch` when the product goes live, `affiliated: true` |
| Reviews | Product tests and feature analysis, `affiliated: true` (disclosure shown) |
| Featured Tools | `featured: true` puts a tool among the six on the homepage. Use sparingly and mix with third-party tools |

`affiliated: true` always shows a disclosure. Never omit it for our own or related companies' products.

## 4. Commercial content (third parties)

| Format | How | Label |
|---|---|---|
| Sponsored Content | Article or tool page with `sponsored: true` | "Sponsored" + note (German/EU ad rules) |
| Banner | Entry in `src/data/ads.ts` (placement `home` or `article`, start/end date) | "Advertisement" |

Rules: paid content is always labelled; advertisers never influence news selection, reviews or rankings;
product launches of third parties are covered only on news value, never for payment.

## Directory profiles

Every directory entry gets a full profile built from `docs/tool-template.md`: tagline, key takeaways, a 3–4 paragraph overview, features, use cases, pricing plans, pros and cons, getting started, audiences, FAQ, alternatives and sources. Facts and prices are checked on official pages and the `updated` date is set. No invented ratings, reviews or user counts. Re-check prices every two to three months.

## Article format

Every article is built from `docs/article-template.md`: a clear headline and deck, 3–5 key takeaways, an "At a glance" facts box, and a body of 550–900 words (news) or 450–700 words (reviews) structured as what happened, background, why it matters and what to watch. Reviews add a verdict, pros and cons, a pricing table and alternatives, and state how the review was done. Reviews and buyer's guides follow the full standard in `docs/editorial/reviews.md` (evidence tiers, copyright and seal rules, scoring rubrics, right of reply). Self-reported benchmarks are labelled as such. When facts change after publication, set `updated` and add a dated italic note rather than rewriting history.

## Technology
Long-form technical analysis uses `kind: technology`, existing topic categories and region tags. Explain mechanisms, engineering constraints and practical applications; distinguish research prototypes, vendor claims and conceptual designs. Articles appear in `/technology/` and their region and topic archives, with a single canonical article URL.

## Weekly internal-first publishing
Select reports already published on the site within the issue's reporting window. If important coverage is missing, verify primary sources, write a standalone original report with source links, and publish it before or alongside the weekly issue. Link all weekly picks and regional briefs to canonical internal article URLs; retain external sources as attribution, not substitutes for internal reports. Check links against the content collection, avoid duplicate issue numbers, and label retrospective updates. Do not invent news or backdate newly written reports.
