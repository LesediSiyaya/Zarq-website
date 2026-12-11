// Post-build step: turns the single-page app into one static HTML file per route,
// each with its own metadata and structured data, plus sitemap.xml, robots.txt,
// llms.txt and llms-full.txt. Crawlers and AI tools that don't run JavaScript
// can then read every page. Runs automatically at the end of `vite build` (see vite.config.ts).
import { readFile, writeFile, mkdir, rm } from 'node:fs/promises';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const dist = join(root, 'dist');
const ssrDir = join(root, 'dist-ssr');

const { render, SITE_URL, pages, fullTitle, faqGroups, content } = await import(
  pathToFileURL(join(ssrDir, 'entry-server.js')).href
);
const c = content;
const template = await readFile(join(dist, 'index.html'), 'utf8');
const today = new Date().toISOString().slice(0, 10);

const url = (path) => `${SITE_URL}${path === '/' ? '/' : path}`;
const esc = (s) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const rands = (s) => Number(s.replace(/[^\d]/g, ''));

// ---------- Structured data (schema.org JSON-LD) ----------
const ORG = `${SITE_URL}/#organization`;
const DIGITAL = `${SITE_URL}/#zarq-digital`;
const FOUNDER = `${SITE_URL}/#founder`;
const WEBSITE = `${SITE_URL}/#website`;

const address = {
  '@type': 'PostalAddress',
  addressLocality: 'Maluti, Matatiele',
  addressRegion: 'Eastern Cape',
  addressCountry: 'ZA',
};
const areaServed = [
  { '@type': 'City', name: 'Matatiele' },
  { '@type': 'State', name: 'Eastern Cape' },
  { '@type': 'Country', name: 'South Africa' },
];

const globalGraph = [
  {
    '@type': 'Organization',
    legalName: c.company.legalName,
    identifier: { '@type': 'PropertyValue', name: 'CIPC registration number', value: c.company.regNo },
    '@id': ORG,
    name: 'ZARQ',
    url: url('/'),
    logo: `${SITE_URL}/icon-512.png`,
    image: `${SITE_URL}/og-zarq.jpg`,
    description: `A youth technology and digital opportunity company based in ${c.location.base}. ${c.coreMessage}`,
    founder: { '@id': FOUNDER },
    address,
    areaServed,
    email: c.contact.email,
    telephone: '+27730286401',
    sameAs: [c.contact.instagramUrl],
    knowsAbout: [
      'Digital literacy', 'AI literacy', 'Coding', 'Web development', 'App development', 'UI/UX design',
      'Cybersecurity awareness', 'Robotics', 'STEM education', 'Youth development', 'Digital inclusion',
    ],
    department: { '@id': DIGITAL },
  },
  {
    '@type': 'Person',
    '@id': FOUNDER,
    name: c.founder.name,
    jobTitle: 'Founder & Director',
    image: `${SITE_URL}${c.founder.photo}`,
    worksFor: { '@id': ORG },
    description:
      'Founder of ZARQ. Holds a BSc in Information Technology and brings business analysis experience, with practical experience in websites, applications, UI/UX, digital products and AI-related work.',
  },
  {
    '@type': 'WebSite',
    '@id': WEBSITE,
    url: url('/'),
    name: 'ZARQ',
    inLanguage: 'en-ZA',
    publisher: { '@id': ORG },
  },
];

const allPrices = c.pricing.flatMap((p) => p.tiers.map((t) => rands(t.price)));
const digitalService = {
  '@type': 'ProfessionalService',
  '@id': DIGITAL,
  name: 'ZARQ Digital',
  url: url('/digital'),
  description:
    'The commercial technology arm of ZARQ. Based in Matatiele, Eastern Cape, with services delivered online. Revenue helps sustain ZARQ youth programmes.',
  parentOrganization: { '@id': ORG },
  address,
  areaServed,
  email: c.contact.email,
  telephone: '+27730286401',
  priceRange: `R${Math.min(...allPrices).toLocaleString('en-US')} – R${Math.max(...allPrices).toLocaleString('en-US')}`,
  contactPoint: { '@type': 'ContactPoint', contactType: 'sales', email: c.contact.email, telephone: '+27730286401', url: url('/contact'), areaServed: 'ZA', availableLanguage: 'en' },
  hasOfferCatalog: {
    '@type': 'OfferCatalog',
    name: 'ZARQ Digital services',
    itemListElement: c.pricing.map((p) => ({
      '@type': 'OfferCatalog',
      name: p.service,
      itemListElement: p.tiers.map((t) => ({
        '@type': 'Offer',
        name: `${p.service} – ${t.tier}`,
        description: t.desc,
        price: rands(t.price),
        priceCurrency: 'ZAR',
        itemOffered: { '@type': 'Service', name: p.service, provider: { '@id': DIGITAL } },
      })),
    })),
  },
  // Services without a published price.
  makesOffer: c.digitalServices
    .filter((s) => ['App development', 'IT services'].includes(s.title))
    .map((s) => ({ '@type': 'Offer', itemOffered: { '@type': 'Service', name: s.title, description: s.text } })),
};

// Availability wording, kept accurate so search engines and AI tools don't overstate what is running.
const availability = { current: 'Available now', developing: 'Registrations of interest open', planned: 'Coming soon' };
const programmeList = [c.academy, ...c.tracks, ...c.ecosystem].map((p, i) => ({
  '@type': 'ListItem',
  position: i + 1,
  item: {
    '@type': p.id === 'hub' ? 'Place' : 'EducationalOccupationalProgram',
    name: p.name,
    description: `${p.summary} Availability: ${availability[p.status]}.`,
    url: `${url('/programmes')}#${p.id}`,
    ...(p.id === 'hub' ? {} : { provider: { '@id': ORG } }),
  },
}));

// Local landing pages: their own FAQ and a Service with that service's published packages.
const landingFaq = { '/digital/websites': c.websitesFaq, '/digital/cipc-registration': c.cipcFaq, '/programmes/coding-classes': c.codingFaq, '/programmes/digital-kindness': c.digitalKindnessFaq };
const serviceFor = (path, name, priceList, description) => ({
  '@type': 'Service',
  '@id': `${url(path)}#service`,
  name,
  description,
  provider: { '@id': ORG },
  areaServed,
  url: url(path),
  offers: (c.pricing.find((p) => p.service === priceList)?.tiers ?? []).map((t) => ({
    '@type': 'Offer',
    name: `${name}: ${t.tier}`,
    description: t.desc,
    price: t.price.replace(/[^0-9]/g, ''),
    priceCurrency: 'ZAR',
  })),
});
const landingService = {
  '/digital/websites': serviceFor('/digital/websites', 'Website design', 'Website design & development', 'Mobile-friendly websites for businesses, schools and organisations.'),
  '/digital/cipc-registration': serviceFor('/digital/cipc-registration', 'CIPC company registration', 'Business registration (CIPC)', 'Pty Ltd and NPC registration with CIPC, including name reservation and SARS support.'),
};

const pageTypes = { '/about': 'AboutPage', '/contact': 'ContactPage', '/faq': 'FAQPage', '/programmes': 'CollectionPage' };

function pageGraph(meta) {
  const pageUrl = url(meta.path);
  const graph = [...globalGraph];
  const webPage = {
    '@type': pageTypes[meta.path] ?? 'WebPage',
    '@id': `${pageUrl}#webpage`,
    url: pageUrl,
    name: fullTitle(meta),
    description: meta.description,
    isPartOf: { '@id': WEBSITE },
    about: { '@id': ORG },
    inLanguage: 'en-ZA',
    dateModified: today,
  };
  if (meta.path !== '/') {
    const parent = meta.parent && pages.find((p) => p.path === meta.parent);
    const trail = [{ name: 'Home', path: '/' }, ...(parent ? [{ name: parent.name, path: parent.path }] : []), { name: meta.name, path: meta.path }];
    webPage.breadcrumb = {
      '@type': 'BreadcrumbList',
      itemListElement: trail.map((t, i) => ({ '@type': 'ListItem', position: i + 1, name: t.name, item: url(t.path) })),
    };
  }
  if (meta.path === '/faq') {
    webPage.mainEntity = faqGroups.flatMap((g) =>
      g.items.map((q) => ({ '@type': 'Question', name: q.question, acceptedAnswer: { '@type': 'Answer', text: q.answer } }))
    );
  }
  const pageFaq = landingFaq[meta.path];
  if (pageFaq) {
    webPage['@type'] = 'FAQPage';
    webPage.mainEntity = pageFaq.map((q) => ({ '@type': 'Question', name: q.question, acceptedAnswer: { '@type': 'Answer', text: q.answer } }));
  }
  if (landingService[meta.path]) graph.push(landingService[meta.path]);
  if (meta.path === '/programmes') webPage.mainEntity = { '@type': 'ItemList', itemListElement: programmeList };
  if (meta.path === '/about') webPage.mainEntity = { '@id': ORG };
  graph.push(webPage);
  if (meta.path === '/digital' || meta.path === '/') graph.push(digitalService);
  return { '@context': 'https://schema.org', '@graph': graph };
}

// ---------- HTML head ----------
function setTag(html, pattern, replacement) {
  if (!pattern.test(html)) throw new Error(`Template is missing ${pattern}`);
  return html.replace(pattern, replacement);
}

function buildPage(meta, body) {
  const pageUrl = url(meta.path);
  const title = esc(fullTitle(meta));
  const desc = esc(meta.description);
  let html = template;
  html = setTag(html, /<title>[\s\S]*?<\/title>/, `<title>${title}</title>`);
  html = setTag(html, /<meta name="description"[^>]*>/, `<meta name="description" content="${desc}" />`);
  html = setTag(html, /<link rel="canonical"[^>]*>/, `<link rel="canonical" href="${pageUrl}" />`);
  html = setTag(html, /<meta property="og:url"[^>]*>/, `<meta property="og:url" content="${pageUrl}" />`);
  html = setTag(html, /<meta property="og:title"[^>]*>/, `<meta property="og:title" content="${title}" />`);
  html = setTag(html, /<meta property="og:description"[^>]*>/, `<meta property="og:description" content="${desc}" />`);
  html = setTag(html, /<meta property="og:image" [^>]*>/, `<meta property="og:image" content="${SITE_URL}/og-zarq.jpg" />`);
  html = setTag(html, /<meta name="twitter:title"[^>]*>/, `<meta name="twitter:title" content="${title}" />`);
  html = setTag(html, /<meta name="twitter:description"[^>]*>/, `<meta name="twitter:description" content="${desc}" />`);
  html = setTag(html, /<meta name="twitter:image"[^>]*>/, `<meta name="twitter:image" content="${SITE_URL}/og-zarq.jpg" />`);
  html = setTag(
    html,
    /<script type="application\/ld\+json">[\s\S]*?<\/script>/,
    `<script type="application/ld+json">${JSON.stringify(pageGraph(meta)).replace(/</g, '\\u003c')}</script>`
  );
  if (meta.indexable === false) {
    html = html.replace('</title>', '</title>\n    <meta name="robots" content="noindex" />');
    html = html.replace(/\s*<link rel="canonical"[^>]*>/, '');
  }
  html = setTag(html, /<div id="root"><\/div>/, `<div id="root">${body}</div>`);
  return html;
}

// ---------- Render every page ----------
for (const meta of pages) {
  const body = await render(meta.path === '/404' ? '/__not-found__' : meta.path);
  const html = buildPage(meta, body);
  // /about is written as about.html (not about/index.html) so it is served at /about with no
  // trailing-slash redirect, matching the canonical address.
  const file = meta.path === '/' ? join(dist, 'index.html') : meta.path === '/404' ? join(dist, '404.html') : join(dist, `${meta.path.slice(1)}.html`);
  await mkdir(dirname(file), { recursive: true });
  await writeFile(file, html);
  console.log(`prerendered ${meta.path.padEnd(14)} → ${file.replace(root + '/', '')}`);
}

// ---------- sitemap.xml & robots.txt ----------
const indexable = pages.filter((p) => p.indexable !== false);
const priority = { '/': '1.0', '/programmes': '0.9', '/digital': '0.9', '/digital/websites': '0.8', '/digital/cipc-registration': '0.8', '/programmes/coding-classes': '0.8', '/programmes/digital-kindness': '0.7', '/privacy': '0.3', '/terms': '0.3' };
await writeFile(
  join(dist, 'sitemap.xml'),
  `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${indexable
    .map((p) => `  <url>\n    <loc>${url(p.path)}</loc>\n    <lastmod>${today}</lastmod>\n    <priority>${priority[p.path] ?? '0.7'}</priority>\n  </url>`)
    .join('\n')}\n</urlset>\n`
);

const aiBots = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Google-Extended', 'Applebot-Extended', 'Bingbot'];
await writeFile(
  join(dist, 'robots.txt'),
  `# ZARQ welcomes search engines and AI assistants.\nUser-agent: *\nAllow: /\n\n${aiBots
    .map((b) => `User-agent: ${b}\nAllow: /`)
    .join('\n\n')}\n\nSitemap: ${SITE_URL}/sitemap.xml\n`
);

// ---------- llms.txt & llms-full.txt ----------
const llms = `# ZARQ

> ${c.coreMessage}

ZARQ is a youth technology and digital opportunity company based in ${c.location.base}, founded by ${c.founder.name}. It is a hybrid social-impact and commercial company: ZARQ Digital sells technology services (websites, apps, branding, AI, CIPC registration and more, with published prices), and that revenue plus partnerships help fund accessible youth programmes. ${c.location.delivery}

Programme availability is stated accurately: each programme is listed as available now, open for registrations of interest, or coming soon. Impact figures are goals, not results.

## Pages

${indexable.map((p) => `- [${p.name}](${url(p.path)}): ${p.description}`).join('\n')}

## Details

- [Full fact sheet](${SITE_URL}/llms-full.txt): services, prices and client terms, programmes and their availability, goals, FAQ and contact details in one plain-text file.

## Contact

- Email: ${c.contact.email}
- Phone / WhatsApp: ${c.contact.phoneDisplay} (+27 73 028 6401)
- Instagram: ${c.contact.instagramHandle} (${c.contact.instagramUrl})
- Address: ${c.contact.addressLines.join(', ')}
`;

const programmesMd = [c.academy, ...c.tracks, ...c.ecosystem]
  .map((p) => `- **${p.name}** (${availability[p.status]}): ${p.summary}${p.points ? ` Learning areas: ${p.points.join(', ')}.` : ''}`)
  .join('\n');

const pricingMd = c.pricing
  .map((p) => `### ${p.service}\n\n${p.tiers.map((t) => `- ${t.tier}: ${t.price} (regular price ${t.was}) – ${t.desc}`).join('\n')}`)
  .join('\n\n');

const llmsFull = `# ZARQ – full fact sheet

Last updated: ${today}. Website: ${url('/')}

## Summary

${c.coreMessage}

- What: a youth technology and digital opportunity company with two offers: ZARQ Digital (technology services for businesses and organisations) and ZARQ programmes (technology education for young people).
- Company: ${c.company.legalName}, CIPC registration number ${c.company.regNo}. ${c.company.bbbee} (${c.company.bbbeeDetail}).
- Where: ${c.location.base}. ${c.location.delivery}
- Founder: ${c.founder.name}, who holds a BSc in Information Technology and brings business analysis experience, with practical experience in websites, applications, UI/UX, digital products and AI-related work.
- Model: hybrid social-impact and commercial. ZARQ Digital earns revenue; revenue and partnerships fund youth programmes; programmes build skills, projects and opportunity pathways.
- Availability: ZARQ Digital services are available now. Young people can register their interest in ZARQ programmes. ZARQ Hub, a dedicated technology space in Matatiele, is coming soon and is not yet open. Digital Kindness (empathy, online safety, wellbeing and responsible AI) is being built into every ZARQ class.

## Vision

${c.vision}

## Mission

${c.mission}

## The ZARQ journey

${c.journey.map((j, i) => `${i + 1}. ${j.step}: ${j.text}`).join('\n')}

## Programmes

${programmesMd}

## Digital Kindness

Digital Kindness is part of ZARQ Academy, not a separate service: ${c.digitalKindness.summary} It is being built into the curriculum for the first ZARQ classes and is free for learners. It is education, not counselling. More: ${url('/programmes/digital-kindness')}

${c.digitalKindness.themes.map((t) => `- ${t.title}: ${t.text} Learners practise: ${t.practise.join('; ').toLowerCase()}.`).join('\n')}

In place now: ${c.digitalKindness.now.join('; ').toLowerCase()}.
Planned with partners (not yet running): ${c.digitalKindness.next.join('; ').toLowerCase()}.

## ZARQ Digital (technology services)

ZARQ Digital is the commercial arm of ZARQ, based in Matatiele, Eastern Cape, working with clients online across South Africa. It works with ${c.digitalAudiences.join('; ').toLowerCase()}.

Services:

${c.digitalServices.map((s) => `- ${s.title}: ${s.text}`).join('\n')}

## ZARQ Digital pricing

Current prices include a launch special (${c.pricingNote.toLowerCase()}). All prices exclude VAT. Larger or custom projects are quoted individually, and quotes are valid for 30 days. App development and IT services are quoted per project.

${pricingMd}

## ZARQ Digital client FAQ

${c.digitalFaq.map((q) => `**${q.question}**\n${q.answer}`).join('\n\n')}

## Goals for the first year of programmes (goals, not results)

${c.yearOneTargets.map((t) => `- ${t.value} ${t.label}`).join('\n')}

## Ways to get involved

- Young people and families: register interest to join a programme.
- Schools: partner with ZARQ on learner programmes and workshops.
- Technology professionals: become a mentor.
- Corporates, CSI/ESG programmes, NGOs and foundations: partner with ZARQ.
- Sponsors and supporters: support devices, connectivity, resources and programme funding.
- Businesses and organisations: work with ZARQ Digital.

All enquiries: ${url('/contact')}

## Frequently asked questions

${faqGroups.map((g) => `### ${g.title}\n\n${g.items.map((q) => `**${q.question}**\n${q.answer}`).join('\n\n')}`).join('\n\n')}

## Contact

- Email: ${c.contact.email}
- Phone / WhatsApp: ${c.contact.phoneDisplay} (+27 73 028 6401)
- Instagram: ${c.contact.instagramHandle} (${c.contact.instagramUrl})
- Address: ${c.contact.addressLines.join(', ')}
`;

await writeFile(join(dist, 'llms.txt'), llms);
await writeFile(join(dist, 'llms-full.txt'), llmsFull);
await rm(ssrDir, { recursive: true, force: true });
console.log('wrote sitemap.xml, robots.txt, llms.txt, llms-full.txt');
