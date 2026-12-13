# 01 Philosophy: design in the age of the display

> **A printed page can be seen whole at once. A web page is read over time, scrolling downward. So what we design is not the screen, but the flow of reading.**

A print designer settled every relationship within a single page. On the web, the width and height of the screen differ for every reader, and the whole can never be seen at once. So instead of fixed dimensions, we design the **relationships between elements**.

- The length of a line of body text
- The ratio between heading and body sizes
- The rhythm of white space
- The relationship between one color and another

## Design differently for different roles

A book has a cover and a body. The cover catches the eye in the moment before the book is picked up, and raises expectations of what is inside. The body is read over time. Within one book the two roles are entirely different, and print designers have always set them in different ways. A poster, like a cover, has to reach the eye at a glance, from a distance.

A website has the same two roles. A top page or a service page is a cover or a poster: it moves people and lets them choose where to go. Blogs, investor relations and documents are the body: they are read in order, and precisely.

Different roles call for different designs. Apply the rules for reading (a 40-character column, modest differences in size, a side column for notes) to a top page, and it is too quiet to reach anyone. Apply the rules of a poster (large type, bold composition) to an article, and the flow of reading breaks. One set of rules for every page is not consistency; it is mistaking one role for another.

So the design is divided. What differs is the contrast in type size, the composition, and the style of writing. A cover is a slide to be seen, not prose to be read. It does not speak in full polite sentences; like bullet points, it sets down short phrases and plain statements. The foundation is not divided: color roles, minimum contrast ratios, the spacing unit, corners and motion are the same on both. Because the foundation is shared, the cover and the body read as one book.

Leaving room for expression on the cover does not mean abandoning rules. When "undue emphasis is placed on freedom and self expression", the result tends to be a meaningless solution; a problem with defined limits calls up the instinct of play and yields new solutions (Rand 1965). The rules of the cover exist not to bind expression but to make play possible.

"What we design is the flow of reading" is a statement about the body.

- **Body (reading mode):** design the flow of reading.
- **Cover (viewing mode):** design an impression that reaches at a glance, and the way in to what comes next. Keeping the promise that the page can be read and used, leave room for the maker's expression.

## Distance from existing guidelines

Apple's HIG helps unify the look and behavior of components. But it is a set of answers to "how to show it", not a philosophy of "why this relationship". Adopting it wholesale only makes a site look like every other site. We use it as a reference for how components behave, and build the philosophy ourselves.

Room for expression is left to the cover. Parts that appear on every page, such as the header, take a form everyone already knows. When no one has to think about how to use them, design steps back as a tool, and the content and the people using it come first.

Running through all of it is an attitude of removing rather than adding: once the relationships are precise, remove what can be removed. (Rams)

## Follow nature

Nature is the finest creation. Design follows nature as closely as it can.

Things in nature do not start or stop abruptly. They have weight; they accelerate and decelerate. Motion on screen behaves the same way. Motion has easing because it follows the motion of nature.

Things on a screen have no weight and no inertia. That is exactly why the behavior of nature has to be given to them by design.

## Windows and things

The elements on a screen are either windows or things. Photographs and diagrams are windows, each cut from the world. Buttons and cards are things you touch.

Only things have rounded corners, and only things cast a shadow when lifted. Windows are square and cast no shadow. The difference in form tells you what can be touched. An image that becomes the face of a card is no longer a window; it is part of the thing.

When something in nature is lifted slightly, its shadow is faint. So a shadow on screen stays below the point where you notice it was added.

## Separate with surfaces and space, not lines

Rules and borders reach the eye before the content does. Separation is made with differences in surface color and with the size of the space between. Where surfaces already separate, the gap need only be wide enough to show the edge. A surface is quieter than an outline.

## Make legibility certain by the layout

On the web, the crop of an image changes with the width of the screen, and so does what lies under the text. Text placed on whatever part happens to be empty becomes unreadable at some width.

So the text always sits on a solid color, and images are laid out so they never overlap it. Legibility is guaranteed by structure, not by chance.

## A cover is a sequence of slides

A cover is not one sheet of paper but a sequence of slides turned by scrolling. Each screen shows one thing only. The viewer takes in one thing at a time and moves on with each turn. On a cover, vertical scrolling becomes the act of turning a page.

A poster or a book cover is not always printed on white paper. The ground color is part of the composition. So on a cover, each section may take its own ground. Color is used not to express a personality but to show where one section gives way to the next. Grounds of different colors share their lightness and vividness, so they stay in harmony.

The main subject sits not at the geometric center of the screen but where the eye sees the center. To the eye, the center lies slightly above the middle.

## Set each item of a list as one thing

Rows separated by rules put the lines in front of the content. Set each item as a thing (a card), and the items are separated without lines, and what can be pressed is clear. Even short notices with only a date and a title are set this way.

Items in one list look alike. When their forms differ, the viewer reads a difference in kind or weight. When they match, the viewer compares the content, not the form.

## Conditions of the web

- Screen sizes are not equal
- Pages can scroll downward without end
- Elements have states (hover, focus, loading, and so on)
