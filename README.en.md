# Web Design Philosophy

[日本語](README.md) | English

A philosophy, principles and specification for web design in the age of the display.

> **A printed page can be seen whole at once. A web page is read over time, scrolling downward. So what we design is not the screen, but the flow of reading.**

But the pages of a site have different roles. Pages meant to be read, such as blogs and investor relations, are like the body of a book; a top page or a service page is like its cover, or a poster. Different roles call for different designs, so type and composition are designed separately on a shared foundation ([01 Philosophy](docs/en/01-philosophy.md#design-differently-for-different-roles)).

## Sources

| Area | Source |
| --- | --- |
| Layout | Müller-Brockmann, J. (1981). *Grid Systems in Graphic Design*. Niggli. |
| Color | Itten, J. (1961). *Kunst der Farbe*. Otto Maier. (English: *The Art of Color*) |
| Color | Albers, J. (1963). *Interaction of Color*. Yale University Press. |
| Function | Norman, D. A. (2013). *The Design of Everyday Things* (Revised and expanded ed.). Basic Books. |
| Cover | Rand, P. (1965). "Design and the Play Instinct". *Education of Vision*. (Full text read at [paulrand.design](https://paulrand.design/writing/articles/1965-design-and-the-play-instinct.html)) |
| Cover | Vignelli, M. (2010). *The Vignelli Canon*. Lars Müller Publishers. (Read in the [RIT Vignelli Center PDF](https://www.rit.edu/vignellicenter/sites/rit.edu.vignellicenter/files/documents/The%20Vignelli%20Canon.pdf); cited by section name, as the PDF is laid out in spreads) |
| Attitude | Rams, D. "Ten principles for good design". [Vitsoe](https://www.vitsoe.com/gb/about/good-design) |

In the text, sources are cited as (author year). Thinking from the print era is treated not as fixed "answers" for a fixed page, but as ways of handling relationships. Existing guidelines such as Apple's HIG are only a reference for how components behave.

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

Concrete values and rules are in the [design guidelines](guidelines/README.en.md), implemented in [`tokens.css`](guidelines/tokens.css). The rules differ between pages read from top to bottom (reading mode, [example](guidelines/example.html)) and pages looked at to choose where to go (viewing mode, [example](guidelines/example-top.html)). The [refinement process](guidelines/refinement.en.md), for making a screen that follows the rules beautiful, is written so that AI agents can follow it too ([AGENTS.md](AGENTS.md)).

## License

[CC BY 4.0](LICENSE), except the photographs in `guidelines/images/photos/`, which follow their own licenses ([CREDITS](guidelines/images/photos/CREDITS.md)).
