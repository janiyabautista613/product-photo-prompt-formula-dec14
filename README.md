# The Product Photo Prompt Formula

[![make.fun entry](https://img.shields.io/badge/make.fun-entry-blue)](https://make.fun/competitions/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![prize $2](https://img.shields.io/badge/prize-%242-green)](https://make.fun/competitions/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![license MIT](https://img.shields.io/badge/license-MIT-yellow)](https://make.fun/competitions/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

One reusable fill-in AI image prompt formula, plus one filled example, that
turns any small product into a studio-quality e-commerce photo. Every
photographic decision — color/material, product, background, lighting,
angle, lens, shadow, style, and prop — is locked as a labeled slot with a
sensible default, so a seller only swaps one or two words per slot.

## Entry

FORMULA: Studio e-commerce photo of [color/material: matte black] [product: wireless earbuds case], centered, filling 70% of frame, on [background: seamless warm-white backdrop], lit by [lighting: soft daylight, left softbox], shot at [angle: 45-degree hero view], [lens: 85mm, f/8 deep focus], [shadow: soft], ultra-sharp, true color, [style: clean minimal], [prop: matching item], no hands/text/logo/watermark.
EXAMPLE: Studio e-commerce photo of matte black wireless earbuds case, centered, filling 70% of frame, on seamless warm-white backdrop, lit by soft daylight, left softbox, shot at 45-degree hero view, 85mm, f/8 deep focus, soft shadow, ultra-sharp, true color, clean minimal style, one earbud beside case, no hands/text/logo/watermark.

## How to run

```sh
python3 -P -s main.py
```

This writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Standard library only.
