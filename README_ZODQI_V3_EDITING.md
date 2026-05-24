# Zodqi Pulse V3 — Editing Guide

Zodqi Pulse V3 is now designed as a **builder-driven Salla homepage**. The custom marketing sections are no longer locked inside `src/views/pages/index.twig`; instead, they are available as editable homepage elements in the Salla editor.

## How to edit the new V3 sections manually in Salla

Open **Salla Partners / Theme Preview** and use **Homepage Elements**. Click **Add new element**, then add these sections in the recommended order:

| Recommended order | Section name in editor | What you can edit |
|---:|---|---|
| 1 | Zodqi V3 Hero - COMMAX & Electronics | Eyebrow, headline, subtitle, buttons, stats, optional image/logo |
| 2 | Zodqi Trust Bar | Service cards, card titles, descriptions, and icon keywords |
| 3 | COMMAX Intercom Spotlight | COMMAX headline, description, CTA, logo, and feature chips |
| 4 | Zodqi Electronics Category Matrix | Category card titles, descriptions, codes, icons, and links |
| 5 | Zodqi Solution Cards | Solution labels, titles, descriptions, links, and CTA |
| 6+ | Built-in Salla product sliders / featured products | Actual products and product groups from Salla Admin |

You can drag sections up or down in the homepage editor to change their location. You can also duplicate a section if you want another version of the same design.

## Arabic and English editing

The new V3 fields are marked as **multilanguage** where text should be translated. If your store has Arabic and English enabled, edit the Arabic text while the editor is in Arabic, then switch language and enter the English version.

The header and footer automatically switch based on the store direction: Arabic/RTL shows Arabic copy, while English/LTR shows English copy.

## Product cards

The product cards are still Salla product components, but V3 overrides their style so they match the black, red, white, and COMMAX-focused electronics design. To control which products appear, add Salla product sections under the custom V3 marketing sections.

## Important note for publishing

If you want other merchants to use this design, tell them to add the V3 elements from the homepage editor. The theme now supports editing and reordering much better than V2 because the sections are component-based instead of static HTML inside the homepage template.
