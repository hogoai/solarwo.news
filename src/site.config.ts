// Active site configuration (created from src/presets/solar.ts). Edit freely.
// Preset: Solar — WO Industry Media site for the solar and energy-storage industry.
// Site repository: hogoai/solarwo.news (template: hogoai/wo-media).
import { defineSite } from './config/types';

export default defineSite({
  id: 'solar',
  name: 'solarwo.news',
  domain: 'solarwo.news',
  logo: { text: 'solarwo', suffix: '.news', mark: 'so' },
  brandName: 'Solar World News',
  alternateNames: ['Solar World News & Industry Directory'],
  tagline: 'Solar World News',
  description:
    'Solar and energy-storage news and a company directory from Europe, the US & China — in English. Modules, inverters, storage, projects and policy.',
  email: 'hello@solarwo.news', // TODO: set up this mailbox
  publisher: 'WO Industry Media',
  newsroom: 'solarwo.news Newsroom',
  github: { repo: 'hogoai/solarwo.news', branch: 'main' },
  topic: 'solar',

  theme: {
    brand: '#0f2e22',
    brand2: '#1f5a43',
    accent: '#ffd65c',
    heroFrom: '#081d15',
    heroTo: '#174332',
    link: '#1d7349',
    linkDark: '#8fdcb5',
  },

  home: {
    seoTitle: 'Solar World News & Solar Industry Directory',
    seoDescription:
      'Solar World News: solar and energy-storage news, analysis and a company directory from Europe, the United States and China — in English.',
    kicker: 'Solar World News & Industry Directory',
    title: 'The Solar World,',
    titleEm: 'Beyond Borders.',
    lead: 'Solar and storage news, companies and insights from Europe, the United States and China — in English.',
    regionsTitle: 'Around the Solar World',
  },

  weekly: {
    name: 'SOLARWO Global Solar Weekly',
    pageTitle: 'Weekly: the week in solar',
    beyondTitle: 'Beyond Solar',
    beyondIntro: 'Wind, hydrogen and other clean energy news worth knowing this week.',
  },

  technology: {
    description: 'Technical analysis of solar cells and modules, inverters, energy storage, grid integration and manufacturing.',
    lead: 'How solar technology works, how it is manufactured and how it connects to the grid.',
  },

  about: {
    intro: [
      'solarwo.news covers the solar and energy-storage industry in Europe, the United States and China in English: modules and cells, inverters, batteries, projects, prices and policy, plus a directory of the companies behind them.',
      'Most of the world’s solar equipment is made in China, while much of the demand and the rule-making sits in Europe and the US. We put developments from all three regions side by side.',
    ],
  },
  advertise: {
    intro:
      'solarwo.news covers the solar and storage industry in Europe, the United States and China in English. We help manufacturers, developers and service companies reach installers, buyers and decision-makers across all three regions, especially Chinese companies expanding into Europe.',
  },

  fairs: {
    lead: 'The key solar, storage, wind and renewable-energy trade fairs in Europe, the US, China and beyond, with dates, venues and our coverage.',
    partnerPitch:
      'Organising a solar, storage, wind or renewable-energy trade fair? We work with organisers as a media partner: English-language previews and on-site reporting, event listings, banners and newsletter features that reach manufacturers, developers and installers in Europe, the US and China — including Chinese companies exhibiting abroad.',
  },

  regions: [
    {
      id: 'europe',
      label: 'Europe',
      name: 'Europe',
      inSentence: 'Europe',
      focus: 'Installations, grid and storage, EU rules and local manufacturing.',
      intro: 'Europe’s solar market: installations and prices, grid connection and storage, EU rules such as the Net-Zero Industry Act, and the effort to make modules in Europe again.',
      color: '#2b5fd9',
      colorDark: '#8fb0ff',
      coverColor: '#3a6ff0',
    },
    {
      id: 'us',
      label: 'US',
      name: 'United States',
      inSentence: 'the US',
      focus: 'Utility-scale projects, storage, tax credits and trade rules.',
      intro: 'The US solar industry: utility-scale projects and storage, tax credits, tariffs and the new factories they bring.',
      color: '#7a44c9',
      colorDark: '#c4a3f5',
      coverColor: '#8a52de',
    },
    {
      id: 'china',
      label: 'China',
      name: 'China',
      inSentence: 'China',
      focus: 'Manufacturers, cell technology, prices and exports.',
      intro: 'China’s solar industry in English: the module, cell, wafer and inverter makers, new cell technology, prices and exports.',
      color: '#d93f2b',
      colorDark: '#ff8a75',
      coverColor: '#e0482f',
    },
    {
      id: 'global',
      label: 'Global',
      name: 'Global',
      inSentence: 'around the world',
      focus: 'Supply chains, prices, launches and technology trends.',
      intro: 'Cross-border coverage: supply chains and prices, emerging markets, product launches and our weekly roundup.',
      color: '#2a9d8f',
      colorDark: '#7fd6cb',
      global: true,
    },
  ],

  news: {
    categories: [
      { id: 'modules', label: 'Modules & Cells', motif: 'solar' },
      { id: 'storage', label: 'Energy Storage', motif: 'battery' },
      { id: 'projects', label: 'Projects', motif: 'solar' },
      { id: 'grid', label: 'Grid & Utilities', motif: 'compute' },
      { id: 'markets', label: 'Markets & Prices', motif: 'funding' },
      { id: 'deals', label: 'Funding & Deals', motif: 'funding' },
      { id: 'policy', label: 'Policy & Trade', motif: 'policy' },
      { id: 'research', label: 'Research', motif: 'research' },
    ],
  },

  directory: {
    slug: 'companies',
    title: 'Solar Company Directory',
    navLabel: 'Companies',
    plural: 'solar companies',
    singular: 'company',
    short: 'Companies',
    categoryNoun: 'companies',
    finderTitle: 'Find a company',
    discoverKicker: 'Who makes, builds and runs solar',
    pricing: {
      label: 'Company type',
      options: [
        { id: 'listed', label: 'Listed' },
        { id: 'private', label: 'Private' },
        { id: 'startup', label: 'Start-up' },
      ],
    },
    platforms: {
      label: 'Customers',
      options: [
        { id: 'utility', label: 'Utility-scale' },
        { id: 'commercial-industrial', label: 'Commercial & industrial' },
        { id: 'residential', label: 'Residential' },
        { id: 'off-grid', label: 'Off-grid' },
      ],
    },
    toggles: {},
    schemaType: 'Organization',
    profileSuffix: 'Company profile, products & competitors',
    quickLinks: [
      { label: 'Chinese module makers', path: 'module-makers/?region=china', match: (d) => d.category === 'module-makers' && d.region === 'china' },
      { label: 'European manufacturers', path: '?region=europe', match: (d) => d.region === 'europe' && ['module-makers', 'inverters', 'storage-systems', 'materials'].includes(d.category) },
      { label: 'Storage for homes', path: 'storage-systems/?platform=residential', match: (d) => d.category === 'storage-systems' && d.platforms.includes('residential') },
      { label: 'Utility-scale', path: '?platform=utility', match: (d) => d.platforms.includes('utility') },
      { label: 'Start-ups', path: '?pricing=startup', match: (d) => d.pricing === 'startup' },
      { label: 'O&M and recycling', path: 'om-recycling/', match: (d) => d.category === 'om-recycling' },
    ],
    categories: [
      {
        id: 'module-makers',
        label: 'Modules & Cells',
        short: 'Modules',
        intro: 'Makers of solar modules, cells, wafers and polysilicon.',
        icon: 'M4 6h16l-2 12H6z M4.7 10h14.6 M5.3 14h13.4 M10 6l-1 12 M14 6l1 12',
        subcategories: [
          { id: 'module-brands', label: 'Module brands', intro: 'Companies that sell solar modules under their own brand.' },
          { id: 'wafer-and-cell', label: 'Wafers, cells & polysilicon', intro: 'Upstream makers of polysilicon, wafers and cells.' },
        ],
      },
      {
        id: 'inverters',
        label: 'Inverters & Power Electronics',
        short: 'Inverters',
        intro: 'String and central inverters, microinverters, optimisers and power conversion.',
        icon: 'M5 5h14v14H5z M8 12c1-2 2-2 3 0s2 2 3 0 2-2 3 0 M8 8.5h3',
      },
      {
        id: 'storage-systems',
        label: 'Energy Storage',
        short: 'Storage',
        intro: 'Battery storage for homes, businesses and the grid, and the companies that integrate it.',
        icon: 'M5 7h12v10H5z M17 10h2v4h-2 M11.5 8.5 9.5 12h3l-2 3.5',
        subcategories: [
          { id: 'home-storage', label: 'Home storage', intro: 'Battery systems for homes with rooftop solar.' },
          { id: 'grid-storage', label: 'Grid-scale storage', intro: 'Large battery systems for utilities and grid services.' },
        ],
      },
      {
        id: 'mounting',
        label: 'Mounting & Trackers',
        short: 'Trackers',
        intro: 'Roof and ground-mount systems, single-axis trackers and balance-of-system hardware.',
        icon: 'M3 20h18 M12 20v-7 M5 11l14-4 M7 10.4V8 M17 7.6v2.6',
      },
      {
        id: 'developers',
        label: 'Developers & IPPs',
        short: 'Developers',
        intro: 'Project developers and independent power producers that build and own solar plants.',
        icon: 'M3 20h18 M5 20v-6h6v6 M13 20V9h6v11 M15.5 12h1 M15.5 15h1 M16 4v2 M12.5 5.5l1.2 1.2 M19.5 5.5l-1.2 1.2',
      },
      {
        id: 'installers',
        label: 'Installers & EPC',
        short: 'Installers',
        intro: 'Installers for homes and businesses, and EPC contractors for large plants.',
        icon: 'M4 11l8-6 8 6 M6 9.5V19h12V9.5 M9 13h6v3H9z',
      },
      {
        id: 'distributors',
        label: 'Distribution & Wholesale',
        short: 'Distributors',
        intro: 'Wholesalers and distributors that supply installers with modules, inverters, storage and mounting systems.',
        icon: 'M3 7h11v9H3z M14 10h4l3 3v3h-7 M7 19a1.5 1.5 0 1 0 0-.01 M17 19a1.5 1.5 0 1 0 0-.01',
      },
      {
        id: 'monitoring',
        label: 'Software & Monitoring',
        short: 'Software',
        intro: 'Monitoring, asset management, design and energy-management software.',
        icon: 'M4 5h16v11H4z M8 20h8 M12 16v4 M7 13l3-3 2 2 4-4',
      },
      {
        id: 'om-recycling',
        label: 'O&M, Reuse & Recycling',
        short: 'O&M & Recycling',
        intro: 'Operations and maintenance providers, second-life marketplaces, take-back schemes and recyclers that keep solar plants running and bring old modules back into the material cycle.',
        icon: 'M7 7.5A6.5 6.5 0 0 1 18 9 M18 9V5.5 M18 9h-3.5 M17 16.5A6.5 6.5 0 0 1 6 15 M6 15v3.5 M6 15h3.5 M10.5 10.5h3v3h-3z',
        subcategories: [
          { id: 'om-services', label: 'Operations & maintenance', intro: 'Companies that operate, inspect, clean and repair solar plants.' },
          { id: 'reuse', label: 'Reuse & second life', intro: 'Marketplaces and traders for used modules, spare parts and second-life equipment.' },
          { id: 'recycling', label: 'Recycling & take-back', intro: 'Recyclers and producer take-back schemes for end-of-life modules.' },
        ],
      },
      {
        id: 'materials',
        label: 'Materials & Equipment',
        short: 'Equipment',
        intro: 'Glass, encapsulants, frames, production equipment and testing services.',
        icon: 'M12 8.5a3.5 3.5 0 1 1 0 7 3.5 3.5 0 0 1 0-7z M12 3v3 M12 18v3 M3 12h3 M18 12h3 M5.6 5.6l2.1 2.1 M16.3 16.3l2.1 2.1 M5.6 18.4l2.1-2.1 M16.3 7.7l2.1-2.1',
      },
    ],
  },
});
