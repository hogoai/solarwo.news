# Trade fair entry template

One Markdown file per fair series in `src/content/fairs/`. The file name is the URL (folder `trade-fairs`, or `fairs.slug` from site.config, e.g. `auto-shows`):
`src/content/fairs/intersolar-europe.md` → `/trade-fairs/intersolar-europe/`. Never rename a published file;
after each fair, change the dates (and `edition`) to the next edition instead.

```yaml
---
name: "Intersolar Europe"            # the fair's own name
edition: "2027"                      # optional
startDate: 2027-06-08                # first exhibition day (YYYY-MM-DD)
endDate: 2027-06-10                  # last exhibition day
datesConfirmed: true                 # false → shown as "June 2027 (dates TBC)"; use the 1st of the month as startDate
city: "Munich"
country: "Germany"
region: "europe"                     # a region id from site.config; outside Europe/US/China → the global bucket
venue: "Messe München"               # optional
organizer: "Solar Promotion GmbH"    # optional
website: "https://www.intersolar.de/"
frequency: "annual"                  # annual | biennial | other
description: "One or two sentences (20–320 characters): what the fair is and why it matters."
topics: ["Modules & cells", "Inverters", "Energy storage"]   # 3–6 short labels
size: "2,650 exhibitors from 52 countries (2026)"            # optional, always with the year of the figure
tag: "Intersolar Europe"             # optional: the news tag of our coverage → listed on the fair page
partner: false                       # true only when we are an official media partner (shows a badge)
featured: false                      # highlight in the list
sources: ["https://www.intersolar.de/en/about"]              # pages used to check the dates (official site first)
updated: 2026-12-21                  # date the facts were checked
---
Optional: a short paragraph in our own words (programme highlights, press days, what changed this year).
```

Rules
- Check dates on the organiser's own website. If only event listings give a date, set `datesConfirmed: false`.
- Listing a fair is free and independent of any partnership. Paid promotion of a fair goes through
  sponsored articles or banners, marked as such (see EDITORIAL.md).
- Tag our reports from a fair with the same `tag`, so they appear on the fair page automatically.
