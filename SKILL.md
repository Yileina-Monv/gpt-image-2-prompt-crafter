---
name: gpt-image-2-prompt-crafter
description: Curate, search, and adapt GPT-Image-2 image-generation prompt patterns from a bundled case library. Use when Codex needs to draft, rewrite, compare, or improve prompts for portraits, posters, product ads, UI mockups, e-commerce visuals, character sheets, image edits, storyboards, or other GPT-Image-2-style visual workflows using real examples as references.
---

# GPT Image 2 Prompt Crafter

## Quick Start

Use this skill to turn an image goal into a production-ready prompt by searching the bundled case library, extracting patterns, then adapting them to the user's subject and constraints.

Start with the search script instead of loading the whole library:

```bash
python scripts/search_cases.py --query "luxury product ad watch red light" --limit 5 --show-prompt
python scripts/search_cases.py --category ui --query "design system dashboard neon" --limit 3
python scripts/search_cases.py --category portrait --query "35mm film soft window light" --limit 4 --show-prompt
```

If the script finds a useful case, read only that category file under `references/cases/` for nearby examples.

## Workflow

1. Identify the desired output type: portrait, poster, UI/mockup, e-commerce, ad creative, character design, comparison/editing, or mixed workflow.
2. Search for 3-8 similar cases with `scripts/search_cases.py`.
3. Extract reusable structure, not just adjectives: subject, setting, composition, lens/camera, lighting, material/texture, palette, text layout, aspect ratio, required constraints, and negative constraints.
4. Replace source-specific names, brands, people, places, creators, and copyrighted references unless the user explicitly owns or requests them and the request is allowed.
5. Draft a fresh prompt tailored to the user's goal. Prefer clear sections for complex prompts.
6. Add a short note listing which reference cases influenced the structure when useful.

## Prompt Structure

For most outputs, build prompts in this order:

```text
Goal and subject:
Composition and framing:
Style and medium:
Lighting and color:
Scene details:
Text or UI requirements:
Consistency constraints:
Aspect ratio and output constraints:
Negative constraints:
```

For image editing, add:

```text
Keep unchanged:
Change:
Blend/lighting requirements:
Failure modes to avoid:
```

For multi-panel storyboards, specify exact panel count, grid layout, panel-by-panel content, continuity requirements, text placement, and "do not crop or merge panels."

## Reference Files

- `references/category-guide.md`: category map, quality notes, and source caveats.
- `references/cases/ad-creative.md`: brand worlds, campaign posters, luxury ads.
- `references/cases/ecommerce.md`: product pages, hero images, 9-panel TVC boards.
- `references/cases/poster.md`: travel posters, editorial illustrations, infographics.
- `references/cases/portrait.md`: photography styles, lighting, identity-preserving edits.
- `references/cases/ui.md`: UI systems, mobile screenshots, social mockups, dashboards.
- `references/cases/character.md`: character sheets, key visuals, game/anime concepts.
- `references/cases/comparison.md`: image edits, benchmark-style prompts, community experiments.

Load only the relevant category file. The source library is large and includes noisy/mojibake entries.

## Quality Guardrails

- Treat the bundled examples as inspiration, not finished copy. Many are long, overfit, repetitive, or encoding-damaged.
- Preserve useful prompt mechanics while trimming weak filler such as repeated "8K", generic "masterpiece", or conflicting style claims.
- Do not rely on the bundled `data/*.json` from the source repository; those files were malformed at the time this skill was created.
- Avoid API claims unless the user specifically asks for API integration and current official documentation has been checked.
- Be careful with real people, minors, sexualized framing, living artists, trademarks, and copyrighted franchises. Substitute safer fictional or generic descriptors when needed.
- If a source prompt includes mojibake, infer cautiously from the case title and image context, or skip it and choose a cleaner case.

## Source

The bundled case references are adapted from `EvoLinkAI/awesome-gpt-image-2-API-and-Prompts`, retrieved on 2026-05-08. The source repository declared CC0-1.0 licensing. See `LICENSE` and `references/source.md`.
