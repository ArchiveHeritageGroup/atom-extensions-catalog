# Accessibility Features

## A Guide for Users, Staff and Administrators

## What this guide covers

AHG Extensions for AtoM aims to meet the Web Content Accessibility Guidelines (WCAG) 2.1 at Level AA. This guide explains the accessibility features a visitor can use, what staff should know when entering descriptions, and what an administrator looks after: the public accessibility statement, theme colours, and checking pages.

It sits alongside two other guides. The **Accessibility Tooling** guide (`accessibility-user-guide.md`) and the **Alt-Text User Guide** (`accessibility-alt-text-user-guide.md`) cover writing alternative text for images. The **Accessibility Statement** (`AtoM_Heratio_Accessibility_Statement.md`) records what has been tested and what is not yet right.

## For everyone using the catalogue

### Moving around with a keyboard

Every link, button and form field can be reached with **Tab**, and **Shift+Tab** goes back. The item that has focus is outlined. The first Tab on a page lands on a **Skip to main content** link; press **Enter** to jump past the header and menus. **Escape** closes an open dialog or menu.

### Screen readers

Pages are marked up with landmarks (banner, navigation, main, complementary and contentinfo), so a screen reader can jump between the header, search filters, main content and footer. Each page has a main heading and its own page title. The login page, the authority record browse page and library item pages gained their own titles in December 2026; before that the browser tab showed only the site name.

Search filters announce whether they are open or closed. Messages that appear after an action, such as "saved" or a count of results, are read out through a live region without moving your place on the page.

The site has not yet been tested by a person using a screen reader. If something does not read sensibly, please tell the archive (see "Reporting a problem" below).

### Small screens and zoom

Pages reflow to a screen 320 pixels wide, the width of a small phone or of a desktop browser zoomed to 400%, without sideways scrolling. Description pages with the Records in Context (RiC) panel used to be 16 pixels too wide; the panel's toolbar now wraps onto a second line instead.

### Movement

Carousels can be paused. If your device is set to reduce motion, animations and moving carousels stay still.

### Voice commands and read-aloud (optional)

Where the archive has switched them on, you can control the site by voice:

- **Ctrl+Shift+V** switches voice commands on or off, or click the microphone button.
- **Ctrl+Shift+H** shows the list of commands.
- Say, for example, "go home", "search for" followed by a term, "next page" or "read title".

Voice commands use the browser's own speech recognition, which Chrome and Edge provide. Read-aloud can read a record's fields, its description or a PDF. The full command list is also on the site's **Accessibility** page.

### Reporting a problem

Every page has an **Accessibility** link in the footer. That page explains what the archive has checked and how to contact it. When you report a problem, give the page address and say what went wrong.

## For staff entering descriptions

- **Give every image alternative text.** A record's title is not a description of its image. Use the alt-text tool (see the Alt-Text User Guide) to write what the image shows.
- **Use tagged PDFs.** An untagged PDF, such as a plain scan, can only be read by a screen reader after text recognition. Where you can, upload a tagged PDF or add a text version. On the demonstration site, 22 of 53 PDFs were untagged in December 2026.
- **Add transcripts for audio and video.** A recording without a transcript cannot be used by someone who cannot hear it.
- **Write link text that makes sense on its own.** "Correspondence, 1923" is better than "click here".
- **Do not rely on colour alone** in descriptive text, for example "the items in red".

Every field on the description, accession and physical storage forms has a label. The notes field on the physical storage form was the last one found without a label, and was fixed in December 2026.

## For administrators

### The accessibility statement

The public statement is a static page with the slug `accessibility-statement` (or `accessibility` on older sites); the footer links to it from every page once it exists.

1. Go to **Admin > Static pages** and open the statement. If there is none, add a page titled **Accessibility statement**, which gives it the slug `accessibility-statement`. A page titled only "Accessibility" gets the slug `accessibility-2` on sites with the accessibility tools on, because `accessibility` is the address of those tools, and the footer will not find it.
2. Start the content with second-level headings. The page title already supplies the main heading, so a heading at the top of the content gives the page two.
3. Say what was checked and when, what is not yet right, and how to report a problem, with a reply time you can keep.
4. Review it after each check, and at least once a year.

Do not claim more than has been tested. A statement saying the site was "tested with screen readers" or "meets AA" must be backed by a test that was actually done.

### Theme colours

Buttons inside action bars (the coloured strips of buttons on record pages) carry white text. From version 3.121.255 the theme darkens the site's accent colour for these buttons by mixing it with black, so white text stays above the 4.5:1 minimum even with a light accent such as gold. Hover makes them darker still.

When you choose colours under **Admin > AHG Settings**, check that:

- the primary colour carries white text at 4.5:1 or better, since card headers and action bars use it;
- link colours stand out from body text by more than colour where links sit inside paragraphs (the theme underlines them);
- warning badges use dark text on yellow, never white.

Any free contrast checker will give the ratio for two hex colours.

### Checking pages

The quickest check is an automated scan with axe, available as a free browser extension. Run it on the pages people use most: home, browse, a description with an image, a fonds, an authority record and the login page. Then shrink the browser to 320 pixels wide, or zoom to 400%, and check that nothing needs sideways scrolling.

The plugins repository includes a Playwright test, `testing/playwright/tests/accessibility.spec.ts`. It checks four pages with axe plus seven structural rules. It is run by hand, not automatically, and it reports colour contrast, link names, ARIA attributes and page language without failing on them.

Automated tools find roughly a third of accessibility problems. A person using a screen reader, working through a written list of everyday tasks, finds the rest.

### Known limits

- The image viewer (Mirador) has some buttons smaller than 24 by 24 pixels. They belong to the viewer itself.
- Pages that come straight from base AtoM, such as the login page, cannot be edited. Their title, heading and list markup are corrected by the theme instead.
- The theme's colour settings set the "dark accent" to the same value as the accent itself. The action-bar fix above does not rely on it.

## Changes in December 2026

From the self-assessment of 1 December 2026, released from version 3.121.253 onwards:

- Login page: its own title and main heading, and correct list markup around the login button
- Physical storage form: the notes field has a label
- Signed-provenance (C2PA) badge: white text on the action bar instead of white on the light accent
- Provenance "certainty" badges: dark text on yellow
- RiC panel toolbar wraps on narrow screens
- "Read more" links underlined; links in field lists given more height so they are easier to tap
- Action-bar buttons: darker accent so white text is readable
- Authority record browse and library item pages: their own page titles
- Library identifiers (ISBN, ISSN, barcode, call number, Dewey number) in readable dark text

From version 3.121.309 (18 December 2026):

- Badges and filter chips in the light-blue "info" colour use dark text, so they are readable on every theme colour
- Tables no longer widen the page on a phone: a hidden sort label in a table heading used to push archival institution browse to 363 pixels on a 320-pixel screen
- Archival institution logos in the browse list are marked as decorative, since the name beside them is the link

## Questions

**Does the site meet WCAG 2.1 AA?** Not fully. It is partly conformant; the Accessibility Statement lists what is not yet right.

**Why does a page still fail a check after an update?** The server may still be running the old code. After an update the administrator restarts PHP, and browsers may need a hard refresh (Ctrl+F5) to load new styles.

**Can I turn voice commands off?** Yes. Press Ctrl+Shift+V, or say "voice off".
