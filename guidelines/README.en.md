# Design Guidelines

[日本語](README.md) | English

The [philosophy and principles](../README.en.md) turned into concrete values and rules. Every value is implemented in [`tokens.css`](tokens.css). Reading mode can be seen in [`example.html`](example.html), viewing mode in [`example-top.html`](example-top.html).

Values are decided as relationships. Absolute values follow from them.

## 0. Two modes

Some pages are **read** from top to bottom; others are **looked at** to choose where to go. Pages meant to be read are like the body of a book; a top page or a service page is like a book's cover or a poster. The foundation (spacing unit, color, contrast, corners, motion) is shared; the rules for type and composition differ by mode.

| | Reading mode | Viewing mode |
| --- | --- | --- |
| Like | The body of a book | A book's cover, a poster |
| Examples | Articles, blogs, investor relations, documents | Top pages, service and product introductions |
| Type | Small difference between headings and body (at most 2.5×) | Large difference (up to 8×); headings grow with the screen |
| Composition | A text column and a side column for notes | Full-width sections stacked vertically |
| Side column | Used (notes, contents, captions) | Not used |
| Images | Diagrams on plates, with captions | Photographs cropped and shown large |
| Between sections | `--space-8` | One section per screen |
| Implementation | `.page` | `.view` |

- When in doubt, ask: "Is this page read from top to bottom, or looked at to choose where to go next?"
- Do not mix modes within one page. A viewing-mode page links to reading-mode pages.
- Body paragraphs stay within the 40-character column in both modes.
- Below, rules that differ by mode are marked [Read] or [View]. Unmarked rules are shared.

### [View] Room for expression

A cover or a poster moves people before it asks them to read. In viewing mode, what the rules hold is separated from what is left to the maker. Rules exist not to bind expression but to make play possible (Rand 1965).

| Held by the rules | Left to the maker |
| --- | --- |
| Minimum contrast ratios, 16px body and 40-character lines, the spacing unit, color roles, corners, easing, `prefers-reduced-motion`, `alt` and keyboard use | The composition of the first screen (the cover), type sizes and placement, image size and cropping, text overlapping images, the size of color areas, motion tied to scrolling |

- The section types (§4) are a starting point when in doubt. The first screen is not bound by them.
- What is left to the maker never breaks what the rules hold. Freedom of expression rests on the promise that the page can be read and used.

## 1. Type

| Item | Value | Reason |
| --- | --- | --- |
| Body size | 16px (`1rem`) | 12pt of print converted at CSS's 96px per inch (12 ÷ 72 × 96 = 16); also the browser default |
| Body line height | 1.8 (1.5 for English) | Japanese glyphs fill the em box and need more leading |
| Typeface | `system-ui` | Uses the face each device was designed with |

- **Why body text is 16px:** 12pt of print, converted by CSS's definitions (1pt = 1/72 inch, 1px = 1/96 inch), is 16px. It is the body size of paper restated in the display's unit.
- A CSS px is not a physical length; it is a unit of visual angle that depends on viewing distance, so 16px looks about the same size across devices.
- Like background brightness, type size can be changed by the reader. Body text is written as `1rem`; when the reader changes the browser's size, every step follows. Body text does not change with viewport width.
- **Sizes are multiples of 4px.** In CSS they are written in 0.25rem steps. Exceptions are allowed, with the reason in a CSS comment.
- Text is left-aligned. Justify only when Japanese punctuation at line ends would otherwise be ragged.

### [Read] Steps for reading

| Item | Value | Reason |
| --- | --- | --- |
| Steps | sm 12 / base 16 / md 20 / lg 24 / xl 32 / 2xl 40 (px) | Headings are at most 2.5× the body. A larger jump breaks the flow of reading at every heading |
| Heading line height | 1.4 | Large type is set tighter to stay together |

- Use as few sizes as possible on a page. Show emphasis with weight and space rather than size.

### [View] Steps for the cover

| Item | Value | Reason |
| --- | --- | --- |
| Cover heading (`--display-lg`) | 48–128px | Up to 8× the body. Poster type reaches the eye at a glance, from a distance |
| Section heading (`--display-sm`) | 32–48px | Up to 3× the body. A section's start is clear even mid-scroll |
| Supporting steps | sm to xl from reading mode | Body text and the text around it are the same as in reading mode |
| Display line height | 1.15 | Large type looks loose unless its lines are set close |

- **Widen the difference between roles.** A large gap between headings and body shows at a glance where to look. Put proper white space between a very large headline and small body text (Vignelli 2010). Do not add middle sizes.
- **Do not shout with size.** One large headline per screen. White space creates silence, and silence draws the eye (Vignelli 2010).
- **Only display headings change with the viewport width.** As poster type is sized by the sheet, headings are sized by the screen. Both ends of the range are multiples of 4px, with continuous change between them (`clamp()`).
- Body text and the text around it do not change with viewport width, even in viewing mode.
- **Break short text at phrases.** Paragraphs in viewing mode are short, so every line break shows. Never break inside a word, and never leave a single character on the last line (`word-break: auto-phrase`, `text-wrap: pretty`).
## 2. Line length

| Item | Value |
| --- | --- |
| Japanese body | `40ic` (40 full-width characters) |
| English body | `66ch` (aim for 60–66 characters; range 45–75; never over 80) |
| English, multiple columns | 40–50 characters |

- `ic` is the CSS unit for the width of one full-width character. The number of characters per line holds when the type size changes.
- The text column does not get wider on wider screens. Extra width goes to margins or a side column.
- When the screen is too narrow for 40 characters, text fills the width, leaving the side margins.

### Sources

| Source | Finding |
| --- | --- |
| W3C, Requirements for Japanese Text Layout ([jlreq](https://www.w3.org/TR/jlreq/)) | Optimal line length is at most about 40 characters horizontal, about 52 vertical |
| [WCAG 2.2 SC 1.4.8](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html) (AAA) | No more than 80 characters, or 40 for CJK, because CJK characters are about twice as wide |
| Bringhurst, *The Elements of Typographic Style*, §2.1.2 | 45–75 characters is satisfactory; 66 (letters and spaces) is ideal; 40–50 for multiple columns (wording checked at [webtypography.net](https://webtypography.net/2.1.2)) |
| Dyson & Kipping (1998) | Across six lengths from 25 to 100 cpl, 100 was read faster than 25, with no difference in comprehension; 55 was rated easiest to read. In a second experiment, with the unused screen area beside the text set to gray, line length made no difference to reading rate when paging |
| Dyson & Haselgrove (2001) | Comparing 25, 55 and 100 cpl, comprehension was significantly better at 55 than 100, and 55 was read faster than 25. The authors conclude that "a line length of 55 cpl appears to support effective reading in terms of both rate and comprehension" (p. 608) |
| Shaikh & Chaparro (2005) | 95 cpl was fastest; satisfaction did not differ by length, and preferences split |

- 40 Japanese characters take about the width of 80 Latin characters (the WCAG limit). The English target of 60–66 leaves room below that limit and favors comprehension over speed.
- `ch` is the width of the digit "0" and does not match the average character width of a proportional face. For English, count the characters per line of a typical paragraph in the actual typeface and check it falls within 60–75.
- Both studies used 1990s screens (800×600, Arial 10pt). The authors themselves write that the findings "do not provide a clear direction for future practice" (1998) and that "there may be a more optimal setting" (2001). Treat the numbers as guides.
- Bringhurst is cited by section number. Page numbers differ between editions and were not checked against the book.

### References

- Bringhurst, R. *The Elements of Typographic Style*. Hartley & Marks. §2.1.2 "Choose a comfortable measure".
- Dyson, M. C., & Kipping, G. J. (1998). The effects of line length and method of movement on patterns of reading from screen. *Visible Language*, 32(2), 150–181. [journals.uc.edu](https://journals.uc.edu/index.php/vl/article/view/5671)
- Dyson, M. C., & Haselgrove, M. (2001). The influence of reading speed and line length on the effectiveness of reading from screen. *International Journal of Human-Computer Studies*, 54(4), 585–612. [doi:10.1006/ijhc.2001.0458](https://doi.org/10.1006/ijhc.2001.0458)
- Shaikh, A. D., & Chaparro, B. S. (2005). The effects of line length on reading performance of online news. *Proceedings of the Human Factors and Ergonomics Society Annual Meeting*.
- W3C. *Requirements for Japanese Text Layout* (jlreq). [w3.org/TR/jlreq](https://www.w3.org/TR/jlreq/)
- W3C. *Understanding SC 1.4.8: Visual Presentation*. [w3.org](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)

## 3. Vertical rhythm

The base unit `--u` is **half the body line height** (`0.5rlh`). All spacing is a multiple of it.

| Token | Multiple | Main use |
| --- | --- | --- |
| `--space-1` | 1 | Padding inside components |
| `--space-2` | 2 | Between paragraphs; minimum side margin |
| `--space-3` | 3 | Around figures |
| `--space-4` | 4 | Before subheadings; between columns |
| `--space-6` | 6 | Between groups |
| `--space-8` | 8 | Before sections (h2); maximum side margin |

- When the body size changes, the unit changes with it, so type and space stay in proportion.
- No spacing outside these multiples.

## 4. Grid and viewport width

- Side margins are at least `clamp(--space-2, 5vw, --space-8)`.
- Body paragraphs are at most `40ic`.
- List bullets and numbers align with the left edge of the text. Only nested lists are indented.
- Breakpoints are never named after devices (phone, tablet).

### [Read] Text column and side column

- Columns are named CSS Grid lines (`full` / `content` / `side`).
- Leftover width is split **1 on the left : 2 on the right**. The text column sits left of center, and the open space on the right holds the side column and captions.
- These margins have a limit (left: 2 × `--space-8`, right: 4 ×). On screens wider than the **type area** (text column, side column and their margins), the type area is centered. The asymmetry is kept inside the type area; across the whole screen, it is balanced.
- There is one breakpoint: **the width where a notes column fits beside 40 characters of body text** (`64em`). Above it, the side column (`.side`) appears. Below it, notes sit in the flow of the text.
- The text column plus the side column is `.wide`; the full viewport width is `.full`.

### [View] Type area and sections

- The type area is at most two text columns plus `--space-4` between them (`--field`). It is centered, with symmetric margins.
- Sections fill the type area. An image may span the full viewport with `.full`.
- No side column for notes. If something needs explaining, write it as the section's text.
- Grids inside a section divide the type area equally.
- **Site header:** at the very top of the screen, with no space above it. 56px tall, the site name on the left and the main links on the right. It stays on screen while scrolling. A form everyone already knows, so no one has to think about how to use it (`.site-header`).

### [View] Section types

A top page holds very different content in each section. Composed freely section by section, the page falls apart. So each section takes one of these types. Whatever the type, the edges of the type area, the space between sections and the type steps are shared. When what should align does align, the page reads as one, however different the contents.

| Type | Composition | Implementation |
| --- | --- | --- |
| Cover | The first screen. Starts from a large heading and one sentence; the composition is free. By default it sits at the optical center, a little above the geometric center. The large heading is set tight with `palt` | `.cover` |
| Image | An image filling the type area or the full viewport | `figure` with a ratio class |
| Text | A heading on the left half, short paragraphs on the right half; each half is one body column | `.split` |
| List | Items of one shape in a grid, not enclosed in boxes | `.grid-list` |
| Steps | Numbered stages side by side | `ol.steps` |
| Questions | With a mouse, hovering a question opens its answer; with touch or keyboard, pressing it does | `details` in `.faq` |
| Facts | Pairs of label and value (company profile and the like). No rules: row backgrounds alternate gray and white. A one-line row is 1.6 lines tall (0.3 of a line above and below; an exception to the spacing steps) | `dl.facts` |
| Figures | Large numbers with short descriptions | `.figures` |
| Logos | Logos in one row | `.logos` |
| Call to action | A heading, one sentence, one button | `.actions` |

- One type per section.
- Adjacent sections never share a type.
- Every section's content starts at the left edge of the type area. The cover is exempt.

## 5. White space

White space is not what is left over; it is part of the composition. The white areas are designed as carefully as the type.

- **Show the strength of a relationship by the size of the space.** Things close together read as a group. Space grows in this order:

  | Between | [Read] | [View] |
  | --- | --- | --- |
  | A heading and what follows | `--space-1` | `--space-2` |
  | Paragraphs | `--space-2` | `--space-2` |
  | Text and a figure | `--space-4` | `--space-4` |
  | Sections | `--space-8` | One section per screen |

- [View] **One section per screen.** Like showing slides one at a time, each section takes the full screen height below the header and centers its content vertically. Only the cover sits its content low. A section longer than one screen simply grows. Each section has `--space-4` above and below.
- **More space before a heading than after it.** A heading belongs to what follows. Equal space on both sides leaves it floating, belonging to neither.
- [Read] **No symmetry.** The text column sits to the left, and the open space on the right gives the page a direction.
- **Pause at the start.** A page begins with `--space-8` of space. No rule.
- **Never add elements to fill space.** Empty space can stay empty.
- **Separate with space.** Rules are used only to mark boundaries within content, such as tables and input fields.

## 6. Images

### Crop by default

| Kind of image | Treatment |
| --- | --- |
| Photographs and other images that can be cropped | Choose a ratio, fill the column width, and crop with `object-fit: cover` |
| Diagrams, screenshots, cut-out product images and others that must not be cropped | Place on a gray plate `.plate` with `object-fit: contain`: column width, 3:2, `--space-3` padding |
| Diagrams or screenshots with near-white backgrounds | Add a 1px frame `.frame` to show the edge |

- The plate is a tool for images that cannot be cropped. Not every image gets one.
- The plate is `--color-plate` (light `oklch(94% 0 0)`, dark `oklch(20% 0 0)`): slightly darker than the background (lighter in dark mode), never louder than the image.
- Because the plate is always 3:2, plates line up even when the images inside differ.

### Square corners

- **Images keep square corners.** Photographs, diagrams, plates and color swatches are square. Only things you touch, such as buttons and input fields, are rounded ([§9](#9-interaction-and-states)).
- The only exception is an image running edge to edge across the top of a card: the rounded corners belong to the card, and the image is part of its face ([§9 Cards](#cards)).
- An image is a window, not an object. The edge of a photograph marks where the world was cut; round the corners and the edge becomes an outline, and the photograph looks like a thing.
- The edges of a square image lie on the column lines, and its corners are where vertical and horizontal alignment lines cross. Rounded corners remove those crossings.
- Blocks of text and the type area are rectangles. Square images belong to the same order as the text.
- On screen, rounded corners read as a sign of something pressable. A rounded image looks like a card to be pressed.

### Choosing photographs

Photographs shape the impression of a page more than anything else. Careful typesetting cannot make a page beautiful if its photographs are weak.

- **One subject:** each photograph has one subject; what it shows is clear at a glance.
- **Real things:** show real work, people, objects and places. No staged stock photography (handshakes, pointing, people smiling at screens).
- **Natural light:** choose photographs with natural light whose direction can be seen. No heavy filters or over-processing ([Follow nature](../docs/en/01-philosophy.md#follow-nature)).
- **Matched color:** the photographs on one page share their color temperature, saturation and range of brightness. Do not set highly saturated photographs that compete with the site's colors (neutrals with a blue accent).
- **Room to crop:** choose photographs with space around the subject, so the subject survives any aspect ratio. Set the subject's position with `object-position`.
- **Direction:** when a person or object faces a direction, choose a photograph that faces into the page (toward the text).
- **Corrections only to match:** the only changes allowed are cropping, scaling, and color and brightness corrections that make photographs match each other.
- **Resolution:** provide twice the pixels of the displayed size, so photographs stay sharp on high-density screens (`srcset`).
- **Keep the source:** check the license before use, and record the source, photographer and license in `images/photos/CREDITS.md`.

### Width

- [Read] An image is exactly as wide as the text column, `.wide`, `.full`, or the side column.
- [View] An image is as wide as the type area or `.full` (the full viewport). Inside a list, as wide as one cell of the grid.
- Never an in-between width. One large image per section.

### Ratio and size

- Choose from 1:1, 4:3, 3:2 and 16:9 (`.ratio-1-1` `.ratio-4-3` `.ratio-3-2` `.ratio-16-9`), and keep one ratio within a section.
- An image is never taller than the viewport. One image can be taken in on one screen.

### Captions

- [Read] Captions (`figcaption`) are small, in the secondary color, and numbered ("Fig. 1"). On narrow screens they sit below the image; on wide screens in the side column, aligned to the bottom of the image.
- [View] No captions. If something needs explaining, write it as the section's text.

### Implementation

- Always give `img` a `width` and `height`, so the layout does not shift while loading.
- `alt` says what the image conveys. No images that exist only as decoration.
- Diagrams you draw use the role colors and support light and dark (`prefers-color-scheme` inside the SVG). Photographs are left as they are.
- [Read] Never put text over an image. When images are swapped, contrast cannot be guaranteed.
- [View] Text may sit over an image, but check the minimum contrast ratio (§8) against the image's colors where the text sits. Check again whenever the image changes.

## 7. Scroll

- A page is a sequence of sections (`section` and `h2`). Leave `--space-8` before each, so its start is visible.
- Give headings an `id` so links can jump straight to them (`scroll-margin` keeps space above).
- On long pages, put a table of contents in the side column on wide screens and mark the current section.
- Infinite scroll only for lists with no end (such as timelines). Reading has an end, and the footer must be reachable.
- Keep elements fixed to the top of the screen to a minimum. Each one shrinks the reading area.

## 8. Color

Colors are defined by **role**, with a value for light and for dark (`light-dark()`). The color space is OKLCH, which makes lightness easy to match.

| Role | Light | Dark | Contrast with background |
| --- | --- | --- | --- |
| `--color-bg` background | `oklch(100% 0 0)` (pure white) | `oklch(0% 0 0)` (pure black) | — |
| `--color-fg` body text | `oklch(22% 0 0)` | `oklch(93% 0 0)` | at least 7:1 |
| `--color-fg-muted` secondary | `oklch(45% 0 0)` | `oklch(72% 0 0)` | at least 4.5:1 |
| `--color-accent` emphasis, links | `oklch(52% 0.2 260)` | `oklch(65% 0.18 260)` | at least 4.5:1 |
| `--color-danger` errors | `oklch(52% 0.1 25)` | `oklch(72% 0.14 25)` | at least 4.5:1 |
| `--color-caution` caution | `oklch(52% 0.1 75)` | `oklch(72% 0.14 75)` | at least 4.5:1 |
| `--color-success` success | `oklch(52% 0.1 150)` | `oklch(72% 0.14 150)` | at least 4.5:1 |
| `--color-border` rules, input borders | `oklch(60% 0 0)` | `oklch(50% 0 0)` | at least 3:1 |
| `--color-focus` focus | `oklch(52% 0.1 255)` | `oklch(72% 0.14 255)` | at least 3:1 |
| `--color-plate` image plate | `oklch(94% 0 0)` | `oklch(20% 0 0)` | — (no text on it) |
| `--color-surface` card surface | `oklch(96% 0 0)` | `oklch(16% 0 0)` | Body text on it 7:1, secondary 4.5:1 or more |

- The base is achromatic. Text and parts use only one hue, for emphasis (light-dark contrast leads; hue contrast is kept to one point). The ground of a viewing-mode section is the exception and may take color (see "A section may change its ground color" below).
- The accent covers only a small part of the screen (contrast of extension). The smaller the area, the stronger it reads.
- **The background is pure white in light mode and pure black in dark mode.** Brightness is set by the device and the person using it. A site has no reason to narrow the range of light from the start; it uses the full range it can show. On devices short of light, such as AR glasses, all the more so.
- On optical see-through AR glasses, black emits no light and appears transparent. A pure black background lets only the content float on such devices.
- After changing a color, run `python3 guidelines/check-contrast.py` to confirm both modes meet the targets.
- Never carry meaning by color alone. Errors get text, and a symbol where needed.
- **Status colors (error, caution, success, focus) share lightness and chroma; only the hue differs.** Light: lightness 52%, chroma 0.1. Dark: lightness 72%, chroma 0.14. None reads louder than the others, and they sit together in harmony.
- The chroma is the largest value at which all four hues stay inside the display gamut (sRGB) at that lightness. In light mode the yellowish caution hue sets the limit; in dark mode the blue focus hue does.
- Status colors are less saturated than the accent. Only the accent is vivid.
- The accent is blue. Red overlaps the error hue and would make emphasis read as a warning. In dark mode its lightness drops to 65% so it keeps a chroma of 0.18, more vivid than the status colors (0.14).
- Status colors have the same lightness, so some people cannot tell them apart. A status is always shown with a symbol (× ! ✓) and words.
- [View] **A section may change its ground color.** A poster or a cover is not always white paper.
  - `.tone-surface`: the same gray as a card's surface (`--color-surface`).
  - `.tone-invert`: the opposite scheme. In light mode, white text on black; in dark mode, black text on white. The section swaps its color scheme, so every color role swaps with it and the contrast checks still hold.
  - Paint the ground edge to edge. The content stays inside the type area.
  - `.tone-deep`: white text on a deep color. Lightness 38%, chroma 0.064. The same in light and dark mode.
  - `.tone-pale`: dark text on a pale color. In light mode lightness 95%, chroma 0.023; in dark mode it becomes a dark ground, lightness 22%, chroma 0.037.
  - Set the hue of a color ground per section, as in `style="--hue: 150"`. Without it, the ground takes the accent blue (260).
  - **Color grounds share lightness and chroma across all hues.** As with the status colors, no hue reads louder than another, and they sit together in harmony. The chroma is the largest at which every hue stays inside the display gamut (sRGB) at that lightness.
  - A color ground redefines the color roles inside the section (text, secondary text, rules, buttons) to suit the ground. Links and focus take the text color and are marked by the underline and the outline. `check-contrast.py` checks every hue at 15-degree steps.
  - Use few hues on one page. When in doubt, use only the accent blue.
  - On a gray section, links take the text color instead of the accent blue. Blue on that gray falls below 4.5:1 for some color vision (about 4.2:1). The underline marks the link.
  - Do not put cards or the striped table on a gray or color section. Their surface comes too close to the ground and the separation disappears.
- No shadows or gradients that exist only as decoration. A shadow is used only to show that something is lifted (a card on hover; `--shadow-raised`).

### Contrast

Color relationships are kept by numbers, not by eye. A color changes with its neighbors (Albers 1963). So minimums are set not only against the background but for **every pair of colors that actually touch**, as a difference in lightness (the WCAG contrast ratio).

Lightness differences survive every type of color vision; hue differences do not. Holding contrast ratios as numbers is also how we guarantee that people with color vision deficiencies can read.

| Pair (foreground / background) | Minimum | Where | Basis |
| --- | --- | --- | --- |
| Body text / background | 7:1 | Body text | WCAG 1.4.6 (AAA) |
| Secondary / background | 4.5:1 | Secondary text, captions, disabled labels | WCAG 1.4.3 (AA) |
| Accent / background | 4.5:1 | Links | WCAG 1.4.3 |
| Danger / background | 4.5:1 | Error text | WCAG 1.4.3 |
| Caution / background | 4.5:1 | Caution text | WCAG 1.4.3 |
| Success / background | 4.5:1 | Success text | WCAG 1.4.3 |
| Background / body text | 7:1 | Button labels | WCAG 1.4.6 |
| Background / accent | 4.5:1 | Button labels on hover | WCAG 1.4.3 |
| Border / background | 3:1 | Input borders, rules | WCAG 1.4.11 |
| Focus / background | 3:1 | Focus ring | WCAG 1.4.11 |

- These ratios hold for typical color vision and for simulated protan, deutan and tritan vision. `check-contrast.py` simulates the three with the method of Machado et al. (2009) and checks every pair.
- Never distinguish by hue alone. Links differ from body text by only about 2:1 in lightness, so links always keep their underline. Errors are shown with a symbol and words as well as color.
- When you create a new pair (such as text on a colored area), add it to this table and to `PAIRS` in `check-contrast.py`.

## 9. Interaction and states

| State | Treatment |
| --- | --- |
| Default | What can be pressed looks pressable. Links in body text are underlined |
| Hover | Change the color or the underline thickness |
| Focus | 2px outline in `--color-focus`, 2px offset. Never removed |
| Pressed | Moves down 1px |
| Disabled | No fill, secondary color, `cursor: not-allowed` |
| Loading | `aria-busy="true"`. Show progress if it takes over a second |
| Error | `aria-invalid="true"` and border color. Say in words what went wrong and how to fix it |

- Touch targets are at least 44px in each direction.
- Respond to an action within 0.1 seconds. If that is not possible, show loading.
- **Every motion has easing.** `transition` and `animation` use `--ease`, never `linear`. Nothing in nature starts or stops abruptly; we follow nature (see [Philosophy](../docs/en/01-philosophy.md#follow-nature)).
- Motion is based on 200ms and stops under `prefers-reduced-motion`.
- **Corners of things you touch are rounded:** buttons, input fields and the like. The radius is 12px (`--radius: 0.75rem`). Images keep square corners ([§6](#square-corners)).
- **The shape is a squircle (superellipse).** Written as `corner-shape: squircle`. A circular arc changes curvature abruptly where it meets the straight edge; curves in nature change curvature continuously ([Philosophy: Follow nature](../docs/en/01-philosophy.md#follow-nature)).
- Nested corners: inner radius = outer radius − padding (0 if negative).
- Browsers without `corner-shape` show a circular arc of the same radius.

### Cards

A card is a box enclosed by a border or a surface. A box marks its content as one "thing", so cards are not the default. Information that only needs to be listed is not boxed; it is aligned by space and left edges (the List type, `.grid-list`).

- **When to use one:** only when the box itself means something.
  - The whole item is one pressable thing (one link or button), and the pressable area needs to be shown.
  - Items can be moved, reordered or dismissed.
  - Items of different kinds are mixed, and space alone does not show where one ends.
- **When not to:** never box things only to tidy them up. If it works without a box, leave the box out.
- **Shape:** no border. The surface color `--color-surface`, a gray just off the background, marks the card's edge: a surface separates more quietly than an outline. No shadow at rest. A card is something you press, so its corners are rounded (squircle, 12px).
- **Three forms:**

  | Form | Composition | Implementation |
  | --- | --- | --- |
  | Text only | A heading and a short sentence | `a.card` |
  | Image and text | An image across the top half with no padding, the heading and sentence below | `img` first in `a.card` |
  | Image as background | Image and text on one surface | `a.card.card-cover` |

- **Within one list, cards share one form.** Items of one kind are set in one form. When the forms differ, the viewer reads a difference in kind or weight. Do not mix items with and without images ([Philosophy](../docs/en/01-philosophy.md#set-each-item-of-a-list-as-one-thing)).
- **On a card with an image as its background, the text always sits on a solid color.** Never put text directly on a photograph.
  - Text on a photograph is readable or not depending on the colors underneath, and when the crop changes with the screen width, so does what lies under the text. Do not rely on a part of the photo that happens to be empty; make legibility certain by the layout.
  - Give the card a surface of the same color as the image's backdrop (`--cover-surface`). Use a cut-out image with a transparent background, or a photograph shot on a plain backdrop.
  - Never place the image under the text. Keep separate areas for text and image; the image fills the area left below the text, with `object-fit: contain`.
  - No darkening scrim or gradient to help the text.
  - Match the text color to the surface. On a light surface, put `color-scheme: light` on the card so the text stays dark even in dark mode. Check the contrast between surface and text against the body text minimum (7:1).
- **Padding:** `--space-2`. A card is a small surface, so it is tighter than the spacing between sections.
- **Between cards:** `--space-1`. The surface color already separates the cards, so the gap only needs to show the edge.
- **The image in an image-and-text card:** runs edge to edge across the top half, with no padding. The image becomes the face of the card, so its top two corners are cut round by the card's corners. This is the exception to square image corners (§6): what is rounded is the card, not the image.
- **Response:** the whole pressable area is one link. The text inside keeps the body color and has no underline: the box itself is the sign that it can be pressed. On hover the card casts a restrained shadow, as if lifted slightly (`--shadow-raised`, 200ms with `--ease`). The shadow stays below the point where you notice it was added. No accent blue: it clashes with some photographs. The shadow is soft and falls from above, like that of a thing raised off a surface in daylight ([Follow nature](../docs/en/01-philosophy.md#follow-nature)); the keyboard focus outline surrounds the whole card.
- Implemented as `a.card`.

## 10. Checklist

Following the rules is not the same as being beautiful. Rules can only check the minimum; beyond that, fix things one at a time with the [refinement process](refinement.en.md).

For every new screen, check:

1. Drag the viewport from 320px to 1920px: does body text stay within 40 characters?
2. Is every space a `--space-*` token? Is there more space before each heading than after?
3. Does every image match a column width exactly? Does it have `width`, `height` and `alt`?
4. Does `check-contrast.py` pass in light and dark, and is no meaning carried by color alone?
5. Does everything work by keyboard alone, with focus always visible?
6. Can you answer the [questions](../docs/en/08-questions.md)?

## 11. Text

Text is material too. Even in examples, never use placeholder text ("text goes here"): with placeholder text, typesetting cannot be judged.

- **Say it plainly:** headings are short and state one thing.
- **Write facts:** prefer numbers and concrete facts to adjectives. Avoid words that make things look bigger than they are ("unrivaled", "revolutionary").
- **[View] Bullet-point style:** viewing mode is a slide. No full polite sentences; set down short phrases and plain statements, one thing each. (In Japanese: no です／ます; end on a noun or a plain verb.)
- **[Read] Prose style:** reading mode uses full sentences in one consistent register.
- **[View] A cover headline is at most two lines:** break at a point of meaning, never in the middle of a phrase.
- **[Read] Short paragraphs:** one topic per paragraph.
- **Notation (Japanese):**
  - Use half-width Latin letters and Arabic numerals.
  - Leave the space between Japanese and Latin text to CSS; do not type spaces by hand.
  - Use full-width punctuation (「」、。).
