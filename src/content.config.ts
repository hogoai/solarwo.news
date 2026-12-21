import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { KINDS, CATEGORIES, REGIONS, TOOL_CATEGORIES, PRICING, PLATFORMS, CONFIG } from './consts';

// Every article (news / review / weekly) is one Markdown file in src/content/news/.
// A missing or invalid field stops the build, so nothing broken goes live.
const news = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/news' }),
  schema: z.object({
    title: z.string().min(5),
    description: z.string().min(20).max(300), // one- or two-sentence summary for cards, SEO and RSS
    date: z.coerce.date(),
    kind: z.enum(KINDS).default('news'),
    category: z.enum(CATEGORIES),
    region: z.enum(REGIONS),
    tags: z.array(z.string()).default([]),
    sources: z.array(z.string().url()).min(1), // every piece must cite at least one source
    tools: z.array(z.string()).default([]), // ids of related tool pages, e.g. [deepseek]
    reviewOf: z.string().optional(), // reviews: id of the tool page this review tests (links review and tool both ways)
    logoDomain: z.string().optional(), // company website domain (e.g. nvidia.com): shows the company logo on the cover
    image: z.string().optional(), // optional own/licensed image (e.g. /images/x.jpg); otherwise a generated cover is shown
    imageAlt: z.string().optional(),
    imageCredit: z.string().optional(), // required in practice when using a third-party image with a free licence
    sponsored: z.boolean().default(false), // true → "Sponsored" label (German ad-labelling rules)
    affiliated: z.boolean().default(false), // true → about our own / related product: shows a disclosure
    draft: z.boolean().default(false), // true → not published

    // ---- Article layout extras (optional; see docs/article-template.md) ----
    updated: z.coerce.date().optional(), // last substantive update, shown next to the date
    author: z.string().default(CONFIG.newsroom),
    keyPoints: z.array(z.string()).default([]), // 3–5 "Key takeaways" shown above the body
    facts: z.array(z.object({ label: z.string(), value: z.string() })).default([]), // "At a glance" sidebar box
    verdict: z.string().optional(), // reviews: one- or two-sentence verdict
    pros: z.array(z.string()).default([]), // reviews
    cons: z.array(z.string()).default([]), // reviews

    // ---- Weekly roundup extras (kind: weekly; see docs/article-template.md) ----
    issue: z.number().int().positive().optional(), // running issue number, e.g. 1
    weekStart: z.coerce.date().optional(), // first day covered (Monday)
    weekEnd: z.coerce.date().optional(), // last day covered
    picks: z
      .array(z.object({ title: z.string(), href: z.string(), region: z.enum(REGIONS), summary: z.string() }))
      .default([]), // "Top stories of the week": 5 picks, most important first, linking to our own reports
    beyond: z
      .array(
        z.object({
          title: z.string(),
          href: z.string().url(), // the original source (we usually have no own report on these)
          tech: z.string(), // short label, e.g. "Offshore wind", "Hydrogen"
          region: z.enum(REGIONS),
          summary: z.string(),
        }),
      )
      .default([]), // weekly.beyondTitle box: 1–3 items from neighbouring industries (see docs/editorial/<preset>.md)
  }),
});

// Every tool is one Markdown file in src/content/tools/.
const tools = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/tools' }),
  schema: z.object({
    name: z.string(),
    description: z.string().min(20).max(200), // one-line pitch
    website: z.string().url(),
    company: z.string(),
    country: z.string(), // e.g. "China", "France", "United States"
    region: z.enum(REGIONS),
    category: z.enum(TOOL_CATEGORIES),
    subcategory: z.string().optional(), // id from TOOL_SUBCATEGORIES[category] in src/consts.ts (checked at build)
    pricing: z.enum(PRICING),
    platforms: z.array(z.enum(PLATFORMS)).min(1),
    tags: z.array(z.string()).default([]),
    updated: z.coerce.date(), // date the facts on this page were last checked
    logoDomain: z.string().optional(), // domain to take the logo from, if different from the website's
    logo: z.string().optional(), // official logo file, e.g. /logos/x.svg (only from the company's press kit / with permission)
    image: z.string().optional(), // own illustration or licensed image shown under the hero, e.g. /images/companies/x.svg
    imageAlt: z.string().optional(),
    imageCredit: z.string().optional(), // e.g. "Illustration: solarwo.news"
    sponsored: z.boolean().default(false), // paid listing → "Sponsored" label
    affiliated: z.boolean().default(false), // our own / related product → "Our product" disclosure
    featured: z.boolean().default(false), // shown first in "Discover AI Tools" on the homepage
    draft: z.boolean().default(false),

    // ---- Rich profile (all optional, so short listings still build) ----
    tagline: z.string().max(90).optional(), // short hook under the name
    founded: z.string().optional(), // e.g. "2015" or "2023 (company)"
    headquarters: z.string().optional(), // e.g. "San Francisco, USA"
    startingPrice: z.string().optional(), // e.g. "Free; paid from $20/month"
    openSource: z.boolean().optional(), // open-weight models or open-source code available
    bestFor: z.array(z.string()).default([]), // 3–5 short "best for" bullets
    features: z.array(z.object({ name: z.string(), description: z.string() })).default([]),
    useCases: z.array(z.object({ title: z.string(), description: z.string() })).default([]),
    plans: z.array(z.object({ name: z.string(), price: z.string(), notes: z.array(z.string()).default([]) })).default([]),
    pricingNote: z.string().optional(), // caveats: currency, regional prices, last check
    pros: z.array(z.string()).default([]),
    cons: z.array(z.string()).default([]),
    gettingStarted: z.array(z.string()).default([]), // numbered steps
    audiences: z.array(z.object({ name: z.string(), description: z.string() })).default([]),
    faq: z.array(z.object({ q: z.string(), a: z.string() })).default([]), // also emitted as FAQPage JSON-LD
    alternatives: z.array(z.string()).default([]), // ids of other tools in the directory
    sources: z.array(z.string().url()).default([]), // pages used to check the facts
  }),
});

// Trade fairs: one Markdown file per fair series in src/content/fairs/ (URL /trade-fairs/<file-name>/).
// Update the dates to the next edition after each fair; the file name (URL) stays the same.
const fairs = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/fairs' }),
  schema: z.object({
    name: z.string().min(2), // e.g. "Intersolar Europe"
    edition: z.string().optional(), // e.g. "2027" or "40th edition"
    startDate: z.coerce.date(), // next (or most recent) edition
    endDate: z.coerce.date(),
    datesConfirmed: z.boolean().default(true), // false → shown as "dates to be confirmed"
    city: z.string(),
    country: z.string(),
    region: z.enum(REGIONS), // where the fair takes place; outside the focus regions → the global bucket
    venue: z.string().optional(), // e.g. "Messe München"
    organizer: z.string().optional(),
    website: z.string().url(),
    frequency: z.enum(['annual', 'biennial', 'other']).default('annual'),
    description: z.string().min(20).max(320), // one or two sentences: what the fair is and why it matters
    topics: z.array(z.string()).default([]), // 3–6 short topic labels shown as chips
    size: z.string().optional(), // e.g. "3,000+ exhibitors · 110,000 visitors (2025)", with the year of the figure
    tag: z.string().optional(), // news tag of our coverage, e.g. "Intersolar Europe" → related articles on the fair page
    partner: z.boolean().default(false), // we are an official media partner → "Media partner" badge
    featured: z.boolean().default(false), // highlighted in the list on the trade-fairs page
    sources: z.array(z.string().url()).min(1), // pages used to check dates and facts
    updated: z.coerce.date(), // date the facts were last checked
    draft: z.boolean().default(false),
  }),
});

export const collections = { news, tools, fairs };
