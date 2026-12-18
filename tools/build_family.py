"""Builds the static pages for olivierifamily.com into olivieri-projects/olivierifamily/."""
from pathlib import Path

OUT = Path('/home/claude/olivieri-projects/olivierifamily')

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&amp;family=Nunito+Sans:wght@400;700&amp;display=swap">')


def page(title, description, body, current='', canonical='/'):
    nav = [('/', 'Home', 'home'), ('/memoriam/', 'In Memoriam', 'memoriam')]
    nav_html = '\n        '.join(
        f'<a href="{href}"{" aria-current=\"page\"" if key == current else ""}>{label}</a>'
        for href, label, key in nav)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="https://olivierifamily.com{canonical}">
<link rel="icon" type="image/png" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://olivierifamily.com/assets/plate.webp">
{FONTS}
<link rel="stylesheet" href="/assets/site.css?v=3">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="tiles" aria-hidden="true"></div>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/">The Olivieri Family</a>
    <nav class="nav" aria-label="Main">
        {nav_html}
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <p>The Olivieri Family</p>
    <a href="/webmail">Family email (webmail)</a>
  </div>
</footer>
</body>
</html>
"""


MEMORIALS = [
    {
        'slug': 'vinnie-olivieri',
        'branch': 'Olivieri family',
        'name': 'Vincent James \u201cVinnie\u201d Olivieri',
        'years': '1956 \u2013 2025',
        'photo': '/assets/vinnie-olivieri.webp',
        'alt': 'Vincent \u201cVinnie\u201d Olivieri',
        'line': 'Born in Brooklyn, he found his true calling behind the bar, where his sense of humor and quick wit turned strangers into friends.',
    },
    {
        'slug': 'mary-olivieri',
        'branch': 'Olivieri family',
        'name': 'Mary Louise Olivieri',
        'years': '1934 \u2013 2025',
        'photo': '/assets/mary-olivieri.webp',
        'alt': 'Mary Louise Olivieri',
        'line': 'Born in Brooklyn, she married her childhood sweetheart Jimmy in 1954 and devoted herself to raising their family. She is remembered for her smile, her grace and her gentle wisdom.',
    },
    {
        'slug': 'thomas-sepe',
        'branch': 'Sepe family',
        'name': 'Thomas Francis \u201cTom\u201d Sepe',
        'years': '1930 \u2013 2024',
        'photo': '/assets/thomas-sepe.webp',
        'pos': 'center 38%',
        'alt': 'Thomas \u201cTom\u201d Sepe in his Navy officer\u2019s uniform',
        'line': 'A Navy deep-sea diver in the Korean War, an artist known for his five-minute sketches, and Dot\u2019s husband of 65 years.',
    },
    {
        'slug': 'dorothy-sepe',
        'branch': 'Sepe family',
        'name': 'Dorothy Marie \u201cDot\u201d Sepe',
        'years': '1933 \u2013 2018',
        'photo': '/assets/dorothy-sepe.webp',
        'pos': 'center 30%',
        'alt': 'Dorothy \u201cDot\u201d Sepe',
        'line': 'Born in Ithaca, she taught art in the Webster Groves schools for 15 years, raised seven sons with Tom, and drew pastel portraits of her grandchildren.',
    },
    {
        'slug': 'vincent-olivieri',
        'branch': 'Olivieri family',
        'name': 'Vincent J. \u201cJimmy\u201d Olivieri',
        'years': '1932 \u2013 2017',
        'photo': '/assets/vincent-olivieri-600.webp',
        'alt': 'Vincent \u201cJimmy\u201d Olivieri',
        'line': 'Born in Brooklyn and raised in the family grocery store, he served as an Army infantry sergeant in Korea and was married to Mary for 63 years.',
    },
]


def card(m):
    return f"""      <article class="card">
        {f'<img src="{m["photo"]}" alt="{m["alt"]}" width="600" height="450" loading="lazy"{(' style="object-position: ' + m['pos'] + '"') if m.get('pos') else ''}>' if m.get('photo') else f'<div class="monogram" aria-hidden="true">{m["initials"]}</div>'}
        <h3><a href="/memoriam/{m['slug']}/">{m['name']}</a></h3>
        <p class="years">{m['years']}</p>
        <p class="branch">{m['branch']}</p>
        <p>{m['line']}</p>
        <a class="read" href="/memoriam/{m['slug']}/">Read obituary</a>
      </article>"""


cards = '\n'.join(card(m) for m in MEMORIALS)

home = f"""<section class="hero">
  <div class="wrap">
    <div class="hero-panel">
      <div class="hero-text">
        <p class="eyebrow">La famiglia</p>
        <h1>The Olivieri Family</h1>
        <p class="lede">A gathering place for our family: to remember those we have lost and share the news that matters.</p>
      </div>
      <img class="plate" src="/assets/plate.webp" alt="A majolica plate painted with an olive branch" width="360" height="360">
    </div>
  </div>
</section>
<section class="section" aria-labelledby="memoriam-h">
  <div class="wrap">
    <div class="section-head">
      <h2 id="memoriam-h">In Memoriam</h2>
      <a class="more" href="/memoriam/">All memorials</a>
    </div>
    <div class="cards">
{cards}
    </div>
  </div>
</section>"""

memoriam = f"""<section class="section" style="padding-top: 40px">
  <div class="wrap">
    <div class="section-head">
      <h1 class="serif" style="margin: 0; font-size: 48px; color: var(--blue); line-height: 1.1">In Memoriam</h1>
    </div>
    <p style="margin: 0 0 36px; max-width: 640px; color: var(--muted)">Remembering the Olivieri family and the families joined to ours.</p>
    <div class="cards">
{cards}
    </div>
  </div>
</section>"""

vincent = """<article class="obit">
  <div class="wrap narrow">
    <p class="crumb"><a href="/memoriam/">&larr; In Memoriam</a></p>
    <header class="obit-head">
      <img class="obit-photo" src="/assets/vincent-olivieri.webp" alt="Vincent &ldquo;Jimmy&rdquo; Olivieri" width="240" height="240">
      <div>
        <h1>Vincent J. &ldquo;Jimmy&rdquo; Olivieri</h1>
        <p class="obit-dates">January 1, 1932 &ndash; May 4, 2017</p>
        <p class="branch">Olivieri family</p>
      </div>
    </header>
    <div class="obit-body">
      <p>Vincent J. Olivieri, known as Jimmy, was born on New Year&rsquo;s Day 1932 in Brooklyn, New York, to Teresa and Massamino Olivieri. He grew up working alongside his family in their grocery store, starting when he was still a young boy.</p>

      <h2>Service</h2>
      <p>During the Korean War, Jimmy served as a sergeant in a U.S. Army infantry division and spent ten months in combat in North Korea.</p>

      <h2>Family</h2>
      <p>In 1954 he married <a href="/memoriam/mary-olivieri/">Mary Morelli</a>, his childhood sweetheart. They shared 63 years of marriage. He was survived by Mary, their four children, a son-in-law, a grandchild and a great-grandchild.</p>

      <h2>Work</h2>
      <p>For many years Jimmy worked as a custodial engineer for the New York City Board of Education.</p>

      <h2>Services</h2>
      <p>Friends and family gathered for a visitation on May 8, 2017, at Memorial Park Funeral Home in St. Petersburg, Florida, and for a celebration of his life on May 13, 2017, at Christian Family Church in Tampa.</p>
      <p>The family asked that, in place of flowers, gifts be made in his memory to St. Jude Children&rsquo;s Research Hospital. They also gave thanks for the care and support of Suncoast Hospice, Bayfront Health and Christian Family Church.</p>

      <p class="note">This remembrance was written for our family site from his obituary. The original obituary was published by <a href="https://www.memorialparkfuneralhome.com/obituaries/vincent-olivieri-2/obituary">Memorial Park Funeral Home</a>.</p>
    </div>
  </div>
</article>"""

mary = """<article class="obit">
  <div class="wrap narrow">
    <p class="crumb"><a href="/memoriam/">&larr; In Memoriam</a></p>
    <header class="obit-head">
      <img class="obit-photo" src="/assets/mary-olivieri.webp" alt="Mary Louise Olivieri" width="240" height="240" style="object-position: center 30%">
      <div>
        <h1>Mary Louise Olivieri</h1>
        <p class="obit-maiden">n&eacute;e Morelli</p>
        <p class="obit-dates">March 18, 1934 &ndash; March 21, 2025</p>
        <p class="branch">Olivieri family</p>
      </div>
    </header>
    <div class="obit-body">
      <p>Mary Louise Olivieri was born on March 18, 1934, in Brooklyn, New York, the daughter of Louis and Mildred Morelli. She died at home in Seffner, Florida, on March 21, 2025, at the age of 91.</p>

      <h2>A life together</h2>
      <p>In 1954 Mary married her childhood sweetheart, <a href="/memoriam/vincent-olivieri/">Vincent &ldquo;Jimmy&rdquo; Olivieri</a>. They shared 63 years of marriage, and she gave herself wholeheartedly to raising their family.</p>
      <p>Those who knew her remember her smile, her grace and her joy, the gratitude and love she showed, her wise, gentle spirit, and her laughter.</p>

      <h2>Family</h2>
      <p>Mary was preceded in death by her husband, Jimmy; her infant son, James; her parents, Louis and Mildred Morelli; and her brothers, Ralph and Louis Morelli.</p>
      <p>She is survived by her sister, Mildred; her brother-in-law, Vincent; her children, <a href="/memoriam/vinnie-olivieri/">Vincent</a>, John, Christine and Laura, and Laura&rsquo;s husband, Greg; her grandson, Timothy; her great-grandchild, Eliyana; and Kyle, her grandchild by heart.</p>

      <h2>Celebration of life</h2>
      <p>Family and friends gathered to celebrate her life on April 26, 2025, at Hillsboro Memorial Funeral Home in Brandon, Florida.</p>
      <p>In place of flowers, the family asked that gifts be made in her memory to the Ronald McDonald House in Tampa. They are deeply grateful to her caregiver, Jenna Coronado, and to the Sapphire Team at Lifepath Hospice for their care.</p>

      <p class="note">The original obituary was published by <a href="https://www.dignitymemorial.com/obituaries/brandon-fl/mary-olivieri-12295477">Dignity Memorial</a>.</p>
    </div>
  </div>
</article>"""

(OUT / 'memoriam' / 'mary-olivieri').mkdir(parents=True, exist_ok=True)
(OUT / 'memoriam' / 'mary-olivieri' / 'index.html').write_text(page('Mary Louise Olivieri (1934\u20132025) \u2013 The Olivieri Family', 'Remembering Mary Louise Olivieri (n\u00e9e Morelli) of Brooklyn, New York, 1934\u20132025.', mary, 'memoriam', '/memoriam/mary-olivieri/'))
vinnie = """<article class="obit">
  <div class="wrap narrow">
    <p class="crumb"><a href="/memoriam/">&larr; In Memoriam</a></p>
    <header class="obit-head">
      <img class="obit-photo" src="/assets/vinnie-olivieri.webp" alt="Vincent &ldquo;Vinnie&rdquo; Olivieri" width="240" height="240" style="object-position: center 25%">
      <div>
        <h1>Vincent James &ldquo;Vinnie&rdquo; Olivieri</h1>
        <p class="obit-dates">December 28, 1956 &ndash; May 21, 2025</p>
        <p class="branch">Olivieri family</p>
      </div>
    </header>
    <div class="obit-body">
      <p>Vincent James &ldquo;Vinnie&rdquo; Olivieri died unexpectedly on Wednesday, May 21, 2025, in Valrico, FL, at the age of 68.</p>
      <p>Vinnie is survived by his siblings Christine, John, and Laura and her husband Greg (Tampa, FL); his son, Timothy of Dryden, NY; and his granddaughter, Eliyana of Ithaca, NY. He was preceded in death by his parents, <a href="/memoriam/vincent-olivieri/">Vincent</a> and <a href="/memoriam/mary-olivieri/">Mary</a> Olivieri, and his brother, James.</p>
      <p>Vinnie was born on December 28, 1956, in Brooklyn, NY, to Vincent and Mary (n&eacute;e Morelli) Olivieri. After graduating from high school he briefly pursued a career with the New York City Board of Education and then in harness racing. He later discovered his true calling behind the bar, where his sense of humor, quick wit, and unmatched ability to connect with people made him a natural. After relocating to Florida, he embraced the sunshine, beach life, trivia nights, and the simple joy of talking with people and making them laugh.</p>
      <p>Vinnie had a way of turning strangers into friends. He loved the beach, good food, good laughs, the New York Mets and lively conversation more than just about anything. He wasn&rsquo;t one for pretense. He valued kindness, laughter, and the moments that brought people together.</p>
      <p>A celebration of Vinnie&rsquo;s life was held on Saturday, June 7, 2025, at the Strawberry Ridge Clubhouse in Valrico, FL. The family would like to give special thanks to everyone who has expressed their support and love and the first responders of Hillsborough County Fire Rescue.</p>
      <p>In lieu of flowers, the family suggests honoring Vinnie&rsquo;s memory in a way he would have appreciated: buy yourself something that brings you joy, tip your server like a legend, or support your favorite cause.</p>

      <p class="note">This obituary was also published by <a href="https://www.dignitymemorial.com/obituaries/brandon-fl/vincent-olivieri-12387454">Dignity Memorial</a>.</p>
    </div>
  </div>
</article>"""

(OUT / 'memoriam' / 'vinnie-olivieri').mkdir(parents=True, exist_ok=True)
(OUT / 'memoriam' / 'vinnie-olivieri' / 'index.html').write_text(page('Vincent James \u201cVinnie\u201d Olivieri (1956\u20132025) \u2013 The Olivieri Family', 'Remembering Vincent James \u201cVinnie\u201d Olivieri of Brooklyn, New York, 1956\u20132025.', vinnie, 'memoriam', '/memoriam/vinnie-olivieri/'))
thomas = """<article class="obit">
  <div class="wrap narrow">
    <p class="crumb"><a href="/memoriam/">&larr; In Memoriam</a></p>
    <header class="obit-head">
      <img class="obit-photo" src="/assets/thomas-sepe.webp" alt="Thomas &ldquo;Tom&rdquo; Sepe in his Navy officer&rsquo;s uniform" width="240" height="240" style="object-position: center 38%">
      <div>
        <h1>Thomas Francis &ldquo;Tom&rdquo; Sepe</h1>
        <p class="obit-dates">August 18, 1930 &ndash; April 29, 2024</p>
        <p class="branch">Sepe family</p>
      </div>
    </header>
    <div class="obit-body">
      <p>Tom Sepe was born on Long Island, New York, on August 18, 1930. He grew up loving the sea and sports: he fished offshore, worked summers as a lifeguard at Jones Beach, and made regular trips to see relatives in Coney Island. He went on to study art at Buffalo State Teachers College.</p>

      <h2>Navy service</h2>
      <p>Tom served in the U.S. Navy, rising to the rank of lieutenant. He was a hard-hat deep-sea diver and served on minesweeping duty during the Korean War.</p>

      <h2>Family and work</h2>
      <p>He married <a href="/memoriam/dorothy-sepe/">Dorothy &ldquo;Dot&rdquo; Seymour</a>, and they shared 65 years together. Tom began his career at the insurance company MONY, and in 1960 he and Dot moved to St. Louis with their four young sons; three more boys followed. He later sold property at Lake Perry in Perryville, Missouri, and eventually retired from Clayton Brokerage.</p>

      <h2>Community and faith</h2>
      <p>Tom was a fixture of the Webster Groves community. He volunteered with the Cub Scouts and Boy Scouts, belonged to the Order of the Arrow, served as PTA president at Edgar Road School, and sat on several local planning committees. He was a long-time parishioner of Annunciation Church.</p>

      <h2>The artist and the wit</h2>
      <p>Art stayed with him all his life. He was known for his quick &ldquo;five-minute sketches,&rdquo; showed his work at local art events and now and then took home a prize. He even had business cards printed that named him a creative genius. He had a quick wit and a joke for anyone who would listen. He loved dogs, had no use for cats, and for a short time owned a very large donkey named Poncho.</p>

      <h2>Family</h2>
      <p>Tom was preceded in death by his wife, Dot, and his eldest son, Michael (Patty). He is survived by his sons Jim (Teri), Scot (Jean), Peter (Holly), Jayson (Karen), Kelly (Kim) and Paul (Susan); 23 grandchildren and step-grandchildren; and 25 great-grandchildren.</p>

      <h2>Services</h2>
      <p>Tom died on April 29, 2024, at the age of 93. Visitation was held May 9, 2024, at Kutis Affton Chapel, and his funeral Mass was celebrated the next day at Annunciation Catholic Church. He was laid to rest at Jefferson Barracks National Cemetery. The family asked that memorial gifts be made to the Alzheimer&rsquo;s Association.</p>

      <p class="note">This remembrance was written for our family site from his obituary. The original obituary was published by <a href="https://kutisfuneralhomes.com/sepe-thomas-francis-tom/">Kutis Funeral Homes</a>.</p>
    </div>
  </div>
</article>"""

(OUT / 'memoriam' / 'thomas-sepe').mkdir(parents=True, exist_ok=True)
(OUT / 'memoriam' / 'thomas-sepe' / 'index.html').write_text(page('Thomas Francis \u201cTom\u201d Sepe (1930\u20132024) \u2013 The Olivieri Family', 'Remembering Thomas Francis \u201cTom\u201d Sepe, 1930\u20132024: Navy diver, artist and father of seven.', thomas, 'memoriam', '/memoriam/thomas-sepe/'))
dorothy = """<article class="obit">
  <div class="wrap narrow">
    <p class="crumb"><a href="/memoriam/">&larr; In Memoriam</a></p>
    <header class="obit-head">
      <img class="obit-photo" src="/assets/dorothy-sepe.webp" alt="Dorothy &ldquo;Dot&rdquo; Sepe" width="240" height="240" style="object-position: center 30%">
      <div>
        <h1>Dorothy Marie &ldquo;Dot&rdquo; Sepe</h1>
        <p class="obit-maiden">n&eacute;e Seymour</p>
        <p class="obit-dates">April 8, 1933 &ndash; January 16, 2018</p>
        <p class="branch">Sepe family</p>
      </div>
    </header>
    <div class="obit-body">
      <p>Dorothy Marie Seymour, known to everyone as Dot, was born on April 8, 1933, in Ithaca, New York, to Ralph and Blanche Seymour. She died at home on January 16, 2018, after a long illness, at the age of 84.</p>

      <h2>Tom and the boys</h2>
      <p>Dot met <a href="/memoriam/thomas-sepe/">Tom Sepe</a> while both were students at Buffalo State Teachers College, and they went on to share 65 years of marriage. In 1958 the family moved from Ithaca to Webster Groves, Missouri, where Dot and Tom raised their seven sons and made their home for decades. She spent her last three years at the Villas at Bethesda in Kirkwood.</p>
      <p>She loved her sons and her daughters-in-law dearly, and she raised her boys to live by the Golden Rule.</p>

      <h2>Teacher</h2>
      <p>Dot earned her bachelor&rsquo;s and master&rsquo;s degrees at Webster University and spent 15 years teaching in the Webster Groves School District. She began as a traveling art teacher at Edgar Road and Clark elementary schools, then taught at Plymouth Junior High and finally at Bristol Elementary, retiring in 1993.</p>

      <h2>The things she loved</h2>
      <p>Dot grew cut-flower gardens and was a gifted seamstress who sewed her own wedding dress on a vintage Singer. She drew large pastel portraits of her grandchildren. She enjoyed her book club, her teachers&rsquo; sorority, and walks and get-togethers with friends, along with Neil Diamond&rsquo;s music and episodes of <i>Murder, She Wrote</i>.</p>

      <h2>Family</h2>
      <p>Dot was survived by her husband, Tom; her sons Michael (Patty), Jim (Teri), Scot (Jean), Peter (Holly), Jayson (Karen), Kelly (Kim) and Paul (Susan); 23 grandchildren; 9 great-grandchildren; her brother, Ralph N. Seymour; and her sister, Janet Rochow.</p>

      <h2>Services</h2>
      <p>Visitation was held January 25, 2018, at Kutis Funeral Home in Affton, and her funeral Mass was celebrated the next morning at Annunciation Catholic Church. She was laid to rest privately at Jefferson Barracks National Cemetery. The family asked that memorial gifts be made to the Alzheimer&rsquo;s Association.</p>

      <p class="note">This remembrance was written for our family site from her obituary. The original obituary was published by the <a href="https://www.timesnewspapers.com/webster-kirkwoodtimes/obituaries/dorothy-marie-sepe/article_5cf6f0ac-d63f-11e8-a37b-a70ab317340b.html">Webster-Kirkwood Times</a>.</p>
    </div>
  </div>
</article>"""

(OUT / 'memoriam' / 'dorothy-sepe').mkdir(parents=True, exist_ok=True)
(OUT / 'memoriam' / 'dorothy-sepe' / 'index.html').write_text(page('Dorothy Marie \u201cDot\u201d Sepe (1933\u20132018) \u2013 The Olivieri Family', 'Remembering Dorothy Marie \u201cDot\u201d Sepe (n\u00e9e Seymour) of Ithaca, New York, and Webster Groves, Missouri, 1933\u20132018.', dorothy, 'memoriam', '/memoriam/dorothy-sepe/'))
(OUT / 'index.html').write_text(page('The Olivieri Family', 'A gathering place for the Olivieri family: remembering those we have lost and sharing family news.', home, 'home', '/'))
(OUT / 'memoriam' / 'index.html').write_text(page('In Memoriam \u2013 The Olivieri Family', 'Remembering members of the Olivieri family.', memoriam, 'memoriam', '/memoriam/'))
(OUT / 'memoriam' / 'vincent-olivieri' / 'index.html').write_text(page('Vincent J. \u201cJimmy\u201d Olivieri (1932\u20132017) \u2013 The Olivieri Family', 'Remembering Vincent J. \u201cJimmy\u201d Olivieri of Brooklyn, New York, 1932\u20132017.', vincent, 'memoriam', '/memoriam/vincent-olivieri/'))
print('built')
