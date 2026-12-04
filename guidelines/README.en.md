# Design Guidelines

[日本語](README.md) | English

The [philosophy and principles](../README.en.md) turned into concrete values and rules. Every value is implemented in [`tokens.css`](tokens.css) and can be seen in [`example.html`](example.html).

Values are decided as relationships. Absolute values follow from them.

## 1. Type

| Item | Value | Reason |
| --- | --- | --- |
| Body size | `clamp(1rem, 0.95rem + 0.25vw, 1.125rem)` (16–18px) | Changes continuously with viewport width |
| Scale ratio | 1.25 | At most six steps; hierarchy is clear at a glance |
| Steps | sm / base / md / lg / xl / 2xl | sm = base ÷ 1.25, then base × 1.25ⁿ |
| Body line height | 1.8 (1.5 for English) | Japanese glyphs fill the em box and need more leading |
| Heading line height | 1.4 | Large type is set tighter to stay together |
| Typeface | `system-ui` | Uses the face tuned for each device, with no download wait |

- Use as few sizes as possible on a page. Show emphasis with weight and space rather than size.
- Text is left-aligned. Justify only when Japanese punctuation at line ends would otherwise be ragged.

## 2. Line length

| Item | Value |
| --- | --- |
| Japanese body | `40ic` (40 full-width characters) |
| English body | `66ch` (about 66 characters) |

- `ic` is the CSS unit for the width of one full-width character. The number of characters per line holds when the type size changes.
- The text column does not get wider on wider screens. Extra width goes to margins or a side column.
- When the screen is too narrow for 40 characters, text fills the width, leaving the side margins.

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

- Columns are named CSS Grid lines (`full` / `content` / `side`).
- The text column is `min(40ic, 100% − side margins)`. Side margins are `clamp(--space-2, 5vw, --space-8)`.
- There is one breakpoint: **the width where a notes column fits beside 40 characters of body text** (`64em`). Above it, the side column (`.side`) appears. Below it, notes sit in the flow of the text.
- Figures and tables that should span the full width use `.full`.
- Breakpoints are never named after devices (phone, tablet).

## 5. Scroll

- A page is a sequence of sections (`section` and `h2`). Leave `--space-8` before each, so its start is visible.
- Give headings an `id` so links can jump straight to them (`scroll-margin` keeps space above).
- On long pages, put a table of contents in the side column on wide screens and mark the current section.
- Infinite scroll only for lists with no end (such as timelines). Reading has an end, and the footer must be reachable.
- Keep elements fixed to the top of the screen to a minimum. Each one shrinks the reading area.

## 6. Color

Colors are defined by **role**, with a value for light and for dark (`light-dark()`). The color space is OKLCH, which makes lightness easy to match.

| Role | Light | Dark | Contrast with background |
| --- | --- | --- | --- |
| `--color-bg` background | `oklch(98% 0.005 90)` | `oklch(18% 0.005 90)` | — |
| `--color-fg` body text | `oklch(22% 0 0)` | `oklch(93% 0.005 90)` | at least 7:1 |
| `--color-fg-muted` secondary | `oklch(45% 0 0)` | `oklch(72% 0 0)` | at least 4.5:1 |
| `--color-accent` emphasis, links | `oklch(52% 0.2 28)` | `oklch(70% 0.17 28)` | at least 4.5:1 |
| `--color-danger` errors | `oklch(50% 0.19 25)` | `oklch(72% 0.16 25)` | at least 4.5:1 |
| `--color-border` rules, input borders | `oklch(60% 0 0)` | `oklch(50% 0 0)` | at least 3:1 |
| `--color-focus` focus | `oklch(50% 0.2 255)` | `oklch(75% 0.14 255)` | at least 3:1 |

- The base is achromatic. Only one hue is used, for emphasis (light-dark contrast leads; hue contrast is kept to one point).
- The accent covers only a small part of the screen (contrast of extension). The smaller the area, the stronger it reads.
- The background is never pure white or pure black. It leans slightly warm to soften the glare of the screen.
- After changing a color, run `python3 guidelines/check-contrast.py` to confirm both modes meet the targets.
- Never carry meaning by color alone. Errors get text, and a symbol where needed.

## 7. Interaction and states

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
- Motion is based on 200ms and stops under `prefers-reduced-motion`.
- No rounded corners (`border-radius: 0`). Shapes follow the straight lines of the grid.

## 8. Lightness

Rams' "environmentally friendly" and "as little design as possible", kept through transfer size and the number of elements.

- No web fonts by default. If one is used, subset it to the characters needed.
- Export images at their displayed size, as AVIF or WebP, with `loading="lazy"`.
- No images, shadows or gradients that exist only as decoration.
- No JavaScript for appearance. What CSS can do, CSS does.

## 9. Checklist

For every new screen, check:

1. Drag the viewport from 320px to 1920px: does body text stay within 40 characters?
2. Is every space a `--space-*` token?
3. Does `check-contrast.py` pass in light and dark, and is no meaning carried by color alone?
4. Does everything work by keyboard alone, with focus always visible?
5. Can you answer the [questions](../docs/en/08-questions.md)?
