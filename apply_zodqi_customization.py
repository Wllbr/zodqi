import json
from pathlib import Path

root = Path('/home/ubuntu/zodqi-theme')

# Update package metadata
package_path = root / 'package.json'
package = json.loads(package_path.read_text())
package['name'] = 'zodqi-pulse-salla-theme'
package['description'] = 'A custom Salla electronics store theme inspired by the Zodqi logo.'
package['author'] = 'Zodqi'
package['repository'] = {
    'type': 'git',
    'url': 'https://github.com/zodqi/zodqi-pulse-salla-theme.git'
}
package_path.write_text(json.dumps(package, ensure_ascii=False, indent=2) + '\n')

# Update twilight settings and components
json_path = root / 'twilight.json'
data = json.loads(json_path.read_text())
data['name'] = {'ar': 'زودقي بلس', 'en': 'Zodqi Pulse'}
data['repository'] = 'https://github.com/zodqi/zodqi-pulse-salla-theme'
data['author_email'] = 'support@zodqi.com'
features = data.get('features', [])
for feature in ['component-main-links', 'component-brands']:
    if feature not in features:
        features.append(feature)
data['features'] = features

zodqi_hero = {
    'key': 'zodqi-pulse-hero-001',
    'title': {'en': 'Zodqi Pulse Electronics Hero', 'ar': 'واجهة زودقي بلس للإلكترونيات'},
    'icon': 'sicon-flash',
    'path': 'home.zodqi-hero',
    'image': 'images/zodqi-logo.png',
    'fields': [
        {'type': 'static', 'format': 'description', 'id': 'zodqi-hero-desc', 'value': '<div style="padding:12px;border-radius:10px;background:#111827;color:#fff">Hero section for electronics, intercom, power, lighting, audio, and cable products.</div>'},
        {'id': 'eyebrow', 'type': 'string', 'format': 'text', 'multilanguage': True, 'label': 'Eyebrow', 'value': 'Intercom • Power • Lighting • Audio'},
        {'id': 'headline', 'type': 'string', 'format': 'text', 'multilanguage': True, 'label': 'Headline', 'value': 'Professional electronics for every project'},
        {'id': 'subtitle', 'type': 'string', 'format': 'textarea', 'multilanguage': True, 'label': 'Subtitle', 'value': 'Shop intercom systems, cables, batteries, emergency lights, speakers, fans, sensors, and power solutions from one specialized store.'},
        {'id': 'primary_label', 'type': 'string', 'format': 'text', 'multilanguage': True, 'label': 'Primary button label', 'value': 'Shop Intercom Systems'},
        {'id': 'primary_url', 'type': 'string', 'format': 'url', 'label': 'Primary button URL', 'value': '/'},
        {'id': 'secondary_label', 'type': 'string', 'format': 'text', 'multilanguage': True, 'label': 'Secondary button label', 'value': 'Explore All Electronics'},
        {'id': 'secondary_url', 'type': 'string', 'format': 'url', 'label': 'Secondary button URL', 'value': '/'},
        {'id': 'hero_image', 'type': 'string', 'format': 'image', 'label': 'Optional hero image', 'required': False, 'value': 'images/zodqi-logo.png'}
    ]
}

category_defaults = [
    {'items.code': '01', 'items.title': 'Intercom Systems', 'items.description': 'Main shop category for buildings, villas, offices, and service counters.', 'items.url': '/'},
    {'items.code': '02', 'items.title': 'Telephones & Doorbells', 'items.description': 'Phones, doorbells, chimes, and communication accessories.', 'items.url': '/'},
    {'items.code': '03', 'items.title': 'Batteries & Chargers', 'items.description': 'Batteries, battery chargers, rechargeable lights, and flashlights.', 'items.url': '/'},
    {'items.code': '04', 'items.title': 'Fans & Exhaust Fans', 'items.description': 'Cooling fans, exhaust fans, air curtains, and airflow essentials.', 'items.url': '/'},
    {'items.code': '05', 'items.title': 'Power Supplies & Extensions', 'items.description': 'Power supplies, extension accessories, inverters, and protection items.', 'items.url': '/'},
    {'items.code': '06', 'items.title': 'Emergency Lighting', 'items.description': 'Emergency lights, emergency signs, and reliable safety illumination.', 'items.url': '/'},
    {'items.code': '07', 'items.title': 'Audio & Speakers', 'items.description': 'Speakers, mixers, amplifiers, wall speakers, and ceiling speakers.', 'items.url': '/'},
    {'items.code': '08', 'items.title': 'Cables & Networking', 'items.description': 'HDMI cables, Ethernet cables, connectors, and installation essentials.', 'items.url': '/'},
    {'items.code': '09', 'items.title': 'Lighting & Sensors', 'items.description': 'Light bulbs, street lights, sensors, and smart lighting accessories.', 'items.url': '/'},
    {'items.code': '10', 'items.title': 'Appliances & Tools', 'items.description': 'Household appliances, insect traps, laser show equipment, and accessories.', 'items.url': '/'}
]

zodqi_categories = {
    'key': 'zodqi-category-matrix-001',
    'title': {'en': 'Zodqi Electronics Category Matrix', 'ar': 'شبكة فئات إلكترونيات زودقي'},
    'icon': 'sicon-grid',
    'path': 'home.zodqi-categories',
    'image': 'images/zodqi-logo.png',
    'fields': [
        {'type': 'static', 'format': 'description', 'id': 'zodqi-cat-desc', 'value': '<div style="padding:12px;border-radius:10px;background:#07080b;color:#fff">A branded electronics category grid for Zodqi product lines.</div>'},
        {'id': 'title', 'type': 'string', 'format': 'text', 'multilanguage': True, 'label': 'Section title', 'value': 'Shop by electronics category'},
        {'id': 'subtitle', 'type': 'string', 'format': 'textarea', 'multilanguage': True, 'label': 'Section subtitle', 'value': 'Find the right solution for communication, power, lighting, sound, cooling, cables, safety, and maintenance.'},
        {
            'id': 'items',
            'type': 'collection',
            'format': 'collection',
            'required': True,
            'minLength': 4,
            'maxLength': 16,
            'label': 'Category cards',
            'item_label': 'Category',
            'value': category_defaults,
            'fields': [
                {'id': 'items.code', 'type': 'string', 'format': 'text', 'label': 'Code', 'value': '01'},
                {'id': 'items.title', 'type': 'string', 'format': 'text', 'multilanguage': True, 'label': 'Title', 'value': 'Intercom Systems'},
                {'id': 'items.description', 'type': 'string', 'format': 'textarea', 'multilanguage': True, 'label': 'Description', 'value': 'Main category.'},
                {'id': 'items.url', 'type': 'string', 'format': 'url', 'label': 'Link', 'value': '/'}
            ]
        }
    ]
}

components = data.get('components', [])
components = [c for c in components if c.get('path') not in {'home.zodqi-hero', 'home.zodqi-categories'}]
data['components'] = [zodqi_hero, zodqi_categories] + components
json_path.write_text(json.dumps(data, ensure_ascii=False, indent=4) + '\n')

# Twig components
hero_twig = r'''{#
| Zodqi Pulse custom hero component
| Fields: component.eyebrow, component.headline, component.subtitle, component.primary_label, component.primary_url, component.secondary_label, component.secondary_url, component.hero_image
#}
<section class="zodqi-hero s-block s-block--full-bg">
  <div class="zodqi-hero__shell container">
    <div class="zodqi-hero__content">
      <span class="zodqi-hero__eyebrow">{{ component.eyebrow|default('Intercom • Power • Lighting • Audio') }}</span>
      <h2>{{ component.headline|default('Professional electronics for every project') }}</h2>
      <p>{{ component.subtitle|default('Shop intercom systems, cables, batteries, emergency lights, speakers, fans, sensors, and power solutions from one specialized store.') }}</p>
      <div class="zodqi-hero__actions">
        <a href="{{ component.primary_url|default('/') }}" class="zodqi-btn zodqi-btn--primary">{{ component.primary_label|default('Shop Intercom Systems') }}</a>
        <a href="{{ component.secondary_url|default('/') }}" class="zodqi-btn zodqi-btn--ghost">{{ component.secondary_label|default('Explore All Electronics') }}</a>
      </div>
      <div class="zodqi-hero__stats" aria-label="Store product groups">
        <span><strong>20+</strong> product lines</span>
        <span><strong>Main</strong> intercom category</span>
        <span><strong>Fast</strong> essentials access</span>
      </div>
    </div>
    <div class="zodqi-hero__visual" aria-hidden="true">
      <div class="zodqi-hero__orb"></div>
      <div class="zodqi-hero__device-card zodqi-hero__device-card--main">
        <span class="zodqi-chip">Main Item</span>
        <h3>Intercom Systems</h3>
        <p>Residential and commercial communication solutions.</p>
      </div>
      <div class="zodqi-hero__device-card zodqi-hero__device-card--power">
        <span>Power</span>
        <strong>Supplies • Batteries • Inverters</strong>
      </div>
      <div class="zodqi-hero__device-card zodqi-hero__device-card--audio">
        <span>Audio</span>
        <strong>Speakers • Mixers • Amplifiers</strong>
      </div>
      {% if component.hero_image %}
        <img src="{{ component.hero_image|cdn }}" alt="Zodqi" loading="lazy" class="zodqi-hero__logo-mark">
      {% else %}
        <img src="{{ 'images/zodqi-logo.png'|asset }}" alt="Zodqi" loading="lazy" class="zodqi-hero__logo-mark">
      {% endif %}
    </div>
  </div>
</section>
'''
(root / 'src/views/components/home/zodqi-hero.twig').write_text(hero_twig)

categories_twig = r'''{# Zodqi Pulse electronics category matrix #}
{% set fallback_items = [
  {'code':'01','title':'Intercom Systems','description':'Main shop category for villas, offices, apartments, and service counters.','url':'/'},
  {'code':'02','title':'Telephones & Doorbells','description':'Phones, bells, chimes, and communication accessories.','url':'/'},
  {'code':'03','title':'Batteries & Chargers','description':'Batteries, battery chargers, flashlights, and rechargeable lights.','url':'/'},
  {'code':'04','title':'Fans & Exhaust Fans','description':'Fans, exhaust fans, air curtains, and airflow essentials.','url':'/'},
  {'code':'05','title':'Power Supplies','description':'Power supplies, extensions, inverters, and electrical accessories.','url':'/'},
  {'code':'06','title':'Emergency Lighting','description':'Emergency lights, signs, and safety illumination.','url':'/'},
  {'code':'07','title':'Audio Systems','description':'Speakers, mixers, amplifiers, wall and ceiling speakers.','url':'/'},
  {'code':'08','title':'Cables & Networking','description':'HDMI cables, Ethernet cables, connectors, and installation essentials.','url':'/'},
  {'code':'09','title':'Lighting & Sensors','description':'Light bulbs, street lights, sensors, and control accessories.','url':'/'},
  {'code':'10','title':'Appliances & Tools','description':'Household appliances, insect traps, laser show equipment, and more.','url':'/'}
] %}
{% set items = component.items is defined and component.items|length ? component.items : fallback_items %}
<section class="zodqi-categories s-block container">
  <div class="zodqi-section-head">
    <span>Product Matrix</span>
    <h2>{{ component.title|default('Shop by electronics category') }}</h2>
    <p>{{ component.subtitle|default('Find the right solution for communication, power, lighting, sound, cooling, cables, safety, and maintenance.') }}</p>
  </div>
  <div class="zodqi-category-grid">
    {% for item in items %}
      <a href="{{ item.url|default('/') }}" class="zodqi-category-card {{ loop.first ? 'is-featured' : '' }}">
        <span class="zodqi-category-card__code">{{ item.code|default('%02d'|format(loop.index)) }}</span>
        <div>
          <h3>{{ item.title }}</h3>
          <p>{{ item.description }}</p>
        </div>
        <i class="sicon-arrow-left"></i>
      </a>
    {% endfor %}
  </div>
</section>
'''
(root / 'src/views/components/home/zodqi-categories.twig').write_text(categories_twig)

scss_dir = root / 'src/assets/styles/06-zodqi'
scss_dir.mkdir(parents=True, exist_ok=True)
zodqi_scss = r'''
/* Zodqi Pulse custom electronics theme layer */
:root {
  --zodqi-black: #07080b;
  --zodqi-carbon: #111827;
  --zodqi-carbon-2: #1f2937;
  --zodqi-red: #e30613;
  --zodqi-red-soft: rgba(227, 6, 19, 0.14);
  --zodqi-silver: #d9dde6;
  --zodqi-muted: #7d8797;
  --zodqi-line: rgba(255,255,255,0.12);
  --zodqi-radius: 22px;
  --zodqi-shadow: 0 22px 70px rgba(7, 8, 11, 0.22);
}

.theme-zodqi-pulse {
  background:
    radial-gradient(circle at 12% 6%, rgba(227, 6, 19, 0.08), transparent 34rem),
    linear-gradient(180deg, #f8fafc 0%, #ffffff 40%, #f3f5f8 100%);
  color: #111827;

  .store-header {
    position: relative;
    z-index: 30;
  }

  .top-navbar {
    background: var(--zodqi-black);
    color: #fff;
    border-bottom: 1px solid var(--zodqi-line);
  }

  .top-navbar a,
  .top-navbar button,
  .top-navbar .s-contacts-list a {
    color: rgba(255,255,255,0.86) !important;
  }

  .header-search salla-search,
  .header-search {
    --border-color: rgba(227, 6, 19, 0.28);
  }

  .main-nav-container {
    background: rgba(255,255,255,0.94) !important;
    backdrop-filter: blur(18px);
    border-bottom: 1px solid rgba(17, 24, 39, 0.08);
    box-shadow: 0 18px 45px rgba(17, 24, 39, 0.08);
  }

  .navbar-brand img {
    object-fit: contain;
    filter: drop-shadow(0 10px 18px rgba(227, 6, 19, 0.14));
  }

  .main-menu li.root-level > a,
  custom-main-menu a {
    font-weight: 800;
    letter-spacing: -0.01em;
  }

  .main-menu li.root-level > a:hover,
  custom-main-menu a:hover {
    color: var(--zodqi-red) !important;
  }

  .header-btn__icon,
  .s-cart-summary-total {
    color: var(--zodqi-red) !important;
  }

  .btn--primary,
  .s-button-primary,
  salla-button[fill='solid'] {
    --color-primary: var(--zodqi-red);
    --color-primary-dark: #b6000b;
  }

  .s-product-card-entry,
  custom-salla-product-card .s-product-card-entry,
  .product-entry {
    border: 1px solid rgba(17,24,39,0.08);
    border-radius: 20px;
    box-shadow: 0 16px 44px rgba(17,24,39,0.07);
    overflow: hidden;
    transition: transform .25s ease, box-shadow .25s ease, border-color .25s ease;
  }

  .s-product-card-entry:hover,
  custom-salla-product-card .s-product-card-entry:hover,
  .product-entry:hover {
    transform: translateY(-6px);
    border-color: rgba(227,6,19,0.28);
    box-shadow: 0 24px 65px rgba(17,24,39,0.14);
  }

  .s-block__title h2,
  .s-slider-block__title h2 {
    font-weight: 900;
    color: #0b1220;
  }

  .s-block__title h2::after,
  .s-slider-block__title h2::after {
    content: '';
    display: block;
    width: 58px;
    height: 4px;
    margin-top: 10px;
    border-radius: 99px;
    background: linear-gradient(90deg, var(--zodqi-red), #111827);
  }

  .slide--cat-entry,
  .s-block--features__item {
    border-radius: 20px;
    border: 1px solid rgba(17,24,39,0.08);
    box-shadow: 0 14px 36px rgba(17,24,39,0.06);
  }

  .slide--cat-entry:hover,
  .s-block--features__item:hover {
    border-color: rgba(227,6,19,0.28);
  }

  footer,
  .store-footer {
    background: radial-gradient(circle at 15% 0%, rgba(227,6,19,0.18), transparent 24rem), var(--zodqi-black) !important;
    color: rgba(255,255,255,0.78);
  }

  footer h3,
  footer h4,
  .store-footer h3,
  .store-footer h4 {
    color: #fff !important;
  }
}

.zodqi-hero {
  margin-top: 0 !important;
  padding: 42px 0 62px;
  background:
    radial-gradient(circle at 76% 20%, rgba(227, 6, 19, 0.34), transparent 20rem),
    radial-gradient(circle at 25% 10%, rgba(255,255,255,0.12), transparent 18rem),
    linear-gradient(135deg, #050608 0%, #111827 48%, #050608 100%);
  color: #fff;
  overflow: hidden;
  position: relative;
}

.zodqi-hero::before {
  content: '';
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(255,255,255,0.04) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,0.04) 1px, transparent 1px);
  background-size: 44px 44px;
  mask-image: linear-gradient(180deg, #000 0%, transparent 88%);
}

.zodqi-hero__shell {
  position: relative;
  display: grid;
  grid-template-columns: minmax(0, 1.04fr) minmax(320px, .96fr);
  align-items: center;
  gap: 42px;
  min-height: 560px;
}

.zodqi-hero__eyebrow,
.zodqi-section-head span {
  display: inline-flex;
  align-items: center;
  width: fit-content;
  border: 1px solid rgba(227,6,19,.38);
  background: rgba(227,6,19,.12);
  color: #fff;
  padding: 8px 14px;
  border-radius: 999px;
  font-size: 13px;
  font-weight: 800;
  letter-spacing: .03em;
  text-transform: uppercase;
}

.zodqi-hero__content h2 {
  max-width: 760px;
  margin: 18px 0 18px;
  color: #fff;
  font-size: clamp(38px, 6vw, 76px);
  line-height: .95;
  font-weight: 950;
  letter-spacing: -0.055em;
}

.zodqi-hero__content p {
  max-width: 670px;
  color: rgba(255,255,255,.76);
  font-size: clamp(16px, 2vw, 20px);
  line-height: 1.8;
}

.zodqi-hero__actions {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  margin-top: 30px;
}

.zodqi-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 52px;
  padding: 0 24px;
  border-radius: 999px;
  font-weight: 900;
  transition: transform .22s ease, box-shadow .22s ease, background .22s ease;
}

.zodqi-btn:hover {
  transform: translateY(-3px);
}

.zodqi-btn--primary {
  background: linear-gradient(135deg, var(--zodqi-red), #ff3b45);
  color: #fff;
  box-shadow: 0 18px 45px rgba(227,6,19,.34);
}

.zodqi-btn--ghost {
  color: #fff;
  border: 1px solid rgba(255,255,255,.22);
  background: rgba(255,255,255,.08);
}

.zodqi-hero__stats {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
  margin-top: 34px;
  max-width: 700px;
}

.zodqi-hero__stats span {
  border: 1px solid rgba(255,255,255,.12);
  background: rgba(255,255,255,.06);
  border-radius: 18px;
  padding: 14px;
  color: rgba(255,255,255,.72);
}

.zodqi-hero__stats strong {
  display: block;
  color: #fff;
  font-size: 21px;
}

.zodqi-hero__visual {
  min-height: 470px;
  position: relative;
}

.zodqi-hero__orb {
  position: absolute;
  inset: 5% 4% 3% 8%;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(227,6,19,.78), rgba(227,6,19,.08) 44%, transparent 68%);
  filter: blur(2px);
  animation: zodqiPulse 4s ease-in-out infinite;
}

.zodqi-hero__logo-mark {
  position: absolute;
  z-index: 3;
  inset-inline-start: 50%;
  top: 48%;
  transform: translate(-50%, -50%);
  max-width: 270px;
  width: 54%;
  padding: 24px;
  border-radius: 26px;
  background: rgba(0,0,0,.54);
  border: 1px solid rgba(255,255,255,.14);
  box-shadow: var(--zodqi-shadow);
}

[dir='rtl'] .zodqi-hero__logo-mark {
  transform: translate(50%, -50%);
}

.zodqi-hero__device-card {
  position: absolute;
  z-index: 4;
  border: 1px solid rgba(255,255,255,.14);
  background: rgba(17,24,39,.74);
  backdrop-filter: blur(18px);
  border-radius: 24px;
  color: #fff;
  box-shadow: 0 20px 70px rgba(0,0,0,.28);
}

.zodqi-hero__device-card--main {
  inset-inline-start: 0;
  top: 44px;
  width: min(350px, 80%);
  padding: 24px;
}

.zodqi-hero__device-card--power {
  inset-inline-end: 12px;
  top: 250px;
  padding: 18px 20px;
  max-width: 260px;
}

.zodqi-hero__device-card--audio {
  inset-inline-start: 55px;
  bottom: 35px;
  padding: 18px 20px;
  max-width: 260px;
}

.zodqi-chip,
.zodqi-hero__device-card span {
  display: inline-flex;
  font-size: 12px;
  font-weight: 900;
  color: #fff;
  background: var(--zodqi-red);
  border-radius: 999px;
  padding: 6px 10px;
  margin-bottom: 12px;
}

.zodqi-hero__device-card h3 {
  color: #fff;
  font-size: 26px;
  font-weight: 950;
  margin-bottom: 8px;
}

.zodqi-hero__device-card p,
.zodqi-hero__device-card strong {
  color: rgba(255,255,255,.74);
}

.zodqi-section-head {
  display: grid;
  gap: 12px;
  max-width: 780px;
  margin-bottom: 28px;
}

.zodqi-section-head span {
  color: var(--zodqi-red);
  background: var(--zodqi-red-soft);
}

.zodqi-section-head h2 {
  font-size: clamp(28px, 4vw, 48px);
  line-height: 1.04;
  font-weight: 950;
  letter-spacing: -0.04em;
  color: #0b1220;
}

.zodqi-section-head p {
  color: var(--zodqi-muted);
  font-size: 17px;
  line-height: 1.8;
}

.zodqi-category-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 16px;
}

.zodqi-category-card {
  min-height: 220px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 18px;
  padding: 22px;
  border-radius: 24px;
  background: #fff;
  border: 1px solid rgba(17,24,39,.08);
  box-shadow: 0 14px 40px rgba(17,24,39,.07);
  color: #111827;
  position: relative;
  overflow: hidden;
  transition: transform .25s ease, box-shadow .25s ease, border-color .25s ease;
}

.zodqi-category-card::before {
  content: '';
  position: absolute;
  inset-inline-end: -60px;
  top: -60px;
  width: 145px;
  height: 145px;
  border-radius: 50%;
  background: var(--zodqi-red-soft);
  transition: transform .25s ease;
}

.zodqi-category-card:hover {
  transform: translateY(-7px);
  border-color: rgba(227,6,19,.34);
  box-shadow: 0 24px 64px rgba(17,24,39,.14);
}

.zodqi-category-card:hover::before {
  transform: scale(1.14);
}

.zodqi-category-card.is-featured {
  grid-column: span 2;
  background: radial-gradient(circle at 85% 18%, rgba(227,6,19,.24), transparent 18rem), linear-gradient(135deg, #111827, #050608);
  color: #fff;
}

.zodqi-category-card__code {
  width: 46px;
  height: 46px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border-radius: 14px;
  background: #111827;
  color: #fff;
  font-weight: 950;
  position: relative;
  z-index: 2;
}

.zodqi-category-card.is-featured .zodqi-category-card__code {
  background: var(--zodqi-red);
}

.zodqi-category-card h3 {
  font-size: 20px;
  font-weight: 950;
  margin-bottom: 8px;
  position: relative;
  z-index: 2;
}

.zodqi-category-card p {
  color: #697386;
  line-height: 1.65;
  position: relative;
  z-index: 2;
}

.zodqi-category-card.is-featured p {
  color: rgba(255,255,255,.72);
}

.zodqi-category-card > i {
  position: relative;
  z-index: 2;
  color: var(--zodqi-red);
  font-size: 22px;
}

@keyframes zodqiPulse {
  0%, 100% { transform: scale(.96); opacity: .78; }
  50% { transform: scale(1.04); opacity: 1; }
}

@media (max-width: 1024px) {
  .zodqi-hero__shell {
    grid-template-columns: 1fr;
    min-height: auto;
  }
  .zodqi-hero__visual {
    min-height: 420px;
  }
  .zodqi-category-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 640px) {
  .zodqi-hero {
    padding: 30px 0 44px;
  }
  .zodqi-hero__content h2 {
    font-size: 40px;
  }
  .zodqi-hero__stats,
  .zodqi-category-grid {
    grid-template-columns: 1fr;
  }
  .zodqi-category-card.is-featured {
    grid-column: auto;
  }
  .zodqi-hero__visual {
    min-height: 360px;
  }
  .zodqi-hero__device-card--power {
    top: 212px;
  }
  .zodqi-hero__device-card--audio {
    inset-inline-start: 12px;
  }
}
'''
(root / 'src/assets/styles/06-zodqi/zodqi-theme.scss').write_text(zodqi_scss)

# Import SCSS layer
app_path = root / 'src/assets/styles/app.scss'
app = app_path.read_text()
if "./06-zodqi/zodqi-theme" not in app:
    app += "\n@import './06-zodqi/zodqi-theme';\n"
app_path.write_text(app)

# Change body class in master layout
master_path = root / 'src/views/layouts/master.twig'
master = master_path.read_text()
master = master.replace('class="theme-raed overflow-x-hidden', 'class="theme-zodqi-pulse overflow-x-hidden')
master_path.write_text(master)

# Add a subtle brand label to the header without changing Salla component behavior
header_path = root / 'src/views/components/header/header.twig'
header = header_path.read_text()
old = '''                      <a class="navbar-brand" href="{{ store.url }}">
                          <img fetchpriority="high" width="100%" height="100%" loading="eager" src="{{ store.logo|cdn(175) }}" alt="{{ store.name }} logo">
                          {% if is_page('index') %}
                            <h1 class="sr-only">{{ store.name }}</h1>
                          {% else %}
                            <h2 class="sr-only">{{ store.name }}</h2>
                          {% endif %}
                      </a>'''
new = '''                      <a class="navbar-brand zodqi-navbar-brand" href="{{ store.url }}">
                          <img fetchpriority="high" width="100%" height="100%" loading="eager" src="{{ store.logo|cdn(175) }}" alt="{{ store.name }} logo">
                          <span class="zodqi-brand-pulse" aria-hidden="true"></span>
                          {% if is_page('index') %}
                            <h1 class="sr-only">{{ store.name }}</h1>
                          {% else %}
                            <h2 class="sr-only">{{ store.name }}</h2>
                          {% endif %}
                      </a>'''
if old in header:
    header = header.replace(old, new)
header_path.write_text(header)

readme = '''# Zodqi Pulse — Custom Salla Electronics Theme

**Zodqi Pulse** is a custom Salla Twilight theme adapted from the official Raed base theme for an electronics shop. The design is inspired by the provided Zodqi logo: dark carbon surfaces, metallic contrast, and a red pulse accent.

## What was customized

- Rebranded theme metadata in `twilight.json` and `package.json`.
- Added a custom homepage hero component: `home.zodqi-hero`.
- Added a custom electronics category matrix component: `home.zodqi-categories`.
- Added a dedicated SCSS layer at `src/assets/styles/06-zodqi/zodqi-theme.scss`.
- Copied the provided logo into `src/assets/images/zodqi-logo.png` and `public/images/zodqi-logo.png`.
- Updated the master layout body class to `theme-zodqi-pulse`.
- Styled header, product cards, category cards, buttons, homepage sections, and footer for an electronics-store identity.

## Product categories covered

The theme includes ready visual category cards for intercom systems as the main category, telephones and doorbells, batteries and chargers, fans and exhaust fans, power supplies and extensions, emergency lights and signs, audio systems, wall and ceiling speakers, cables and networking, bulbs and street lights, sensors, inverters, air curtains, insect traps, laser equipment, household appliances, and rechargeable lights.

## Development commands

```bash
pnpm install
pnpm production
```

For Salla preview, use the Salla CLI inside this folder:

```bash
salla theme preview
```

## Important note

This package creates the storefront theme and homepage components. It does not create Salla products, real product categories, or inventory inside the merchant dashboard. Those should be added in Salla Admin and then linked from the component settings.
'''
(root / 'README_ZODQI.md').write_text(readme)
