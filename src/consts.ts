import site from './site.config';

export const CONFIG = site;

export const SITE = {
  title: site.name,
  url: `https://${site.domain}`,
  email: site.email,
  tagline: site.tagline,
  description: site.description,
};

type Ids = [string, ...string[]];
const ids = (list: readonly { id: string }[], what: string): Ids => {
  if (!list.length) throw new Error(`site.config: ${what} needs at least one entry`);
  return list.map((o) => o.id) as Ids;
};

// Article types: regular news, product launches, hands-on reviews, weekly roundups, technology explainers
export const KINDS = ['news', 'launch', 'review', 'weekly', 'technology'] as const;

// News topics
export const CATEGORIES = ids(site.news.categories, 'news.categories');

// Regions in display order (the cross-border bucket, e.g. "global", last)
export const REGIONS = ids(site.regions, 'regions');
export const FOCUS_REGIONS = site.regions.filter((r) => !r.global);
export const REGION_FOCUS: Record<string, { name: string; focus: string; intro: string }> = Object.fromEntries(
  site.regions.map((r) => [r.id, { name: r.name, focus: r.focus, intro: r.intro }]),
);
// "Europe, the US and China" (long: "Europe, the United States and China")
const joinList = (items: string[]) =>
  items.length < 2 ? items.join('') : `${items.slice(0, -1).join(', ')} and ${items[items.length - 1]}`;
export const REGION_LIST = joinList(FOCUS_REGIONS.map((r) => r.inSentence));
export const REGION_LIST_LONG = joinList(FOCUS_REGIONS.map((r) => (r.inSentence.startsWith('the ') ? `the ${r.name}` : r.name)));

// Directory (tools, companies, products …): URL folder and helpers
export const DIR = site.directory;
export const dirUrl = (...parts: string[]) => `/${[DIR.slug, ...parts].filter(Boolean).join('/')}/`;
export const TOOL_CATEGORIES = ids(DIR.categories, 'directory.categories');

// Sub-categories per directory category: URL /<dir>/<category>/<id>/. Optional per entry; a category's
// sub-category navigation appears once at least two of its sub-categories are in use.
export type ToolSubcategory = { id: string; label: string; intro: string };
export const TOOL_SUBCATEGORIES: Record<string, ToolSubcategory[]> = Object.fromEntries(
  DIR.categories.map((c) => [c.id, c.subcategories ?? []]),
);

// Sub-categories that moved to another category (old URL → new URL, served as redirect pages).
export const MOVED_TOOL_SUBCATEGORIES = DIR.moved ?? [];

// Directory navigation: short intro and an icon (24×24 stroke path) per category.
export const TOOL_CATEGORY_INFO: Record<string, { intro: string; icon: string; short: string; noun: string }> = Object.fromEntries(
  DIR.categories.map((c) => [c.id, { intro: c.intro, icon: c.icon, short: c.short, noun: c.noun ?? DIR.categoryNoun }]),
);
export const PRICING = ids(DIR.pricing.options, 'directory.pricing.options');
export const PLATFORMS = ids(DIR.platforms.options, 'directory.platforms.options');

// One label table for every ID. Two lists using the same ID would make labels ambiguous,
// so the build stops instead.
const LABELS: Record<string, string> = {
  news: 'News',
  launch: 'Product Launch',
  review: 'Review',
  weekly: 'Weekly',
  technology: 'Technology',
};
const addLabels = (list: readonly { id: string; label: string }[], what: string) => {
  for (const o of list) {
    if (o.id in LABELS) throw new Error(`site.config: ID "${o.id}" in ${what} is already used elsewhere — IDs must be unique across all lists`);
    LABELS[o.id] = o.label;
  }
};
addLabels(site.news.categories, 'news.categories');
addLabels(site.regions, 'regions');
addLabels(DIR.categories, 'directory.categories');
// Facet options may repeat across the two facets only if the labels agree
for (const o of [...DIR.pricing.options, ...DIR.platforms.options]) {
  if (o.id in LABELS && LABELS[o.id] !== o.label) throw new Error(`site.config: facet option "${o.id}" clashes with another ID`);
  LABELS[o.id] = o.label;
}

export const label = (key: string) => LABELS[key] ?? key;

// "30 Nov – 4 Dec 2026" (same month: "7 – 11 Dec 2026"); used for weekly issues
export const formatRange = (start: Date, end: Date) => {
  const o = (opts: Intl.DateTimeFormatOptions) => ({ ...opts, timeZone: 'UTC' });
  const sameMonth = start.getUTCMonth() === end.getUTCMonth() && start.getUTCFullYear() === end.getUTCFullYear();
  const first = start.toLocaleDateString('en-GB', o(sameMonth ? { day: 'numeric' } : { day: 'numeric', month: 'short' }));
  return `${first} – ${end.toLocaleDateString('en-GB', o({ day: 'numeric', month: 'short', year: 'numeric' }))}`;
};

export const tagSlug = (tag: string) =>
  tag
    .toLowerCase()
    .trim()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '');

export const formatDate = (d: Date) =>
  d.toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' });

export const TOPIC = site.topic; // "AI", "automotive", "solar" …
export const ucfirst = (s: string) => (s ? s[0]!.toUpperCase() + s.slice(1) : s);

// Trade fairs page: name and URL folder per industry (auto: "Auto Shows" at /auto-shows/)
const fairsNav = site.fairs.navLabel ?? 'Trade Fairs';
export const FAIRS = {
  slug: site.fairs.slug ?? 'trade-fairs',
  navLabel: fairsNav,
  title: site.fairs.title ?? `${ucfirst(site.topic)} ${fairsNav}`,
  singular: site.fairs.singular ?? 'trade fair',
  plural: fairsNav.toLowerCase(),
};
export const fairsUrl = (id?: string) => `/${FAIRS.slug}/${id ? `${id}/` : ''}`;
