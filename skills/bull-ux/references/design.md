# Design that does not look generated

Use when creating or restyling what people see. No rule can promise a unique design. These steps replace defaults with decisions that can be checked. The person's brand, design system or reference always wins, even when it matches a default below.

Distinct comes from choosing, not from decorating.

## 0. Dissect first, design what is left
Design starts after the cut, never instead of it. **When the cut and visual boldness conflict, the cut wins**: look for difference in type, structure and the main control, and accept a plainer screen over an added element. For a new screen too:
- Write the main action in one sentence, list up to 10 things the screen could hold, keep what the action and the skeleton need, and park the rest in `BULL.md`.
- Design never adds a feature, screen, control, mode or content that was not asked for: no "repeat last order", theme switch, calendar export, illustrations or extra panels. Offer it in one line at most.
- "Make it great" asks for better choices, not more things. Protections (errors, loading, confirmation, accessibility) are not additions.
- The signature is made of what is already there (type, the main control, the layout), not of an extra element.

## 1. Find the source (before any code)
- Read the code and `BULL.md` for brand, colors, fonts, photos and real content.
- Name the physical world of this product: the objects, papers, signs and tools its people already use (a bakery slip, a clinic wristband, a warehouse label).
- If there is no brand or reference, ask once for one thing they like that is not a website. No answer: choose yourself and say so.

## 2. Write the direction
Five lines, shown to the person and kept under section 2 of `BULL.md`:
1. **Source:** the object or place the design borrows its logic from.
2. **Structure:** how the screen is organized and how the main action is performed, taken from that source.
3. **Type:** one or two families chosen for that source and reading conditions, with a real fallback. Say why.
4. **Color:** few values with a job each, taken from the source. Check contrast.
5. **Signature:** the single element someone would remember. Only one.

## 3. Reject defaults
Each item below needs a reason from this product, or it goes. "It looks modern" is not a reason.

- Purple, indigo or blue-violet gradients; glows.
- Cream background, serif headline and terracotta accent. Near-black with one acid accent. These are the usual escape from the first item.
- Inter, Roboto, Arial or bare system fonts as the whole typographic decision.
- Centered hero with headline, subtitle and two buttons. A row of three icon cards.
- Everything in a rounded card with the same radius and soft gray shadow. Cards inside cards.
- Emoji or stock line icons as decoration.
- Small spaced uppercase labels above headings. One word of a headline in another color or italic. Arrows appended to buttons. Numbers 01, 02, 03 on things that are not a sequence.
- Fade-in on scroll and hover lift on everything.
- Copy that fits any product ("Seamless", "Welcome to our amazing experience").

## 4. Change structure, not just skin
Recoloring a generic layout is still the generic layout. Before building, state what the most predictable version of this screen would be, then differ from it in at least two of: layout, the control used for the main action, hierarchy (what is biggest), and voice of the copy. Keep native controls, or give custom ones the same keyboard and screen reader behavior.

## 5. Look at it
- Render at phone width and at desktop width and look at the screenshots. If you cannot render, say the design is unverified.
- **Swap test:** put another business name on it. If it still makes sense, it is not specific yet.
- **Default test:** list any item from step 3 still present, with its reason.
- Contrast, focus visibility, target size, zoom and reduced motion still pass.
- Remove one more thing.
