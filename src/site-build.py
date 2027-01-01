import html as html_lib
import json
import os
import re
from collection_data import DESIGNS, STANDARD_STYLES

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(ROOT)


def sign(no, id_, name, element, dates, start, end, theme, story, gift, specs):
    return {
        'no': no,
        'id': id_,
        'name': name,
        'element': element,
        'elementKey': element.lower(),
        'dates': dates,
        'start': list(start),
        'end': list(end),
        'theme': theme,
        'story': story,
        'gift': gift,
        'specs': specs,
        'warm': f'../photos/zodiac/warm-{no}.webp',
        'white': f'../photos/zodiac/white-{no}.webp',
    }


signs = [
    sign('01', 'aries', 'Aries', 'Fire', 'Mar 21 – Apr 19', (3, 21), (4, 19),
         'A brave beginning',
         'Peach and gold inclusions glow between soft lavender beads. A double-terminated clear quartz point gives the design a sense of direction, a little compass for the first day of something new.',
         'May each brave step bring you closer to where you want to be.',
         ['Lavender, red hematoid quartz, gold hematoid quartz — 12 mm',
          'Clear quartz double point — 9 × 11 × 16 mm',
          'Clear quartz spacers — 9 × 6 × 13 mm, 8 × 12 × 10 mm']),
    sign('02', 'taurus', 'Taurus', 'Earth', 'Apr 20 – May 20', (4, 20), (5, 20),
         'Joy at your own pace',
         'Butter-yellow fluorite meets two touches of pale aquamarine. Faceted clear quartz catches the light between round beads, a quiet detail for someone who notices the small pleasures of an ordinary day.',
         'May you always find a moment to sit in the sunshine.',
         ['Aquamarine, clear quartz, white azeztulite, yellow fluorite — 13 mm',
          'Clear quartz double point — 4 × 13 × 9 mm',
          'Faceted clear quartz — 10 × 10 × 12 mm']),
    sign('03', 'gemini', 'Gemini', 'Air', 'May 21 – Jun 21', (5, 21), (6, 21),
         'A thread of curiosity',
         'Pink, yellow, blue and lilac alternate with smoky quartz. A tiny ring of clear beads gives the eye a place to pause. For the friend with a hundred ideas and one they are ready to follow.',
         'May your curiosity always lead to a good story.',
         ['Star rose quartz, yellow fluorite, grapefruit rose quartz, aquamarine, clear quartz — 13 mm',
          'Smoky quartz, gold hematoid quartz, lavender — 12 mm',
          'Clear quartz bead ring — 4 mm']),
    sign('04', 'cancer', 'Cancer', 'Water', 'Jun 22 – Jul 22', (6, 22), (7, 22),
         'A place to come home to',
         'Pale aquamarine and moonstone meet the deeper flash of labradorite. A clear quartz cube looks like sea ice. The changing blues echo the tide, a reminder to save a little care for yourself.',
         'May the people you hold close hold you close, too.',
         ['Clear quartz bead ring — 4 mm',
          'Clear quartz — 8 mm, 12 mm',
          'Aquamarine — 10 mm, 13 mm',
          'Blue moonstone, labradorite — 12 mm',
          'Clear quartz cube — 9 × 9 × 9 mm']),
    sign('05', 'leo', 'Leo', 'Fire', 'Jul 23 – Aug 22', (7, 23), (8, 22),
         'Quiet confidence',
         'Golden tiger\u2019s eye shines among smoky quartz and wine-red garnet. A single purple lepidolite bead sits beside a slim gold-tone spacer. Bright and deep colors meet in a tribute to quiet confidence.',
         'May you feel as sure of yourself backstage as in the spotlight.',
         ['Lepidolite, yellow tower quartz, golden tiger\u2019s eye, white azeztulite — 13 mm',
          'Black-gold super seven, garnet — 12 mm',
          'Smoky quartz — 14 mm']),
    sign('06', 'virgo', 'Virgo', 'Earth', 'Aug 23 – Sep 22', (8, 23), (9, 22),
         'Room for imperfection',
         'Clear quartz spaces out lemon yellow, pale blue and grapefruit pink. A lone lilac kunzite bead breaks the pattern. It is a little celebration of the details that make an imperfect day beautiful.',
         'May you give yourself the same thoughtful care you give your work.',
         ['Clear quartz, aquamarine, kunzite — 12 mm',
          'Yellow fluorite, citrine, grapefruit rose quartz — 13 mm']),
    sign('07', 'libra', 'Libra', 'Air', 'Sep 23 – Oct 23', (9, 23), (10, 23),
         'A balance of your own',
         'Grapefruit pink and soft lilac meet clear quartz. A delicate ring of small beads faces a bold double point across the bracelet. The balance between them is a reminder to give your own wishes weight.',
         'May the choice that feels right to you have a voice, too.',
         ['Clear quartz bead ring — 4 mm',
          'Clear quartz, kunzite — 12 mm',
          'Grapefruit rose quartz — 13 mm',
          'Lavender — 11 mm',
          'Clear quartz double point — 9 × 11 × 18 mm']),
    sign('08', 'scorpio', 'Scorpio', 'Water', 'Oct 24 – Nov 22', (10, 24), (11, 22),
         'True to yourself',
         'Wine-red garnet sits among smoky brown beads and golden tiger\u2019s eye. Two freeform pieces of clear quartz open a small window of light in the darker palette, a symbol of space to call your own.',
         'May there always be room for the things that matter to you.',
         ['Freeform clear quartz — 3 × 12 × 12 mm',
          'Smoky quartz, yellow tower quartz, garnet — 12 mm',
          'Golden tiger\u2019s eye — 11 mm']),
    sign('09', 'sagittarius', 'Sagittarius', 'Fire', 'Nov 23 – Dec 21', (11, 23), (12, 21),
         'The open road',
         'A rose quartz double point sits across from a rounded pink block. A single aquamarine bead adds a patch of sky to the pink and lilac palette. A gift for someone ready to book that first ticket.',
         'May the places on your wish list become roads you have traveled.',
         ['Lavender, star rose quartz — 12 mm',
          'Grapefruit rose quartz, aquamarine, clear quartz — 13 mm',
          'Rose quartz nugget — 9 × 11 × 11 mm',
          'Rose quartz double point — 10 × 16 × 11 mm']),
    sign('10', 'capricorn', 'Capricorn', 'Earth', 'Dec 22 – Jan 19', (12, 22), (1, 19),
         'One step higher',
         'Polished black agate and smoky quartz frame a clear quartz cube. A fine gold-tone spacer catches the eye. The little cube suggests a stair, a tribute to the daily work behind a milestone.',
         'May you pause on the way up to see how far you have come.',
         ['White azeztulite — 13 mm',
          'Smoky quartz, black agate, clear quartz, black-gold super seven — 12 mm',
          'Clear quartz cube — 9 × 9 × 9 mm']),
    sign('11', 'aquarius', 'Aquarius', 'Air', 'Jan 20 – Feb 18', (1, 20), (2, 18),
         'A world of your own',
         'Pale yellow, pink and lavender circle a freeform piece of clear quartz. Its irregular silhouette fits easily among the rounds, a small portrait of individuality and belonging.',
         'May your most unusual ideas find people who understand them.',
         ['Clear quartz bead ring — 4 mm',
          'Clear quartz, grapefruit rose quartz, white azeztulite, citrine — 13 mm',
          'Lavender — 12 mm',
          'Freeform clear quartz — 11 × 11 × 14 mm']),
    sign('12', 'pisces', 'Pisces', 'Water', 'Feb 19 – Mar 20', (2, 19), (3, 20),
         'A tender dream',
         'Misty blue agate and aquamarine fade into lilac. The crisp outline of a rose quartz cube stands out among the soft colors, a symbol of staying tender while keeping your own boundaries.',
         'May you keep your dreams close and take care of the dreamer, too.',
         ['Aquamarine, grapefruit rose quartz — 13 mm',
          'Lavender, kunzite, citrine, black-gold super seven — 12 mm',
          'Blue lace agate — 11 mm',
          'Rose quartz cube — 11 × 11 × 11 mm',
          'Star rose quartz — 12 × 9 × 10 mm']),
]

by_id = {s['id']: s for s in signs}
elements = [
    ('fire', 'Fire', ['aries', 'leo', 'sagittarius']),
    ('earth', 'Earth', ['taurus', 'virgo', 'capricorn']),
    ('air', 'Air', ['gemini', 'libra', 'aquarius']),
    ('water', 'Water', ['cancer', 'scorpio', 'pisces']),
]


def read(name):
    with open(os.path.join(ROOT, name), encoding='utf-8') as f:
        return f.read()


def extract_faq(page_html):
    faq = []
    for m in re.finditer(r'<details[^>]*>\s*<summary>(.*?)</summary>\s*<p>(.*?)</p>\s*</details>', page_html, re.S):
        q = html_lib.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip()
        a = html_lib.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
        a = re.sub(r'\s+', ' ', a)
        faq.append({'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}})
    return faq


def faq_jsonld(page_html):
    qa = extract_faq(page_html)
    assert qa, 'no FAQ items found'
    return {'@type': 'FAQPage', 'mainEntity': qa}


def breadcrumb_jsonld(items):
    return {
        '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': name, 'item': url}
            for i, (name, url) in enumerate(items)
        ],
    }


# ---------- zodiac collection page ----------
groups_html = []
for key, name, ids in elements:
    cards = []
    for sid in ids:
        s = by_id[sid]
        cards.append(f'''<div class="p-card" id="{s['id']}" data-sign="{s['id']}" tabindex="0" role="button" aria-label="Read the story of {s['name']}">
          <div class="p-media"><img src="{s['warm']}" alt="{s['name']} crystal bracelet styled in warm light" loading="lazy" decoding="async" width="400" height="500"><div class="p-view">Read the story →</div></div>
          <div class="p-dates">{s['dates']}</div>
          <h3>{s['name']}</h3>
          <div class="p-theme">{s['theme']}</div>
        </div>''')
    names = ' · '.join(by_id[i]['name'] for i in ids)
    groups_html.append(f'''<div class="group" id="{key}" data-el="{key}">
        <div class="group-head"><h3>{name}</h3><div class="rule"></div><span>{names}</span></div>
        <div class="group-grid">
          {''.join(cards)}
        </div>
      </div>''')

jsonld = {
    '@context': 'https://schema.org',
    '@graph': [
        {
            '@type': 'Organization',
            'name': 'Donghai Gems',
            'url': 'https://donghaigems.com/',
            'email': 'hello@donghaigems.com',
            'description': 'Wholesale crystal bracelets from Donghai, Jiangsu, China.',
            'address': {
                '@type': 'PostalAddress',
                'addressLocality': 'Lianyungang',
                'addressRegion': 'Jiangsu',
                'addressCountry': 'CN',
            },
        },
        {
            '@type': 'CollectionPage',
            'name': 'Zodiac Crystal Bracelets',
            'url': 'https://donghaigems.com/zodiac/',
            'description': 'Twelve zodiac crystal bracelet designs across fire, earth, air and water.',
            'isPartOf': {'@type': 'WebSite', 'name': 'Donghai Gems', 'url': 'https://donghaigems.com/'},
            'mainEntity': {
                '@type': 'ItemList',
                'numberOfItems': len(signs),
                'itemListElement': [
                    {
                        '@type': 'ListItem',
                        'position': i + 1,
                        'name': f"{s['name']} Crystal Bracelet",
                        'url': f"https://donghaigems.com/zodiac/#{s['id']}",
                    }
                    for i, s in enumerate(signs)
                ],
            },
        },
    ],
}

zodiac_tpl = read('site-index.template.html')
jsonld['@graph'].append(faq_jsonld(zodiac_tpl))
jsonld['@graph'].append(breadcrumb_jsonld([
    ('Home', 'https://donghaigems.com/'),
    ('Zodiac Crystal Bracelets', 'https://donghaigems.com/zodiac/'),
]))
zodiac_html = zodiac_tpl
zodiac_html = zodiac_html.replace('__GROUPS__', '\n      '.join(groups_html))
zodiac_html = zodiac_html.replace('__SIGNS__', json.dumps(signs, ensure_ascii=False))
zodiac_html = zodiac_html.replace('__JSONLD__', json.dumps(jsonld, ensure_ascii=False))
zodiac_html = zodiac_html.replace('/*__APP__*/', read('site-app.js'))
for leftover in ('__GROUPS__', '__SIGNS__', '__JSONLD__', '/*__APP__*/'):
    assert leftover not in zodiac_html, leftover
os.makedirs(os.path.join(REPO, 'zodiac'), exist_ok=True)
with open(os.path.join(REPO, 'zodiac', 'index.html'), 'w', encoding='utf-8') as f:
    f.write(zodiac_html)
print('wrote zodiac/index.html', len(zodiac_html), 'chars')

# ---------- homepage ----------
featured_ids = ['aries', 'taurus', 'gemini', 'cancer']
featured_html = []
for sid in featured_ids:
    s = by_id[sid]
    featured_html.append(f'''<a class="feature-card" href="zodiac/#{s['id']}">
        <div class="p-media"><img src="photos/zodiac/warm-{s['no']}.webp" alt="{s['name']} crystal bracelet styled in warm light" loading="lazy" decoding="async" width="400" height="500"><div class="p-view">Open in collection →</div></div>
        <div class="p-dates">{s['element']} sign · {s['dates']}</div>
        <h3>{s['name']}</h3>
        <div class="p-theme">{s['theme']}</div>
      </a>''')

sign_index_html = '<nav class="sign-index" aria-label="All twelve zodiac signs"><span>All twelve:</span>' + ''.join(f'<a href="zodiac/#{s["id"]}">{s["name"]}</a>' for s in signs) + '</nav>'

std_tiles_html = []
for s in STANDARD_STYLES:
    main = f"photos/standard/{s['id']}-1.webp"
    white = f"photos/standard/{s['id']}-white.webp"
    std_tiles_html.append(f'''<a class="std-tile" href="standard/#{s['id']}">
        <div class="std-media"><img class="std-main" src="{main}" alt="{s['name']} crystal bracelet" loading="lazy" decoding="async" width="400" height="400"><img class="std-white" src="{white}" alt="" loading="lazy" decoding="async" width="400" height="400"><span class="std-view">View details →</span></div>
        <div class="std-meta"><span class="stone-dot" style="background:{s['dot']}"></span>{s['no']} · Single stone</div>
        <h3>{s['name']}</h3>
        <div class="std-theme">{s['theme']}</div>
      </a>''')

design_links_html = '<nav class="design-links" aria-label="All seven new designs"><span>All seven:</span>' + ''.join(f'<a href="designs/#{d["id"]}">{d["no"]} {d["name"]}</a>' for d in DESIGNS) + '</nav>'

home_tpl = read('home.template.html')
home_jsonld = {
    '@context': 'https://schema.org',
    '@graph': [
        {
            '@type': 'Organization',
            'name': 'Donghai Gems',
            'url': 'https://donghaigems.com/',
            'email': 'hello@donghaigems.com',
            'description': 'Wholesale crystal bracelets from Donghai, Jiangsu, China.',
            'address': {
                '@type': 'PostalAddress',
                'addressLocality': 'Lianyungang',
                'addressRegion': 'Jiangsu',
                'addressCountry': 'CN',
            },
        },
        {'@type': 'WebSite', 'name': 'Donghai Gems', 'url': 'https://donghaigems.com/'},
        faq_jsonld(home_tpl),
    ],
}
home_html = home_tpl
home_html = home_html.replace('__JSONLD__', json.dumps(home_jsonld, ensure_ascii=False))
home_html = home_html.replace('__FEATURED__', '\n      '.join(featured_html))
home_html = home_html.replace('__SIGNINDEX__', sign_index_html)
home_html = home_html.replace('__STD_TILES__', '\n      '.join(std_tiles_html))
home_html = home_html.replace('__DESIGN_LINKS__', design_links_html)
home_html = home_html.replace('/*__APP__*/', read('home-app.js'))
for leftover in ('__FEATURED__', '__SIGNINDEX__', '__STD_TILES__', '__DESIGN_LINKS__', '__JSONLD__', '/*__APP__*/'):
    assert leftover not in home_html, leftover
with open(os.path.join(REPO, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(home_html)
print('wrote index.html', len(home_html), 'chars')


# ---------- new designs page ----------
designs_rows_html = []
designs_index_html = []
for i, d in enumerate(DESIGNS):
    flip = ' flip' if i % 2 else ''
    imgs = d['images']
    main_fn, main_alt = imgs[0]
    thumbs = []
    for j, (fn, alt) in enumerate(imgs):
        active = ' class="active"' if j == 0 else ''
        thumbs.append(f'<button type="button"{active} data-src="../photos/new/{fn}" data-alt="{alt}" aria-label="Show photo {j + 1} of {d["name"]}"><img src="../photos/new/{fn}" alt="" width="64" height="64" loading="lazy"></button>')
    specs = '\n'.join(f'          <li>{x}</li>' for x in d['specs'])
    caption = f'\n        <p class="dz-caption">{d["caption"]}</p>' if d.get('caption') else ''
    dots = ''.join(f'<i style="background:{c}"></i>' for c in d['dots'])
    note = f'Interested in {d["name"]}. Please send prices and lead time.'
    designs_rows_html.append(f'''<div class="dz-row{flip}" id="{d['id']}">
      <div class="dz-gallery" data-gallery>
        <div class="dz-main"><img id="main-{d['id']}" src="../photos/new/{main_fn}" alt="{main_alt}" width="800" height="800" loading="lazy" decoding="async"></div>
        <div class="dz-thumbs" role="group" aria-label="{d['name']} photos">
          {chr(10).join('          ' + t for t in thumbs).strip()}
        </div>{caption}
      </div>
      <div class="dz-body">
        <div class="dz-meta"><span class="dz-dots" aria-hidden="true">{dots}</span>{d['no']} · {d['cn']}</div>
        <h3>{d['name']}</h3>
        <div class="dz-theme">{d['theme']}</div>
        <p class="dz-story">{d['story']}</p>
        <h4>Stones &amp; sizes <small>Approximate; supplier naming</small></h4>
        <ul class="dz-specs">
{specs}
        </ul>
        <div class="dz-actions">
          <a class="btn" href="#contact" data-ask="{d['name']}" data-note="{note}">Ask about {d['name']}</a>
          <span class="micro">30 pieces minimum · mixed sizes fine</span>
        </div>
      </div>
    </div>''')
    designs_index_html.append(f'<a href="#{d["id"]}"><b>{d["no"]}</b>{d["name"]}</a>')

designs_names = ', '.join(d['name'] for d in DESIGNS[:-1]) + ' and ' + DESIGNS[-1]['name']
designs_jsonld = {
    '@context': 'https://schema.org',
    '@graph': [
        {
            '@type': 'Organization',
            'name': 'Donghai Gems',
            'url': 'https://donghaigems.com/',
            'email': 'hello@donghaigems.com',
            'description': 'Wholesale crystal bracelets from Donghai, Jiangsu, China.',
            'address': {
                '@type': 'PostalAddress',
                'addressLocality': 'Lianyungang',
                'addressRegion': 'Jiangsu',
                'addressCountry': 'CN',
            },
        },
        {
            '@type': 'CollectionPage',
            'name': 'New Designs',
            'url': 'https://donghaigems.com/designs/',
            'description': f'Seven new crystal bracelet designs from Donghai: {designs_names}.',
            'isPartOf': {'@type': 'WebSite', 'name': 'Donghai Gems', 'url': 'https://donghaigems.com/'},
            'mainEntity': {
                '@type': 'ItemList',
                'numberOfItems': len(DESIGNS),
                'itemListElement': [
                    {
                        '@type': 'ListItem',
                        'position': i + 1,
                        'name': f"{d['name']} Crystal Bracelet",
                        'url': f"https://donghaigems.com/designs/#{d['id']}",
                    }
                    for i, d in enumerate(DESIGNS)
                ],
            },
        },
    ],
}

designs_tpl = read('designs.template.html')
designs_jsonld['@graph'].append(faq_jsonld(designs_tpl))
designs_jsonld['@graph'].append(breadcrumb_jsonld([
    ('Home', 'https://donghaigems.com/'),
    ('New Designs', 'https://donghaigems.com/designs/'),
]))
designs_html = designs_tpl
designs_html = designs_html.replace('__DESIGN_ROWS__', '\n\n    '.join(designs_rows_html))
designs_html = designs_html.replace('__DESIGN_INDEX__', '\n      '.join(designs_index_html))
designs_html = designs_html.replace('__JSONLD__', json.dumps(designs_jsonld, ensure_ascii=False))
designs_html = designs_html.replace('/*__APP__*/', read('designs-app.js'))
for leftover in ('__DESIGN_ROWS__', '__DESIGN_INDEX__', '__JSONLD__', '/*__APP__*/'):
    assert leftover not in designs_html, leftover
os.makedirs(os.path.join(REPO, 'designs'), exist_ok=True)
with open(os.path.join(REPO, 'designs', 'index.html'), 'w', encoding='utf-8') as f:
    f.write(designs_html)
print('wrote designs/index.html', len(designs_html), 'chars')


# ---------- standard styles page ----------
std_cards_html = []
std_data = []
for s in STANDARD_STYLES:
    imgs = [{'src': f'../photos/standard/{fn}', 'alt': alt} for fn, alt in s['images']]
    main = imgs[0]
    std_cards_html.append(f'''<div class="p-card" id="{s['id']}" data-stone="{s['id']}" tabindex="0" role="button" aria-label="View {s['name']} details">
          <div class="p-media"><img src="{main['src']}" alt="{main['alt']}" loading="lazy" decoding="async" width="400" height="400"><img class="p-white" src="../photos/standard/{s['id']}-white.webp" alt="" loading="lazy" decoding="async" width="400" height="400"><div class="p-view">View details →</div></div>
          <div class="p-dates"><span class="stone-dot" style="background:{s['dot']}"></span>{s['no']} · Standard</div>
          <h3>{s['name']}</h3>
          <div class="p-theme">{s['theme']}</div>
        </div>''')
    std_data.append({
        'id': s['id'],
        'no': s['no'],
        'name': s['name'],
        'stone': s['stone'],
        'dot': s['dot'],
        'theme': s['theme'],
        'desc': s['desc'],
        'images': imgs,
    })

standard_jsonld = {
    '@context': 'https://schema.org',
    '@graph': [
        {
            '@type': 'Organization',
            'name': 'Donghai Gems',
            'url': 'https://donghaigems.com/',
            'email': 'hello@donghaigems.com',
            'description': 'Wholesale crystal bracelets from Donghai, Jiangsu, China.',
            'address': {
                '@type': 'PostalAddress',
                'addressLocality': 'Lianyungang',
                'addressRegion': 'Jiangsu',
                'addressCountry': 'CN',
            },
        },
        {
            '@type': 'CollectionPage',
            'name': 'Standard Styles',
            'url': 'https://donghaigems.com/standard/',
            'description': 'Nine single-stone crystal bracelet styles from Donghai, Jiangsu: clear quartz, Himalayan clear quartz, white labradorite, smoky quartz, amethyst, rose quartz, strawberry quartz, citrine and aquamarine.',
            'isPartOf': {'@type': 'WebSite', 'name': 'Donghai Gems', 'url': 'https://donghaigems.com/'},
            'mainEntity': {
                '@type': 'ItemList',
                'numberOfItems': len(STANDARD_STYLES),
                'itemListElement': [
                    {
                        '@type': 'ListItem',
                        'position': i + 1,
                        'name': f"{s['name']} Crystal Bracelet",
                        'url': f"https://donghaigems.com/standard/#{s['id']}",
                    }
                    for i, s in enumerate(STANDARD_STYLES)
                ],
            },
        },
    ],
}

standard_tpl = read('standard.template.html')
standard_jsonld['@graph'].append(faq_jsonld(standard_tpl))
standard_jsonld['@graph'].append(breadcrumb_jsonld([
    ('Home', 'https://donghaigems.com/'),
    ('Standard Styles', 'https://donghaigems.com/standard/'),
]))
standard_html = standard_tpl
standard_html = standard_html.replace('__STD_CARDS__', '\n        '.join(std_cards_html))
standard_html = standard_html.replace('__JSONLD__', json.dumps(standard_jsonld, ensure_ascii=False))
standard_html = standard_html.replace('/*__APP__*/', read('standard-app.js').replace('__STD_DATA__', json.dumps(std_data, ensure_ascii=False)))
for leftover in ('__STD_CARDS__', '__STD_DATA__', '__JSONLD__', '/*__APP__*/'):
    assert leftover not in standard_html, leftover
os.makedirs(os.path.join(REPO, 'standard'), exist_ok=True)
with open(os.path.join(REPO, 'standard', 'index.html'), 'w', encoding='utf-8') as f:
    f.write(standard_html)
print('wrote standard/index.html', len(standard_html), 'chars')


# ---------- branded 404 page ----------
not_found_html = read('404.template.html')
with open(os.path.join(REPO, '404.html'), 'w', encoding='utf-8') as f:
    f.write(not_found_html)
print('wrote 404.html', len(not_found_html), 'chars')
