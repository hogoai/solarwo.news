// Helpers for the trade-fair pages (/trade-fairs/, or the slug set in site.config → fairs).
import type { CollectionEntry } from 'astro:content';
import { tagSlug } from '../consts';

export type Fair = CollectionEntry<'fairs'>;

const day = 24 * 60 * 60 * 1000;
// A fair counts as upcoming until the end of its last day (build time; the site rebuilds on every change)
export const isUpcoming = (f: Fair, now = Date.now()) => f.data.endDate.getTime() + day > now;

const fmt = (d: Date, o: Intl.DateTimeFormatOptions) => d.toLocaleDateString('en-GB', { ...o, timeZone: 'UTC' });

// "23–25 Jun 2027", "30 Jun – 2 Jul 2027", "June 2027 (dates TBC)"
export const fairDates = (f: Fair) => {
  const { startDate: s, endDate: e, datesConfirmed } = f.data;
  if (!datesConfirmed) return `${fmt(s, { month: 'long', year: 'numeric' })} (dates TBC)`;
  const sameMonth = s.getUTCMonth() === e.getUTCMonth() && s.getUTCFullYear() === e.getUTCFullYear();
  if (s.getTime() === e.getTime()) return fmt(s, { day: 'numeric', month: 'short', year: 'numeric' });
  return sameMonth
    ? `${s.getUTCDate()}–${fmt(e, { day: 'numeric', month: 'short', year: 'numeric' })}`
    : `${fmt(s, { day: 'numeric', month: 'short' })} – ${fmt(e, { day: 'numeric', month: 'short', year: 'numeric' })}`;
};

// Big date block on cards: "23–25" over "Jun 2027"
export const dateBlock = (f: Fair) => {
  const { startDate: s, endDate: e, datesConfirmed } = f.data;
  if (!datesConfirmed) return { days: 'TBC', month: fmt(s, { month: 'short', year: 'numeric' }) };
  const sameMonth = s.getUTCMonth() === e.getUTCMonth();
  const days = s.getTime() === e.getTime() ? `${s.getUTCDate()}` : sameMonth ? `${s.getUTCDate()}–${e.getUTCDate()}` : `${s.getUTCDate()}/${e.getUTCDate()}`;
  const month = sameMonth ? fmt(s, { month: 'short', year: 'numeric' }) : `${fmt(s, { month: 'short' })}–${fmt(e, { month: 'short', year: 'numeric' })}`;
  return { days, month };
};

export const FREQUENCY: Record<string, string> = { annual: 'Every year', biennial: 'Every two years', other: 'Irregular' };

// Articles tagged with the fair's coverage tag
export const coverageFilter = (f: Fair) => {
  const t = f.data.tag ? tagSlug(f.data.tag) : null;
  return (tags: string[]) => Boolean(t) && tags.some((x) => tagSlug(x) === t);
};
