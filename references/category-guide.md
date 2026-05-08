# Category Guide

This skill packages the useful, prompt-centric parts of `EvoLinkAI/awesome-gpt-image-2-API-and-Prompts` as a searchable reference library.

## Counts

The copied English category files contain 417 markdown case headings:

| Category file | Cases | Typical use |
| --- | ---: | --- |
| `poster.md` | 134 | Travel posters, editorial illustration, typographic posters, infographic pages |
| `portrait.md` | 102 | Photo styles, identity-preserving portrait edits, studio/editorial lighting |
| `ui.md` | 74 | UI design systems, app screens, social media screenshots, slide-like mockups |
| `comparison.md` | 53 | Image edits, benchmark prompts, transformations, community tests |
| `ecommerce.md` | 20 | Product hero shots, e-commerce layouts, commercial storyboards |
| `ad-creative.md` | 19 | Brand campaign posters, surreal ad worlds, luxury promotional visuals |
| `character.md` | 15 | Character sheets, anime/game key visuals, reference cards |

## Quality Notes

- The source repository is active and useful, but it is not a clean dataset.
- Several non-English prompts are mojibake in the local checkout.
- The source `README.md` says "359+" in one place and shows a "415 curated" badge, while the copied English category files currently contain 417 case headings.
- Source `data/*.json` files failed strict JSON parsing during analysis, so this skill uses markdown case files instead.
- Source image assets are intentionally omitted to keep the skill small; case files still link to remote image URLs.

## Selection Heuristics

- Use `poster.md` for any visual with typography, print layout, maps, diagrams, editorial pages, or stylized illustration.
- Use `ecommerce.md` when product identity, shopping context, conversion layout, or product detail shots matter.
- Use `ad-creative.md` when the user wants campaign-level polish, brand worldbuilding, luxury lighting, or surreal promotional concepts.
- Use `ui.md` when the output is a mock screenshot, app screen, dashboard, social feed, or generated design system.
- Use `portrait.md` when camera, lens, lighting, pose, skin texture, or identity continuity are central.
- Use `character.md` when turnarounds, reference sheets, game/anime concepts, or consistent character design matter.
- Use `comparison.md` for image transformations, edit prompts, paint-by-number, background removal, and model-comparison style prompts.

## Rewrite Pattern

When adapting a case:

1. Strip source-specific identity and creator signatures.
2. Keep the structural recipe.
3. Replace placeholders with the user's subject and intended audience.
4. Resolve contradictions.
5. Add constraints for text legibility, composition, and continuity.
6. Add a compact negative prompt only when it targets likely failure modes.
