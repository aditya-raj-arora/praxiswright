# Interface check

The numbers here follow WCAG 2.2 at level AA. This is a working list, not a full audit. Say what you tested and how.

## Can people understand it?

- The user can tell where they are, what they can do and what just happened.
- Words are the user's own, not the system's. The same thing has the same name everywhere.
- Buttons say what they do: "Save changes", not "OK" or "Submit".
- Things that look the same behave the same.
- The user can go back, cancel and undo.
- Nothing has to be remembered from an earlier screen.

## Forms

- Each field has a visible label. Placeholder text is not a label, because it disappears.
- Only necessary fields are asked for, and optional ones are marked.
- Errors appear next to the field, say how to fix it, and keep what was typed.
- The right keyboard and autofill appear on a phone.
- Pasting is allowed, including into password and code fields.

## Can everyone use it?

| Check | How to test |
| --- | --- |
| Everything works from the keyboard, in a sensible order, with no trap | Put the mouse away and use Tab, Shift+Tab, Enter, Space, the arrow keys and Escape |
| The focused element is easy to see and is not hidden behind something | The same test |
| Text contrast is at least 4.5:1, or 3:1 for large text. Icons and control outlines are at least 3:1 | A contrast checker |
| Colour is not the only signal | Look at it in greyscale |
| Images that carry meaning have a text alternative, and decorative ones are ignored | A screen reader, or inspect the page |
| Headings, lists, buttons and links are real ones | Inspect the page |
| Changes such as errors and results are announced | A screen reader |
| Text can be enlarged to 200% with nothing lost | Browser zoom |
| Touch targets are at least 24 by 24 CSS pixels, and preferably about 44 | Measure them |
| Movement can be stopped, and reduced-motion settings are respected | Turn the setting on |
| The language of the page is set | Inspect the page |

An automated checker finds only some of these problems. Always do the keyboard test by hand.

## On real devices

Try the smallest phone you support, a slow connection, large system text, and the longest language you support.
