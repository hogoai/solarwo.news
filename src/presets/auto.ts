// Preset: Automotive — WO Industry Media site for the car industry (EVs, batteries, autonomy, software).
// TODO before launch: confirm name, domain, e-mail and GitHub repo below.
import { defineSite } from '../config/types';

export default defineSite({
  id: 'auto',
  name: 'autowo.news', // TODO: confirm domain
  domain: 'autowo.news',
  logo: { text: 'autowo', suffix: '.news', mark: 'au' },
  brandName: 'Auto World News',
  alternateNames: ['Auto World News & Industry Directory'],
  tagline: 'Auto World News',
  description:
    'Automotive news and a company directory from Europe, the US & China — in English. EVs, batteries, autonomous driving, software and the supply chain.',
  email: 'hello@autowo.news',
  publisher: 'WO Industry Media',
  newsroom: 'autowo.news Newsroom',
  github: { repo: 'hogoai/autowo.news', branch: 'main' }, // TODO: the site's own repository
  topic: 'automotive',

  theme: {
    brand: '#14181f',
    brand2: '#3a4656',
    accent: '#ffb347',
    heroFrom: '#0b0e13',
    heroTo: '#232b37',
    link: '#a24b0b',
    linkDark: '#ffc27a',
  },

  home: {
    seoTitle: 'Auto World News & Automotive Industry Directory',
    seoDescription:
      'Auto World News: automotive news, analysis and a company directory from Europe, the United States and China — EVs, batteries, autonomous driving and software, in English.',
    kicker: 'Auto World News & Industry Directory',
    title: 'The Auto World,',
    titleEm: 'Beyond Borders.',
    lead: 'Automotive news, companies and insights from Europe, the United States and China — in English.',
    regionsTitle: 'Around the Auto World',
  },

  weekly: {
    name: 'AUTOWO Global Auto Weekly',
    pageTitle: 'Weekly: the week in automotive',
    beyondTitle: 'Beyond Cars',
    beyondIntro: 'Rail, trucks, shipping and other mobility news worth knowing this week.',
  },

  technology: {
    description: 'Technical analysis of electric drivetrains, batteries, autonomous driving, vehicle software and manufacturing.',
    lead: 'How vehicles are engineered, how the technology works and how it reaches production.',
  },

  about: {
    intro: [
      'autowo.news covers the automotive industry in Europe, the United States and China in English: electric vehicles, batteries and charging, autonomous driving, vehicle software, manufacturing and the supply chain, plus a directory of the companies behind them.',
      'China now builds more cars than any other country, yet English-language coverage of its carmakers and suppliers is often thin or late. We put developments from all three regions side by side.',
    ],
  },
  advertise: {
    intro:
      'autowo.news covers the automotive industry in Europe, the United States and China in English. We help suppliers, technology companies and carmakers reach engineers, buyers and decision-makers across all three regions, especially Chinese companies expanding into Europe.',
  },

  fairs: {
    slug: 'auto-shows',
    navLabel: 'Auto Shows',
    title: 'Auto Shows',
    singular: 'auto show',
    lead: 'The key auto shows and automotive trade fairs in Europe, the US, China and beyond, with dates, venues and our coverage.',
    partnerPitch:
      'Organising an auto show or automotive trade fair? We work with organisers as a media partner: English-language previews and on-site reporting, event listings, banners and newsletter features that reach carmakers, suppliers and buyers in Europe, the US and China — including Chinese companies exhibiting abroad.',
  },

  regions: [
    {
      id: 'europe',
      label: 'Europe',
      name: 'Europe',
      inSentence: 'Europe',
      focus: 'Carmakers in transition, suppliers, EV policy and new mobility.',
      intro: 'Europe’s car industry: established carmakers going electric, the supplier base, EU rules on CO₂ and trade, and the start-ups challenging them.',
      color: '#2b5fd9',
      colorDark: '#8fb0ff',
      coverColor: '#3a6ff0',
    },
    {
      id: 'us',
      label: 'US',
      name: 'United States',
      inSentence: 'the US',
      focus: 'EV makers, autonomous driving, software and industrial policy.',
      intro: 'The US auto industry: EV makers, robotaxis and autonomous trucks, vehicle software and chips, and the industrial policy behind new plants.',
      color: '#7a44c9',
      colorDark: '#c4a3f5',
      coverColor: '#8a52de',
    },
    {
      id: 'china',
      label: 'China',
      name: 'China',
      inSentence: 'China',
      focus: 'EV and battery makers, smart cars, exports and price competition.',
      intro: 'China’s car industry in English: EV and battery makers, smart-car technology, exports and the companies expanding abroad.',
      color: '#d93f2b',
      colorDark: '#ff8a75',
      coverColor: '#e0482f',
    },
    {
      id: 'global',
      label: 'Global',
      name: 'Global',
      inSentence: 'around the world',
      focus: 'Trade, supply chains, launches and technology trends.',
      intro: 'Cross-border coverage: trade and tariffs, supply chains, product launches and our weekly roundup.',
      color: '#2a9d8f',
      colorDark: '#7fd6cb',
      global: true,
    },
  ],

  news: {
    categories: [
      { id: 'electric', label: 'Electric Vehicles', motif: 'vehicle' },
      { id: 'batteries', label: 'Batteries & Charging', motif: 'battery' },
      { id: 'autonomous', label: 'Autonomous Driving', motif: 'robotics' },
      { id: 'software', label: 'Software & Chips', motif: 'compute' },
      { id: 'production', label: 'Manufacturing & Supply Chain', motif: 'industry' },
      { id: 'markets', label: 'Sales & Markets', motif: 'funding' },
      { id: 'deals', label: 'Funding & Deals', motif: 'funding' },
      { id: 'policy', label: 'Policy & Trade', motif: 'policy' },
    ],
  },

  directory: {
    slug: 'companies',
    title: 'Automotive Company Directory',
    navLabel: 'Companies',
    plural: 'automotive companies',
    singular: 'company',
    short: 'Companies',
    categoryNoun: 'companies',
    finderTitle: 'Find a company',
    discoverKicker: 'Who builds the cars of tomorrow',
    pricing: {
      label: 'Company type',
      options: [
        { id: 'listed', label: 'Listed' },
        { id: 'private', label: 'Private' },
        { id: 'startup', label: 'Start-up' },
      ],
    },
    platforms: {
      label: 'Segments',
      options: [
        { id: 'passenger', label: 'Passenger cars' },
        { id: 'commercial', label: 'Commercial vehicles' },
        { id: 'two-wheelers', label: 'Two-wheelers' },
        { id: 'fleet', label: 'Fleets & mobility' },
        { id: 'aftermarket', label: 'Aftermarket' },
      ],
    },
    toggles: {},
    schemaType: 'Organization',
    profileSuffix: 'Company profile, products & competitors',
    quickLinks: [
      { label: 'Chinese EV makers', path: 'carmakers/?region=china', match: (d) => d.category === 'carmakers' && d.region === 'china' },
      { label: 'European suppliers', path: 'suppliers/?region=europe', match: (d) => d.category === 'suppliers' && d.region === 'europe' },
      { label: 'Battery makers', path: 'battery-makers/', match: (d) => d.category === 'battery-makers' },
      { label: 'Start-ups', path: '?pricing=startup', match: (d) => d.pricing === 'startup' },
      { label: 'Commercial vehicles', path: '?platform=commercial', match: (d) => d.platforms.includes('commercial') },
    ],
    categories: [
      {
        id: 'carmakers',
        label: 'Carmakers',
        short: 'Carmakers',
        intro: 'Carmakers from established groups to new electric-vehicle brands.',
        icon: 'M3 16v-3l2.2-5h13.6l2.2 5v3z M7 16v2.5 M17 16v2.5 M6.5 12.5h.01 M17.5 12.5h.01',
        subcategories: [
          { id: 'ev-makers', label: 'Electric-vehicle makers', intro: 'Companies that build only or mainly electric cars.' },
          { id: 'established-carmakers', label: 'Established carmakers', intro: 'Long-standing car groups and their brands.' },
          { id: 'truck-and-bus-makers', label: 'Trucks & buses', intro: 'Makers of trucks, buses and vans.' },
        ],
      },
      {
        id: 'battery-makers',
        label: 'Batteries & Materials',
        short: 'Batteries',
        intro: 'Battery cell makers, pack integrators and the suppliers of cathodes, anodes and raw materials.',
        icon: 'M5 7h12v10H5z M17 10h2v4h-2 M11.5 8.5 9.5 12h3l-2 3.5',
        subcategories: [
          { id: 'cell-makers', label: 'Cell makers', intro: 'Companies that produce battery cells for vehicles.' },
          { id: 'battery-materials', label: 'Battery materials', intro: 'Cathode, anode, electrolyte and raw-material suppliers.' },
        ],
      },
      {
        id: 'charging',
        label: 'Charging',
        short: 'Charging',
        intro: 'Charging networks, charger makers and the software that runs them.',
        icon: 'M9 3v5 M15 3v5 M7 8h10v3a5 5 0 0 1-10 0z M12 16v5',
        subcategories: [
          { id: 'charging-networks', label: 'Charging networks', intro: 'Operators of public fast-charging and destination charging.' },
          { id: 'charging-hardware', label: 'Charging hardware', intro: 'Makers of chargers, wallboxes and power electronics.' },
        ],
      },
      {
        id: 'adas',
        label: 'ADAS & Autonomy',
        short: 'Autonomy',
        intro: 'Driver assistance, autonomous driving, robotaxis and the sensors behind them.',
        icon: 'M3 12s3.5-6 9-6 9 6 9 6-3.5 6-9 6-9-6-9-6z M12 9.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5z',
      },
      {
        id: 'vehicle-software',
        label: 'Software & Chips',
        short: 'Software',
        intro: 'Vehicle operating systems, cockpit software, automotive chips and connectivity.',
        icon: 'M7 7h10v10H7z M10 10h4v4h-4z M9.5 4v3 M14.5 4v3 M9.5 17v3 M14.5 17v3 M4 9.5h3 M4 14.5h3 M17 9.5h3 M17 14.5h3',
      },
      {
        id: 'suppliers',
        label: 'Suppliers & Components',
        short: 'Suppliers',
        intro: 'Tier-1 and tier-2 suppliers: drivetrains, chassis, interiors, lighting and electronics.',
        icon: 'M12 8.5a3.5 3.5 0 1 1 0 7 3.5 3.5 0 0 1 0-7z M12 3v3 M12 18v3 M3 12h3 M18 12h3 M5.6 5.6l2.1 2.1 M16.3 16.3l2.1 2.1 M5.6 18.4l2.1-2.1 M16.3 7.7l2.1-2.1',
      },
      {
        id: 'mobility',
        label: 'Mobility & Fleets',
        short: 'Mobility',
        intro: 'Car sharing, ride hailing, leasing, fleet management and mobility services.',
        icon: 'M6 19a2 2 0 1 1 0-4 2 2 0 0 1 0 4z M18 9a2 2 0 1 1 0-4 2 2 0 0 1 0 4z M8 17h6a3 3 0 0 0 0-6h-4a3 3 0 0 1 0-6h6',
      },
      {
        id: 'production-tech',
        label: 'Manufacturing Technology',
        short: 'Manufacturing',
        intro: 'Production equipment, automation, testing and engineering services for the car industry.',
        icon: 'M3 20h18 M5 20V10l5 3V10l5 3V6h4v14 M8 16h1 M12 16h1 M16 16h1',
      },
    ],
  },
});
