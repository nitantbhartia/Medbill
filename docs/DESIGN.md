# Design principles

The look is **a marked-up bill**: white paper, dark ink, and a yellow highlighter on the line that matters. The app and the website share it.

## Rules

1. **One main button per screen**, dark on a light background and yellow on a dark one. Other choices are links or go in a menu.
2. **Yellow means "look here".** Use it for the thing being pointed out, and for the main button on a dark background. Never as decoration.
3. **Color has one meaning each.** Red: over the usual price or a problem. Green: good news. Everything else is ink and gray.
4. **Show the real thing.** A bill, a letter, a price. No stock photos, no filler icons.
5. **Fewer things, more space.** When a page feels busy, remove something before making anything smaller.
6. **Design for a phone first** (375 wide), then check desktop.
7. **Readable by everyone.** Text contrast of at least 4.5 to 1, tap targets of at least 44 pixels, and labels on every field.
8. **Loading, empty and failed states are part of the design.** Each says what is happening and what to do.

## Where it lives

- Colors and fonts: `tailwind.config.js` and `static/css/site.css`. Inter for text, IBM Plex Mono for codes and money.
- Shared pieces: `templates/base.html`, `templates/_macros.html`, `templates/_money.html`. Use these before writing new markup.
- Use the existing colors. Don't add a new one for a single page.

## Working with the owner

Show one finished sample first, get a reaction, then do the rest. Include before and after pictures.
