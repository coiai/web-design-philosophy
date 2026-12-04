# 02 Principles: translating the influences to the web

## Layout (Ruder, Müller-Brockmann)

- A grid is a tool for order, not a visual template. On the web, the number and position of columns are not fixed; they are held as **ratios and relationships**.
- Rather than treating the whole page as one composition, make sure that whatever part is visible at any point while scrolling works as a composition on its own.
- Ruder's "the first duty of typography is to convey information" is the standard for readability.
- White space is designed as part of the composition, not left over. Avoid symmetry; let space give the page a direction.
- Images follow the columns. When an image's shape does not match the column, a gray field or a frame keeps the column visible.

## Legibility

- The upper limit for a line of Japanese body text is about **40 full-width characters**. When the screen gets wider, the text column stays the same width; the extra space goes to margins or other columns.
- For English body text, aim for **60–66 characters** (range 45–75, never over 80). 40 Japanese characters take about the width of 80 Latin ones. Sources are in the [guidelines](../../guidelines/README.en.md#2-line-length).
- Line height is a ratio of the type size, so readability holds when the size changes.

## Color (Itten, Albers)

- Itten's seven contrasts (hue, light-dark, cold-warm, complementary, simultaneous, saturation, extension) are the categories for choosing color.
- From Albers' observation that a color changes with its neighbors: a color is never decided alone, but by **the background it sits on and the colors next to it**.
- Paper reflects light; a display emits it, and its brightness is set by the device and the person using it. So a site does not narrow its own range of light: backgrounds are pure white and pure black.
- Displays have conditions paper does not: brightness, gamut, dark mode, user settings. So colors are defined by **role**, not by fixed values, and checked in each environment.

## Function (Norman, *The Design of Everyday Things*)

- Anything that can be pressed or typed into looks like it (affordances, signifiers).
- Every action gets an immediate response (feedback).
- On long pages, provide cues for "where am I" and "is there more".

## Attitude (Rams, "Ten principles for good design")

Rams wrote his principles for products, but they hold on the web. The other influences say how to compose; Rams gives the standard for what to keep and what not to add.

| Principle | On the web |
| --- | --- |
| Innovative | Use new technology (new CSS units and features) when it improves expression, never for novelty itself |
| Useful | Nothing that gets in the way of reading, finding or acting |
| Aesthetic | Beauty comes only from careful work: from precise relationships, not decoration |
| Understandable | The structure is visible. It can be used without explanation |
| Unobtrusive | The content and the person using it come first. Design steps back as a tool |
| Honest | Never make things seem more than they are. No manipulation or dark patterns |
| Long-lasting | Do not chase trends. Relationships of grid and type do not age |
| Thorough down to the last detail | Not one space without a reason |
| Environmentally friendly | Reduce transfer and processing: heavy images, unneeded scripts, web font downloads |
| As little design as possible | Less, but better. Before adding an element, ask whether one can be removed |
