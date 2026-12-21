import type { APIRoute } from 'astro';
import { getArticles, getFairs, getTools } from '../lib/content';
import { fairDates } from '../lib/fairs';
import { label, TOOL_SUBCATEGORIES, DIR, FAIRS, fairsUrl, ucfirst } from '../consts';

// Build-time search index for the site search (/search/). Regenerated on every build,
// so new articles and tools are searchable as soon as they are published.

const plain = (md: string | undefined) =>
  (md ?? '')
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/!\[[^\]]*\]\([^)]*\)/g, ' ')
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/[#>*_`~|-]+/g, ' ')
    .replace(/\s+/g, ' ')
    .trim()
    .slice(0, 4000);

export const GET: APIRoute = async () => {
  const [articles, tools, fairs] = await Promise.all([getArticles(), getTools(), getFairs()]);
  const items = [
    ...articles.map((a) => ({
      type: a.data.kind === 'news' ? 'News' : label(a.data.kind),
      title: a.data.title,
      url: `/news/${a.id}/`,
      description: a.data.description,
      meta: `${label(a.data.region)} · ${label(a.data.category)}`,
      region: a.data.region,
      date: a.data.date.toISOString().slice(0, 10),
      tags: a.data.tags,
      text: plain(a.body),
    })),
    ...fairs.map((f) => ({
      type: ucfirst(FAIRS.singular),
      title: f.data.name,
      url: fairsUrl(f.id),
      description: f.data.description,
      meta: `${fairDates(f)} · ${f.data.city}, ${f.data.country}`,
      region: f.data.region,
      date: f.data.startDate.toISOString().slice(0, 10),
      tags: [...f.data.topics, ...(f.data.tag ? [f.data.tag] : [])],
      text: plain(f.body),
    })),
    ...tools.map((t) => {
      const subcategory = t.data.subcategory && TOOL_SUBCATEGORIES[t.data.category].find((s) => s.id === t.data.subcategory)?.label;
      return {
        type: 'Tool',
        title: t.data.name,
        url: `/${DIR.slug}/${t.id}/`,
        description: t.data.description,
        meta: `${t.data.company} · ${t.data.country} · ${label(t.data.category)}${subcategory ? ` · ${subcategory}` : ''}`,
        region: t.data.region,
        date: '',
        tags: [...t.data.tags, t.data.company, t.data.country, label(t.data.category), ...(subcategory ? [subcategory] : []), label(t.data.pricing)],
        text: plain(t.body),
      };
    }),
  ];
  return new Response(JSON.stringify(items), { headers: { 'Content-Type': 'application/json; charset=utf-8' } });
};
