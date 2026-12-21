// Shape of a site configuration. One WO Industry Media site = one config file.
// The active site is src/site.config.ts; ready-made starting points are in src/presets/.
//
// IDs (regions, news categories, directory categories, facet options) end up in URLs and
// in the Markdown front matter of every article, so choose them once and do not rename
// them after launch. All IDs share one label table: they must be unique across lists
// (the build stops with a clear message if two lists use the same ID).

export interface Option {
  id: string; // lowercase-with-dashes, used in URLs and front matter
  label: string; // shown on the site
}

export interface Region extends Option {
  name: string; // long name for headings, e.g. "United States"
  inSentence: string; // how it reads inside a sentence, e.g. "the US"
  focus: string; // one line: what we cover from this region
  intro: string; // two lines for the region page
  color: string; // region colour on light backgrounds (badges, covers)
  colorDark: string; // same colour for dark mode
  coverColor?: string; // stronger tone for generated covers and logo tiles (default: color)
  global?: boolean; // true for the cross-border bucket ("Global"): not a focus region
}

export interface Subcategory extends Option {
  intro: string;
}

export interface DirectoryCategory extends Option {
  short: string; // short name for the chips in the homepage hero
  intro: string; // one or two sentences for the category page
  icon: string; // 24×24 SVG stroke path(s)
  noun?: string; // overrides directory.categoryNoun in titles, e.g. "tools" instead of "AI tools"
  subcategories?: Subcategory[];
}

// Minimal view of a directory entry, used by quick-filter rules
export interface EntryFacts {
  category: string;
  region: string;
  pricing: string;
  platforms: string[];
  openSource?: boolean;
}

export interface QuickLink {
  label: string;
  path: string; // relative to the directory, e.g. "?region=europe" or "coding/?open=1"
  match: (d: EntryFacts, reviewed: boolean) => boolean;
}

export interface SiteConfig {
  id: string; // preset name, e.g. "ai", "auto", "solar"
  name: string; // site name as written in titles, e.g. "aiwo.news"
  domain: string; // e.g. "aiwo.news" (no https://)
  logo: { text: string; suffix: string; mark?: string }; // header logo: text + highlighted suffix, e.g. "aiwo" + ".news"; mark = favicon letters (default: first two of text)
  brandName: string; // spoken brand, e.g. "AI World News"
  alternateNames?: string[]; // extra names for schema.org
  tagline: string; // footer and default <title>
  description: string; // default meta description
  email: string;
  publisher: string; // company behind the site, e.g. "WO Industry Media"
  newsroom: string; // default author, e.g. "aiwo.news Newsroom"
  github: { repo: string; branch: string }; // used by the /admin/ editor
  indexNowKey?: string; // optional: Bing IndexNow key (public/<key>.txt is generated)

  // Topic word used in generated sentences: "AI" → "AI news", "the week in AI"
  topic: string;

  theme: {
    brand: string; // dark band (header, hero) — a deep colour
    brand2: string; // second brand colour (links on dark, quotes)
    accent: string; // light accent on dark backgrounds
    heroFrom: string; // hero gradient start (darkest)
    heroTo: string; // hero gradient end
    link: string; // link colour, light mode
    linkDark: string; // link colour, dark mode
  };

  home: {
    seoTitle: string; // <title> of the homepage
    seoDescription: string;
    kicker: string; // small line above the hero title
    title: string; // hero title, first line
    titleEm: string; // hero title, second (highlighted) line
    lead: string; // one sentence under the title
    regionsTitle: string; // heading of the region columns, e.g. "Around the AI World"
  };

  weekly: {
    name: string; // e.g. "AIWO Global AI Weekly"
    pageTitle: string; // e.g. "Weekly: the week in AI"
    beyondTitle: string; // heading of the optional box with news from neighbouring industries, e.g. "Beyond Solar"
    beyondIntro: string; // one sentence under that heading
  };

  technology: {
    description: string; // meta description of /technology/
    lead: string; // one sentence under the heading
  };

  about: {
    intro: string[]; // paragraphs for /about/ (plain text)
    why?: string[]; // optional "Why we exist" paragraphs
  };
  advertise: { intro: string }; // first paragraph of /advertise/

  // Trade fairs page (/trade-fairs/, linked in the footer). Entries live in src/content/fairs/.
  fairs: {
    slug?: string; // URL folder, default "trade-fairs"; e.g. "auto-shows" → /auto-shows/
    navLabel?: string; // footer link and page kicker, default "Trade Fairs"; e.g. "Auto Shows"
    title?: string; // page heading, default "<Topic> Trade Fairs"; e.g. "Auto Shows"
    singular?: string; // in sentences, default "trade fair"; e.g. "auto show"
    lead: string; // one sentence under the page title
    partnerPitch: string; // the offer to fair organisers (media partnership etc.), shown in the box on the page
  };

  regions: Region[]; // display order; put the cross-border bucket ("global") last

  news: {
    // News topics; keep them stable once articles use them. `motif` picks the drawing on generated
    // covers: models, policy, research, compute, robotics, industry, funding, solar, vehicle, battery, products.
    categories: (Option & { motif?: string })[];
  };

  directory: {
    slug: string; // URL folder, e.g. "tools" → /tools/ ; "companies" → /companies/
    title: string; // e.g. "AI Tool Directory"
    navLabel: string; // header link, e.g. "AI Tools"
    plural: string; // in sentences, e.g. "AI tools"
    singular: string; // e.g. "AI tool"
    short: string; // e.g. "Tools" (breadcrumbs), "Companies"
    categoryNoun: string; // after a category name in titles, e.g. "AI tools" → "Coding AI tools"
    finderTitle: string; // hero search box title, e.g. "Find an AI tool"
    discoverKicker: string; // small line above "Discover …" on the homepage
    categories: DirectoryCategory[];
    pricing: { label: string; options: Option[] }; // single-choice facet (field "pricing")
    platforms: { label: string; options: Option[] }; // multi-choice facet (field "platforms")
    toggles: { openSource?: string; api?: string }; // optional filter switches; omit to hide
    schemaType: 'SoftwareApplication' | 'Organization'; // schema.org type of a directory entry
    profileSuffix: string; // after the entry name in <title>, e.g. "Review, pricing & alternatives"
    apiPlatform?: string; // platform ID that means "has an API" (for the api toggle)
    quickLinks?: QuickLink[]; // chips on the directory page (shown once they match 3+ entries)
    moved?: { from: { category: string; sub: string }; to: { category: string; sub: string } }[];
  };
}

export const defineSite = (c: SiteConfig) => c;
