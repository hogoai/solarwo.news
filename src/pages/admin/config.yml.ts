// /admin/config.yml for the Sveltia CMS editor at /admin/, generated from site.config at build time
// so the editor always offers exactly the regions, categories and facets the site has.
import type { APIRoute } from 'astro';
import { parse, stringify } from 'yaml';
import template from '../../admin/config.template.yml?raw';
import { CONFIG, DIR, SITE, FAIRS, ucfirst } from '../../consts';

type Field = { name: string; label?: string; options?: unknown; default?: unknown; fields?: Field[]; [k: string]: unknown };
type Collection = { name: string; label?: string; label_singular?: string; preview_path?: string; fields: Field[]; view_filters?: unknown[]; [k: string]: unknown };

const opts = (list: readonly { id: string; label: string }[]) => list.map((o) => ({ label: o.label, value: o.id }));
const field = (c: Collection, name: string) => {
  const f = c.fields.find((x) => x.name === name);
  if (!f) throw new Error(`admin template: field "${name}" missing in collection "${c.name}"`);
  return f;
};

export const GET: APIRoute = () => {
  const cfg = parse(template) as { backend: Record<string, unknown>; collections: Collection[]; [k: string]: unknown };
  cfg.backend.repo = CONFIG.github.repo;
  cfg.backend.branch = CONFIG.github.branch;
  cfg.site_url = SITE.url;
  cfg.display_url = SITE.url;

  const regions = opts(CONFIG.regions);
  const [news, tools] = [cfg.collections.find((c) => c.name === 'news')!, cfg.collections.find((c) => c.name === 'tools')!];
  const fairs = cfg.collections.find((c) => c.name === 'fairs');
  if (fairs) {
    field(fairs, 'region').options = regions;
    fairs.label = FAIRS.navLabel;
    fairs.label_singular = ucfirst(FAIRS.singular);
    fairs.preview_path = `${FAIRS.slug}/{{slug}}/`;
  }

  // News & reviews
  news.view_filters = [
    ...CONFIG.regions.filter((r) => !r.global).map((r) => ({ label: r.label, field: 'region', pattern: r.id })),
    { label: 'Reviews', field: 'kind', pattern: 'review' },
    { label: 'Weekly', field: 'kind', pattern: 'weekly' },
    { label: 'Drafts', field: 'draft', pattern: true },
  ];
  field(news, 'category').options = opts(CONFIG.news.categories);
  field(news, 'region').options = regions;
  field(news, 'author').default = CONFIG.newsroom;
  field(news, 'imageCredit').label = `Image credit (e.g. Photo: ${SITE.title})`;
  field(news, 'tools').label = `${DIR.short} in this story`;
  field(news, 'reviewOf').label = `Reviews only: the ${DIR.singular} this review tests`;
  field(field(news, 'picks') as Collection, 'region').options = regions;

  // Directory
  tools.label = DIR.navLabel;
  tools.label_singular = DIR.singular.charAt(0).toUpperCase() + DIR.singular.slice(1);
  tools.preview_path = `${DIR.slug}/{{slug}}/`;
  field(tools, 'region').options = regions;
  field(tools, 'category').options = opts(DIR.categories);
  field(tools, 'subcategory').options = DIR.categories.flatMap((c) =>
    (c.subcategories ?? []).map((s) => ({ label: `${c.short} › ${s.label}`, value: s.id })),
  );
  field(tools, 'pricing').label = DIR.pricing.label;
  field(tools, 'pricing').options = opts(DIR.pricing.options);
  field(tools, 'platforms').label = DIR.platforms.label;
  field(tools, 'platforms').options = opts(DIR.platforms.options);
  if (DIR.toggles.openSource) field(tools, 'openSource').label = DIR.toggles.openSource;
  else tools.fields = tools.fields.filter((f) => f.name !== 'openSource');
  // A sub-category list without entries is rejected by the editor: drop the field instead
  if (!(field(tools, 'subcategory').options as unknown[]).length) tools.fields = tools.fields.filter((f) => f.name !== 'subcategory');

  return new Response(`# Generated from src/site.config.ts — edit src/admin/config.template.yml instead.\n${stringify(cfg, { lineWidth: 0 })}`, {
    headers: { 'Content-Type': 'text/yaml; charset=utf-8' },
  });
};
