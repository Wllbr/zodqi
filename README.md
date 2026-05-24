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
