import os

ENTRY = """FORMULA: Studio e-commerce photo of [color/material: matte black] [product: wireless earbuds case], centered, filling 70% of frame, on [background: seamless warm-white backdrop], lit by [lighting: soft daylight, left softbox], shot at [angle: 45-degree hero view], [lens: 85mm, f/8 deep focus], [shadow: soft], ultra-sharp, true color, [style: clean minimal], [prop: matching item], no hands/text/logo/watermark.
EXAMPLE: Studio e-commerce photo of matte black wireless earbuds case, centered, filling 70% of frame, on seamless warm-white backdrop, lit by soft daylight, left softbox, shot at 45-degree hero view, 85mm, f/8 deep focus, soft shadow, ultra-sharp, true color, clean minimal style, one earbud beside case, no hands/text/logo/watermark."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
