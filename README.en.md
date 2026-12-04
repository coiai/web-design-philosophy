# Web Design Philosophy

[日本語](README.md) | English

A philosophy, principles and specification for web design in the age of the display.

> **A printed page can be seen whole at once. A web page is read over time, scrolling downward. So what we design is not the screen, but the flow of reading.**

## Influences

| Area | Influences |
| --- | --- |
| Layout | Emil Ruder, Josef Müller-Brockmann |
| Color | Johannes Itten, Josef Albers |
| Function | Donald A. Norman, *The Design of Everyday Things* |
| Attitude | Dieter Rams, "Ten principles for good design" |

The masters of the print era worked on a fixed page. We inherit their thinking not as fixed "answers" but as ways of handling relationships. Existing guidelines such as Apple's HIG are a reference for how components behave; the philosophy itself is built from the influences above.

## Structure

The documents have three layers.

1. **Philosophy**: why we do it
2. **Principles**: how we judge
3. **Specification and guidelines**: concrete values and rules

| Chapter | Contents |
| --- | --- |
| [01 Philosophy](docs/en/01-philosophy.md) | What design means in the age of the display |
| [02 Principles](docs/en/02-principles.md) | Layout, type, color, function |
| [03 Units](docs/en/03-units.md) | Grid, vertical rhythm, type scale |
| [04 Fluidity](docs/en/04-fluidity.md) | Viewport width, line length, columns |
| [05 Scroll](docs/en/05-scroll.md) | Sections, flow, cues for position |
| [06 Color](docs/en/06-color.md) | Colors by role, light and dark, contrast checks |
| [07 Interaction](docs/en/07-interaction.md) | Component appearance, states, feedback |
| [08 Questions](docs/en/08-questions.md) | Questions that lead back to the principles |

Concrete values and rules are in the [design guidelines](guidelines/README.en.md), implemented in [`tokens.css`](guidelines/tokens.css).

## License

[CC BY 4.0](LICENSE)
