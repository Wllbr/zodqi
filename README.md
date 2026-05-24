# Zodqi Pulse — Salla Electronics Theme

**Zodqi Pulse** is a custom Salla Twilight theme created for an electronics shop using the provided Zodqi logo as the visual reference. The design uses a dark carbon base, metallic contrast, and a strong red pulse accent to match electronics, power, lighting, communication, and audio products.

## Theme focus

The theme is tailored for a store that sells insect traps, batteries, fans, exhaust fans, power supplies, extensions, emergency lights, emergency signs, household appliances, speakers, mixers, amplifiers, wall speakers, ceiling speakers, battery chargers, telephones, intercom systems, HDMI cables, Ethernet cables, light bulbs, street lights, sensors, doorbells, inverters, laser show equipment, air curtains, flashlights, and rechargeable lights.

The main highlighted product line is **intercom systems**, supported by quick category access for power, lighting, audio, cables, cooling, emergency products, and installation essentials.

## Custom additions

| Area | Customization |
|---|---|
| Theme identity | Renamed to **Zodqi Pulse** in `twilight.json` and `package.json`. |
| Logo asset | Added `zodqi-logo.png` to `src/assets/images` and `public/images`. |
| Homepage hero | Added `home.zodqi-hero`, a premium dark electronics hero section. |
| Product categories | Added `home.zodqi-categories`, a category matrix for electronics product groups. |
| Design system | Added `src/assets/styles/06-zodqi/zodqi-theme.scss`. |
| Global layout | Updated body class to `theme-zodqi-pulse`. |
| Header | Added branded pulse treatment around the store logo. |
| Cards and footer | Restyled product cards, feature cards, category cards, and footer for the Zodqi identity. |

## Development commands

Install dependencies:

```bash
pnpm install
```

Build production assets:

```bash
pnpm production
```

Preview with Salla CLI in a Salla development environment:

```bash
salla theme preview
```

## Salla setup notes

To use the custom homepage sections, import or connect this repository in the Salla Partners Portal, then add these components to the homepage from the theme components section:

| Component path | Purpose |
|---|---|
| `home.zodqi-hero` | Main branded hero section. |
| `home.zodqi-categories` | Electronics category matrix. |

This package creates the storefront theme and visual components. It does **not** create actual products, inventory, or Salla admin categories. Add those inside the Salla merchant dashboard and link the component URLs to the real category pages.

## Preview Troubleshooting

If the Salla theme editor shows fashion/demo products or a default-looking homepage, that usually means the store/demo data is still using Salla sample products and homepage builder blocks. In this corrected version, the branded **Zodqi Pulse** electronics hero and category matrix are rendered directly at the top of the homepage by default, before the editable Salla homepage blocks.

To update your local copy after pulling this fix, run:

```bash
pnpm install
pnpm production
salla theme preview
```

Your store logo, products, categories, navigation links, and prices still come from the connected Salla store/admin panel. Replace the demo fashion products inside the Salla store catalog with your real electronics products for the full Zodqi electronics experience.
