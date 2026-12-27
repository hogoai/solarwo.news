import { getCollection } from 'astro:content';
import { tagSlug, TOOL_CATEGORIES, TOOL_SUBCATEGORIES } from '../consts';

export async function getArticles(kind?: string) {
  const all = await getCollection(
    'news',
    ({ data }) => !data.draft && (!kind || data.kind === kind),
  );
  // Weekly archive editions may be prepared later than the reporting week. Sort covered weeks, not drafting dates.
  const chronological = (entry: (typeof all)[number]) =>
    kind === 'weekly' ? (entry.data.weekStart ?? entry.data.date).valueOf() : entry.data.date.valueOf();
  return all.sort((a, b) => chronological(b) - chronological(a) || (b.data.issue ?? 0) - (a.data.issue ?? 0));
}

// Tool URLs are /tools/<file name>/ and category pages /tools/<category>/, so both share one namespace.
// The build fails if a file name breaks the URL rules (see docs/tool-template.md).
const TOOL_SLUG = /^[a-z0-9]+(-[a-z0-9]+)*$/;
const RESERVED_TOOL_SLUGS = new Set<string>([...TOOL_CATEGORIES, 'category', 'compare', 'alternatives', 'page', 'new', 'all']);

export async function getFairs() {
  return (await getCollection('fairs', ({ data }) => !data.draft)).sort(
    (a, b) => a.data.startDate.getTime() - b.data.startDate.getTime(),
  );
}

export async function getTools() {
  const all = await getCollection('tools', ({ data }) => !data.draft);
  for (const t of all) {
    if (!TOOL_SLUG.test(t.id))
      throw new Error(`Tool file name "${t.id}" is not a valid URL slug: use lower-case letters, digits and single hyphens (e.g. github-copilot.md).`);
    if (RESERVED_TOOL_SLUGS.has(t.id))
      throw new Error(`Tool file name "${t.id}" clashes with a category or reserved page under /tools/. Use the brand name with a qualifier, e.g. "${t.id}-ai".`);
    const sub = t.data.subcategory;
    if (sub && !TOOL_SUBCATEGORIES[t.data.category].some((x) => x.id === sub))
      throw new Error(`Tool "${t.id}": subcategory "${sub}" is not defined for category "${t.data.category}" (see TOOL_SUBCATEGORIES in src/consts.ts).`);
  }
  return all.sort((a, b) => a.data.name.localeCompare(b.data.name));
}

/** All tags across articles and tools: slug → { name, count } */
export async function getAllTags() {
  const [articles, tools] = await Promise.all([getArticles(), getTools()]);
  const map = new Map<string, { name: string; count: number }>();
  for (const t of [...articles.flatMap((a) => a.data.tags), ...tools.flatMap((t) => t.data.tags)]) {
    const slug = tagSlug(t);
    if (!slug) continue; // e.g. a tag written only in Chinese characters has no URL slug
    const cur = map.get(slug);
    if (cur) cur.count++;
    else map.set(slug, { name: t, count: 1 });
  }
  return map;
}

/** Sub-categories of a category that are in use, with their tools (only if at least two are in use). */
export function subcategoriesInUse(category: (typeof TOOL_CATEGORIES)[number], tools: Awaited<ReturnType<typeof getTools>>) {
  const used = TOOL_SUBCATEGORIES[category]
    .map((s) => ({ ...s, tools: tools.filter((t) => t.data.category === category && t.data.subcategory === s.id) }))
    .filter((s) => s.tools.length);
  return used.length >= 2 ? used : [];
}

/** Reviews by tool id: the newest review whose `reviewOf` names the tool. The build fails on an unknown tool id. */
let reviewCache: Promise<Map<string, Awaited<ReturnType<typeof getArticles>>[number]>> | undefined;
export function getReviewsByTool() {
  reviewCache ??= (async () => {
    const [reviews, tools] = await Promise.all([getArticles('review'), getTools()]);
    const ids = new Set(tools.map((t) => t.id));
    const map = new Map<string, (typeof reviews)[number]>();
    for (const r of reviews) {
      const id = r.data.reviewOf;
      if (!id) continue;
      if (!ids.has(id)) throw new Error(`Review "${r.id}": reviewOf "${id}" is not a tool in src/content/tools/.`);
      if (!map.has(id)) map.set(id, r); // reviews are sorted newest first
    }
    return map;
  })();
  return reviewCache;
}
