# The refinement process

[日本語](refinement.md) | English

A screen that follows the rules is correct, but not yet beautiful. Beauty comes from looking at the details one at a time, measuring them and fixing them, over and over. This document turns that repetition into a procedure, written so that AI agents can follow it as well as people.

## Approach

- **Fix one thing at a time.** Fix several at once, and you cannot tell which change made it better.
- **Judge by measured values and side-by-side images, not by words.** Before writing "it's better", capture before and after under the same conditions and set them side by side.
- **A person decides what is beautiful.** Agents find what breaks the rules, propose fixes, and show before and after side by side.
- **Values settled by refinement go back into the rules.** Do not stop at fixing one screen: anything that applies to other screens is written back into the [guidelines](README.en.md) and [`tokens.css`](tokens.css).

## Roles

| Role | Does | Who |
| --- | --- | --- |
| Make | Builds the screen; fixes the one point chosen | Agent |
| Measure | Captures under fixed conditions and measures values ("Measured checks" below) | Agent (scripts) |
| Look | Compares the captures and values against "Refinement points" below and lists what is wrong, worst first | Agent (separate from the maker) |
| Decide | Chooses what to fix, and whether to keep the result | Person |

The looking agent is separate from the making agent, because what you made yourself always looks good to you.

## The loop

1. **Capture:** capture the screen under fixed conditions.
   - Widths: 390px, 1440px, 2560px
   - Modes: light and dark
   - Both the first screenful and the whole page
2. **Measure:** run the "Measured checks" below and list every value outside the rules. A value outside the rules is a fix by itself.
3. **Look:** compare the captures against "Refinement points" and list at most five problems, most effective fix first. For each, write one sentence on where it is, why it is wrong and how to fix it.
4. **Choose:** a person chooses the one point to fix. If the person leaves it to the agent, fix the top one.
5. **Fix:** fix only that one point.
6. **Compare:** capture before and after under the same conditions and set them side by side. Measure again, to make sure nothing else got worse.
7. **Keep:** if the person accepts it, commit locally. If the value applies to other screens, write it back into the guidelines and `tokens.css`. If not accepted, revert.

## Measured checks

Things a script can check mechanically. If any fails, fix it before looking.

| Check | Criterion |
| --- | --- |
| Horizontal overflow | The page is no wider than the viewport |
| Type sizes | Every size in use is one of the steps in §1 |
| Body size | 16px (with the user's default setting) |
| Line length | Japanese body text at most 40 characters; English at most 80 |
| Spacing | Gaps between elements are one of `--space-*` |
| Left edges | Left edges of elements in the type area sit on a column line |
| Orphans | The last line of a heading or paragraph is not a single character |
| Contrast | `check-contrast.py` passes; text over an image is measured against the image where it sits |
| Images | Every `img` has `width`, `height` and `alt` |
| First screenful | [View] The cover headline and lead fit in a 700px-tall viewport |

## Refinement points

Things judged by eye. The looking agent checks them in this order.

### Typesetting
- Is the tracking of large headings tight enough, without looking loose?
- Is there too much space around punctuation (、。「」)?
- Do heading lines break at points of meaning? Are the line lengths balanced?
- Does the contrast in weight show the hierarchy, without leaning too much on size?

### Alignment and space
- Does the left edge of large type look aligned with the body text, with no apparent offset from the letterforms?
- Are closely related things close, and loosely related things far apart?
- Do the gaps between sections feel like one rhythm across the page?
- Do dense and open areas alternate, or is it monotonous?

### Material
- Do the photographs follow [Choosing photographs](README.en.md#choosing-photographs)?
- Do the photographs match in color, brightness and the size of the subject?
- Is any subject cut off by cropping?
- Does the text follow the [Text](README.en.md#11-text) rules? Is any placeholder text left?

### Components and motion
- Does the label inside a button look vertically centered?
- Does what can be pressed look pressable?
- Does motion accelerate and decelerate naturally? Is too much moving on one screen?

### The whole
- Is there exactly one thing that stands out most? Is it what the page most wants to say?
- Is there anything that could be removed?

## A reference

When refining, you may choose one reference. Measure only the values of the reference page (type size, tracking, leading, spacing) at the same widths, and record them. Do not put images or text from the reference page into the repository.

A reference is a ruler, not a goal. Do not copy its values. Adopt a measured value only when our rules can explain it.
