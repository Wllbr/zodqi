# Zodqi Pulse — Custom Salla Electronics Theme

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
